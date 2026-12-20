import unittest

from app import LOOSE_PLAYLIST_SOURCE
from test_full_backup_takeout import VIDEO, Library

SOURCE = "https://www.youtube.com/@builder"
LIST = "PLabcdefghijklmnop"
OTHER = "bbbbbbbbbbb"


class PlaylistLinkTests(Library):
    def setUp(self):
        super().setUp()
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{OTHER}"})
        with self.archive.db() as db:
            folder = f"Avulsos/Other [{OTHER}]"
            (self.archive.library / folder).mkdir(parents=True)
            (self.archive.library / folder / "Other.mp4").write_bytes(b"video")
            db.execute("UPDATE video SET state='ready',title='Other',folder=?,metadata=? WHERE id=?",
                       (folder, '{"title": "Other", "filename": "Other.mp4"}', OTHER))
            db.execute("INSERT INTO channel(id,name,folder,source,overrides) VALUES ('b1d0e1f2a3','Builder','Builder',?,'{}')",
                       (SOURCE,))
            db.execute("INSERT INTO source_playlist(source,id,title,ordinal) VALUES (?,?,'House',0)", (SOURCE, LIST))
            db.executemany("INSERT INTO playlist_entry VALUES (?,?,?,?)",
                           [(SOURCE, LIST, VIDEO, 0), (SOURCE, LIST, OTHER, 1)])

    def loose_playlist(self):
        """A playlist downloaded earlier by its link, holding the first video."""
        with self.archive.db() as db:
            db.execute("INSERT INTO playlist(id,name) VALUES ('loose0001','House')")
            db.execute("INSERT INTO playlist_link VALUES ('loose0001',?,?)", (LOOSE_PLAYLIST_SOURCE + LIST, LIST))
            db.execute("INSERT INTO playlist_item VALUES ('loose0001',?)", (VIDEO,))

    def playlists(self):
        with self.archive.db() as db:
            return [(row["id"], row["source"]) for row in db.execute(
                "SELECT p.id,l.source FROM playlist p LEFT JOIN playlist_link l ON l.playlist_id=p.id ORDER BY p.rowid")]

    def items(self, playlist_id):
        with self.archive.db() as db:
            return sorted(row[0] for row in db.execute("SELECT video_id FROM playlist_item WHERE playlist_id=?", (playlist_id,)))

    def test_pinning_reuses_the_playlist_downloaded_by_link(self):
        self.loose_playlist()
        self.assertEqual(self.archive.pin_youtube_playlist("b1d0e1f2a3", LIST), "loose0001")
        self.assertEqual(self.playlists(), [("loose0001", SOURCE)])
        self.assertEqual(self.items("loose0001"), sorted([VIDEO, OTHER]))

    def test_an_existing_duplicate_is_merged_into_the_older_playlist(self):
        self.loose_playlist()
        with self.archive.db() as db:
            db.execute("INSERT INTO playlist(id,name) VALUES ('pinned001','House')")
            db.execute("INSERT INTO playlist_link VALUES ('pinned001',?,?)", (SOURCE, LIST))
            db.executemany("INSERT INTO playlist_item VALUES ('pinned001',?)", [(VIDEO,), (OTHER,)])
        self.archive.adopt_listed_loose_playlists()
        self.assertEqual(self.playlists(), [("loose0001", SOURCE)])
        self.assertEqual(self.items("loose0001"), sorted([VIDEO, OTHER]))
        self.assertEqual((self.state(VIDEO)[0], self.state(OTHER)[0]), ("ready", "ready"))

    def test_downloading_by_link_reuses_the_playlist_pinned_from_the_channel(self):
        self.assertEqual(self.archive.pin_youtube_playlist("b1d0e1f2a3", LIST), self.playlists()[0][0])
        self.archive.read_loose_playlist = lambda *args, **kwargs: {
            "id": LIST, "title": "House", "videos": [{"id": VIDEO, "title": "Part 1", "kind": "videos",
                                                       "url": f"https://www.youtube.com/watch?v={VIDEO}"}]}
        result = self.archive.download_loose_playlist(LIST, None, {})
        self.assertEqual((result["created"], result["present"]), (False, 1))
        self.assertEqual(len(self.playlists()), 1)

    def test_a_new_download_by_link_belongs_to_the_channel_that_lists_it(self):
        self.archive.read_loose_playlist = lambda *args, **kwargs: {
            "id": LIST, "title": "House", "videos": [{"id": VIDEO, "title": "Part 1", "kind": "videos",
                                                       "url": f"https://www.youtube.com/watch?v={VIDEO}"}]}
        result = self.archive.download_loose_playlist(LIST, None, {})
        self.assertEqual(self.playlists(), [(result["playlist"]["id"], SOURCE)])

    def test_deleting_only_the_playlist_keeps_the_videos_where_they_are(self):
        self.loose_playlist()
        with self.archive.db() as db:
            db.execute("UPDATE video SET channel_id='b1d0e1f2a3' WHERE id=?", (VIDEO,))
        response = self.client.delete("/api/playlists/loose0001", json={"playlist_only": True})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(self.playlists(), [])
        with self.archive.db() as db:
            row = db.execute("SELECT state,channel_id FROM video WHERE id=?", (VIDEO,)).fetchone()
        self.assertEqual(tuple(row), ("ready", "b1d0e1f2a3"))
        self.assertTrue((self.archive.library / "Avulsos").exists())
        self.assertEqual(self.client.delete("/api/playlists/loose0001", json={"playlist_only": True}).status_code, 404)


    def test_a_playlist_downloaded_before_its_channel_joins_it_when_the_channel_is_added(self):
        owner = "https://www.youtube.com/channel/UCabcdefghijklmnopqrstuv"
        other_list = "PLzyxwvutsrqponmlk"
        self.archive.read_loose_playlist = lambda *args, **kwargs: {
            "id": other_list, "title": "Builds", "channel_url": owner,
            "videos": [{"id": OTHER, "title": "Other", "kind": "videos", "url": f"https://www.youtube.com/watch?v={OTHER}"}]}
        target = self.archive.download_loose_playlist(other_list, None, {})["playlist"]["id"]
        self.assertIn((target, LOOSE_PLAYLIST_SOURCE + other_list), self.playlists())
        with self.archive.db() as db:
            self.archive.create_channel(db, "Owner", owner)
        self.assertIn((target, owner), self.playlists())
        self.assertEqual(self.items(target), [OTHER])
        # Downloading it again by link still uses the same playlist.
        self.archive.download_loose_playlist(other_list, None, {})
        self.assertEqual([row for row in self.playlists() if row[0] == target], [(target, owner)])
        self.assertEqual(len(self.playlists()), 1)


if __name__ == "__main__":
    unittest.main()
