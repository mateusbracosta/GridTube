import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import collector
from app import create_app

SOURCE = "https://www.youtube.com/channel/UCNB4n6gYtr01FHODdTJfNAw"
ZELDA = "PL7oA4hO7z-DALEGY0D1afVgCkoPfxTF-H"
ARCADE = "PL7oA4hO7z-DBy8YK7YiM50tb68ysb4PLV"


class Immediate:
    """Run playlist work inline so each step can be checked right after it is requested."""

    def submit(self, function, *args):
        function(*args)


def entry(video_id):
    return {"id": video_id, "title": f"Video {video_id}", "kind": "videos", "duration": 60,
            "url": f"https://www.youtube.com/watch?v={video_id}"}


class PlaylistCoverTests(unittest.TestCase):
    def test_cover_is_the_video_named_by_the_thumbnail(self):
        entry_info = {"thumbnails": [{"url": "https://i.ytimg.com/vi/d4XcP7OTubg/hqdefault.jpg?sqp=abc"}]}
        self.assertEqual(collector.playlist_cover(entry_info), "d4XcP7OTubg")
        self.assertIsNone(collector.playlist_cover({"thumbnails": [{"url": "https://example.com/a.jpg"}]}))
        self.assertIsNone(collector.playlist_cover({}))


class YoutubePlaylistTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = create_app(Path(temp.name) / "data", Path(temp.name) / "archive", workers=False)
        self.archive = app.extensions["archive"]
        self.archive.playlist_worker = Immediate()
        self.client = app.test_client()
        with self.archive.db() as db:
            self.channel = self.archive.create_channel(db, "Maluco Archive", SOURCE, {}, False, "")["id"]
            for video_id in ("aaaaaaaaaaa", "bbbbbbbbbbb"):
                self.archive.enqueue(db, entry(video_id), {"id": self.channel}, {"shorts": "include", "lives": "include",
                                                                                   "max_duration": 0}, defer_kind=True)
        self.listing = [(ZELDA, "The Legend of Zelda", "aaaaaaaaaaa"), (ARCADE, "Arcade Games", None)]
        self.contents = {ZELDA: [entry("aaaaaaaaaaa"), entry("ccccccccccc")], ARCADE: [entry("bbbbbbbbbbb")]}
        patches = (mock.patch.object(collector, "channel_playlists", side_effect=lambda source: iter(self.listing)),
                   mock.patch.object(collector, "playlist_videos", side_effect=lambda key: iter(self.contents[key])))
        for patch in patches:
            patch.start()
            self.addCleanup(patch.stop)

    def playlists(self):
        response = self.client.get(f"/api/channels/{self.channel}/youtube-playlists")
        self.assertEqual(response.status_code, 200)
        return {item["id"]: item for item in response.json["playlists"]}

    def test_listing_counts_each_playlist_and_keeps_youtube_order(self):
        response = self.client.get(f"/api/channels/{self.channel}/youtube-playlists").json
        self.assertEqual([item["id"] for item in response["playlists"]], [ZELDA, ARCADE])
        zelda = response["playlists"][0]
        self.assertEqual((zelda["title"], zelda["total"], zelda["saved"], zelda["pinned"]),
                         ("The Legend of Zelda", 2, 0, None))
        self.assertEqual(zelda["thumbnail"], "https://i.ytimg.com/vi/aaaaaaaaaaa/hqdefault.jpg")
        self.assertIsNone(response["playlists"][1]["thumbnail"])

    def test_channel_page_can_show_only_one_youtube_playlist(self):
        self.playlists()
        query = f"scope=channel:{self.channel}&state=library&youtube_playlist={ARCADE}"
        videos = self.client.get(f"/api/videos?{query}").json["videos"]
        self.assertEqual([video["id"] for video in videos], ["bbbbbbbbbbb"])
        self.assertEqual(self.client.get(f"/api/videos?{query.replace(ARCADE, 'bad!')}").status_code, 400)

    def test_pinned_playlist_follows_new_videos_but_not_manual_removals(self):
        self.playlists()
        pinned = self.client.post(f"/api/channels/{self.channel}/youtube-playlists/{ZELDA}/pin", json={}).json["id"]
        self.assertEqual(self.client.post(f"/api/channels/{self.channel}/youtube-playlists/{ZELDA}/pin", json={}).json["id"], pinned)
        state = {item["id"]: item for item in self.client.get("/api/state").json["playlists"]}
        self.assertEqual(state[pinned]["name"], "The Legend of Zelda")
        self.assertEqual(state[pinned]["youtube"], {"channel": self.channel, "id": ZELDA})
        with self.archive.db() as db:
            self.assertEqual(self.items(db, pinned), {"aaaaaaaaaaa"})
            self.archive.enqueue(db, entry("ccccccccccc"), {"id": self.channel},
                                 {"shorts": "include", "lives": "include", "max_duration": 0}, defer_kind=True)
            self.assertEqual(self.items(db, pinned), {"aaaaaaaaaaa", "ccccccccccc"})
            db.execute("DELETE FROM playlist_item WHERE playlist_id=? AND video_id='aaaaaaaaaaa'", (pinned,))
        self.contents[ZELDA].append(entry("bbbbbbbbbbb"))
        self.assertEqual(self.client.post(f"/api/channels/{self.channel}/youtube-playlists/refresh", json={}).status_code, 202)
        with self.archive.db() as db:
            self.assertEqual(self.items(db, pinned), {"bbbbbbbbbbb", "ccccccccccc"})
        self.assertEqual(self.playlists()[ZELDA]["pinned"], pinned)

    def test_unpinning_removes_only_the_app_playlist(self):
        self.playlists()
        pinned = self.client.post(f"/api/channels/{self.channel}/youtube-playlists/{ZELDA}/pin", json={}).json["id"]
        self.assertEqual(self.client.delete(f"/api/channels/{self.channel}/youtube-playlists/{ZELDA}/pin",
                                            json={}).status_code, 200)
        self.assertNotIn(pinned, {item["id"] for item in self.client.get("/api/state").json["playlists"]})
        self.assertIsNone(self.playlists()[ZELDA]["pinned"])
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM video").fetchone()[0], 2)

    def test_catalog_backup_keeps_the_pin(self):
        self.playlists()
        pinned = self.client.post(f"/api/channels/{self.channel}/youtube-playlists/{ZELDA}/pin", json={}).json["id"]
        lines = [json.loads(line) for line in self.client.get("/api/system/backup").get_data(as_text=True).splitlines()]
        self.assertIn({"table": "playlist_link", "row": {"playlist_id": pinned, "source": SOURCE, "youtube_id": ZELDA}},
                      lines)

    def test_playlists_removed_on_youtube_disappear_after_a_refresh(self):
        self.playlists()
        self.listing.pop()
        self.client.post(f"/api/channels/{self.channel}/youtube-playlists/refresh", json={})
        self.assertEqual(list(self.playlists()), [ZELDA])

    @staticmethod
    def items(db, playlist_id):
        return {row[0] for row in db.execute("SELECT video_id FROM playlist_item WHERE playlist_id=?", (playlist_id,))}


if __name__ == "__main__":
    unittest.main()
