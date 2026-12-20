import unittest

from test_full_backup_takeout import FOLDER, VIDEO, Library

SECOND = "bbbbbbbbbbb"
THIRD = "ccccccccccc"


class SidebarReorderTests(Library):
    def channel_ids(self):
        return [row["id"] for row in self.app.test_client().get("/api/state").json["channels"]]

    def playlist_ids(self):
        return [row["id"] for row in self.app.test_client().get("/api/state").json["playlists"]]

    def test_channels_keep_their_alphabetical_order_until_moved(self):
        with self.archive.db() as db:
            self.archive.create_channel(db, "Beta")
            self.archive.create_channel(db, "Alpha")
        self.assertEqual(self.channel_ids(), sorted(self.channel_ids(), key=lambda i: self.archive_name(i)))

    def archive_name(self, channel_id):
        with self.archive.db() as db:
            return db.execute("SELECT name FROM channel WHERE id=?", (channel_id,)).fetchone()[0].casefold()

    def test_dragging_a_channel_moves_it_and_keeps_the_rest_in_place(self):
        with self.archive.db() as db:
            a = self.archive.create_channel(db, "Alpha")["id"]
            b = self.archive.create_channel(db, "Beta")["id"]
            c = self.archive.create_channel(db, "Gamma")["id"]
        self.assertEqual(self.channel_ids(), [a, b, c])
        response = self.client.post("/api/channels/order", json={"id": c, "before": a})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(self.channel_ids(), [c, a, b])
        self.client.post("/api/channels/order", json={"id": a, "after": b})
        self.assertEqual(self.channel_ids(), [c, b, a])

    def test_a_new_channel_joins_at_the_end_of_a_manual_order(self):
        with self.archive.db() as db:
            a = self.archive.create_channel(db, "Alpha")["id"]
            b = self.archive.create_channel(db, "Zulu")["id"]
        self.client.post("/api/channels/order", json={"id": b, "before": a})
        with self.archive.db() as db:
            later = self.archive.create_channel(db, "Another")["id"]
        self.assertEqual(self.channel_ids()[-1], later)

    def test_playlists_can_be_reordered_too(self):
        first = self.client.post("/api/playlists", json={"name": "First"}).json["id"]
        second = self.client.post("/api/playlists", json={"name": "Second"}).json["id"]
        self.assertEqual(self.playlist_ids(), [first, second])
        self.client.post("/api/playlists/order", json={"id": second, "before": first})
        self.assertEqual(self.playlist_ids(), [second, first])

    def test_reordering_an_unknown_id_is_refused(self):
        with self.archive.db() as db:
            a = self.archive.create_channel(db, "Alpha")["id"]
        self.assertEqual(self.client.post("/api/channels/order", json={"id": "missing0001", "before": a}).status_code, 404)


class BulkMoveAndAddTests(Library):
    def setUp(self):
        super().setUp()
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{SECOND}"})
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{THIRD}"})
        with self.archive.db() as db:
            for video_id, title in ((SECOND, "Part 2"), (THIRD, "Part 3")):
                folder = f"Avulsos/{title} [{video_id}]"
                (self.archive.library / folder).mkdir(parents=True)
                (self.archive.library / folder / f"{title}.mp4").write_bytes(b"video")
                db.execute("UPDATE video SET state='ready',title=?,folder=?,metadata=? WHERE id=?",
                           (title, folder, f'{{"title": "{title}", "filename": "{title}.mp4"}}', video_id))
        # move() republishes from a manifest, as a real download leaves one; these fixtures need one too.
        for video_id, title, folder in ((VIDEO, "Part 1", FOLDER), (SECOND, "Part 2", f"Avulsos/Part 2 [{SECOND}]"),
                                        (THIRD, "Part 3", f"Avulsos/Part 3 [{THIRD}]")):
            (self.archive.library / folder / "video.json").write_text(
                f'{{"title": "{title}", "filename": "{title}.mp4", "kind": "videos"}}', encoding="utf-8")

    def test_moving_several_videos_to_a_channel_at_once(self):
        with self.archive.db() as db:
            channel_id = self.archive.create_channel(db, "Destination")["id"]
        response = self.client.post("/api/videos/move", json={"ids": [VIDEO, SECOND], "channel": channel_id})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["moved"], 2)
        with self.archive.db() as db:
            rows = dict(db.execute("SELECT id,channel_id FROM video WHERE id IN (?,?,?)", (VIDEO, SECOND, THIRD)))
        self.assertEqual((rows[VIDEO], rows[SECOND]), (channel_id, channel_id))
        self.assertIsNone(rows[THIRD])

    def test_moving_skips_a_video_that_cannot_move_and_still_moves_the_rest(self):
        with self.archive.db() as db:
            channel_id = self.archive.create_channel(db, "Destination")["id"]
        response = self.client.post("/api/videos/move", json={"ids": [VIDEO, "queued00001"], "channel": channel_id})
        self.assertEqual(response.json["moved"], 1)

    def test_adding_several_videos_to_a_playlist_at_once(self):
        playlist_id = self.client.post("/api/playlists", json={"name": "Mix"}).json["id"]
        response = self.client.put(f"/api/playlists/{playlist_id}/videos", json={"ids": [VIDEO, SECOND, THIRD]})
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["added"], 3)
        with self.archive.db() as db:
            count = db.execute("SELECT count(*) FROM playlist_item WHERE playlist_id=?", (playlist_id,)).fetchone()[0]
        self.assertEqual(count, 3)

    def test_adding_to_an_unknown_playlist_is_refused(self):
        self.assertEqual(self.client.put("/api/playlists/missing0001/videos", json={"ids": [VIDEO]}).status_code, 404)


class ResumeBannerTests(Library):
    def test_state_has_no_resume_video_before_anything_is_watched(self):
        self.assertIsNone(self.client.get("/api/state").json["resume_video"])

    def test_state_offers_the_last_video_with_progress(self):
        self.client.post(f"/api/videos/{VIDEO}/progress", json={"position": 42})
        resumed = self.client.get("/api/state").json["resume_video"]
        self.assertEqual(resumed["id"], VIDEO)

    def test_the_most_recently_watched_video_wins(self):
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{SECOND}"})
        with self.archive.db() as db:
            folder = f"Avulsos/Part 2 [{SECOND}]"
            (self.archive.library / folder).mkdir(parents=True)
            (self.archive.library / folder / "Part 2.mp4").write_bytes(b"video")
            db.execute("UPDATE video SET state='ready',title='Part 2',folder=?,metadata=? WHERE id=?",
                       (folder, '{"title": "Part 2", "filename": "Part 2.mp4"}', SECOND))
            db.execute("UPDATE video SET position=10,watched_at=100 WHERE id=?", (VIDEO,))
            db.execute("UPDATE video SET position=20,watched_at=200 WHERE id=?", (SECOND,))
        self.assertEqual(self.client.get("/api/state").json["resume_video"]["id"], SECOND)
        with self.archive.db() as db:
            db.execute("UPDATE video SET position=15,watched_at=300 WHERE id=?", (VIDEO,))
        self.assertEqual(self.client.get("/api/state").json["resume_video"]["id"], VIDEO)


if __name__ == "__main__":
    unittest.main()
