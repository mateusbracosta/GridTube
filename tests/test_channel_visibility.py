import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import collector
from app import create_app


SOURCE = "https://www.youtube.com/channel/UCabcdefghijklmnopqrstuv"
LIST = "PLabcdefghij0123456789"


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        app = create_app(Path(folder.name) / "data", Path(folder.name) / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]

    def ready_loose(self, video_id="aaaaaaaaaaa"):
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
        bundle = self.archive.library / "Avulsos" / f"Part [{video_id}]"
        bundle.mkdir(parents=True)
        (bundle / "Part.mp4").write_bytes(b"x")
        meta = {"title": "Part", "filename": "Part.mp4", "source_channel": "Maluco Archive", "source_channel_url": SOURCE}
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready',title='Part',folder=?,metadata=? WHERE id=?",
                       (f"Avulsos/Part [{video_id}]", json.dumps(meta), video_id))

    def channels(self):
        return {channel["id"]: channel for channel in self.client.get("/api/state").json["channels"]}


class ChannelVisibilityTests(Base):
    def test_channels_can_be_hidden_from_the_sidebar(self):
        created = self.client.post("/api/channels", json={"name": "Local", "listed": False}).json["id"]
        self.assertEqual(self.channels()[created]["listed"], 0)
        self.client.put(f"/api/channels/{created}", json={"name": "Local", "overrides": {}, "listed": True})
        self.assertEqual(self.channels()[created]["listed"], 1)
        response = self.client.put(f"/api/channels/{created}", json={"name": "Local", "overrides": {}, "listed": "no"})
        self.assertEqual(response.status_code, 400)

    def test_a_loose_video_opens_its_channel_hidden_from_the_sidebar(self):
        self.ready_loose()
        first = self.client.post("/api/videos/aaaaaaaaaaa/source-channel", json={})
        self.assertEqual(first.status_code, 201)
        channel = self.channels()[first.json["id"]]
        self.assertEqual((channel["name"], channel["source"], channel["listed"], channel["auto"]),
                         ("Maluco Archive", SOURCE, 0, 0))
        again = self.client.post("/api/videos/aaaaaaaaaaa/source-channel", json={})
        self.assertEqual((again.status_code, again.json["id"]), (200, first.json["id"]))
        page = self.client.get(f"/api/videos?scope=channel:{first.json['id']}").json["videos"]
        self.assertEqual([video["id"] for video in page], ["aaaaaaaaaaa"])
        unfiled = self.client.get("/api/videos?scope=inbox").json["videos"]
        self.assertIn("aaaaaaaaaaa", [video["id"] for video in unfiled])
        added = self.client.post("/api/channels", json={"source": SOURCE, "name": "Maluco", "auto": True})
        self.assertEqual(added.json["id"], first.json["id"])
        channel = self.channels()[first.json["id"]]
        self.assertEqual((channel["name"], channel["listed"], channel["auto"]), ("Maluco", 1, 1))

    def test_a_video_without_a_known_channel_is_refused(self):
        self.client.post("/api/downloads", json={"url": "https://youtu.be/bbbbbbbbbbb"})
        response = self.client.post("/api/videos/bbbbbbbbbbb/source-channel", json={})
        self.assertEqual(response.json["error"], "source_channel_unknown")


class PlaylistResolutionTests(Base):
    def setUp(self):
        super().setUp()
        videos = [collector.catalog_video({"id": video_id, "title": f"Part {index}", "duration": 60})
                  for index, video_id in enumerate(["aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc"], 1)]
        reader = patch.object(collector, "read_playlist", return_value={"id": LIST, "title": "Traps", "videos": videos})
        reader.start()
        self.addCleanup(reader.stop)
        later = time.time() + 3600
        self.archive.resolution_cache["aaaaaaaaaaa"] = (later, [144, 360, 720])
        self.archive.resolution_cache["bbbbbbbbbbb"] = (later, [144, 360, 480, 720])

    def video(self, video_id):
        with self.archive.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
        return json.loads(row["prefs"])["quality"], json.loads(row["metadata"] or "{}"), row["state"]

    def download(self, fallback):
        return self.client.post("/api/playlist-downloads", json={
            "url": f"https://www.youtube.com/playlist?list={LIST}", "overrides": {"quality": "480"}, "quality_fallback": fallback})

    def test_known_gaps_are_resolved_and_the_rest_keep_the_rule(self):
        self.assertEqual(self.download("below").json["queued"], 3)
        self.assertEqual(self.video("aaaaaaaaaaa")[:2], ("360", {"duration": 60}))
        self.assertEqual(self.video("bbbbbbbbbbb")[:2], ("480", {"duration": 60}))
        self.assertEqual(self.video("ccccccccccc")[:2], ("480", {"duration": 60, "quality_fallback": "below"}))

    def test_the_rule_applies_when_the_download_finds_the_gap(self):
        self.download("above")
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id='ccccccccccc'")
        self.archive.capture_failed({"id": "ccccccccccc"}, collector.ResolutionChoiceNeeded([240, 720, 1080]))
        quality, metadata, state = self.video("ccccccccccc")
        self.assertEqual((quality, state, "quality_fallback" in metadata), ("720", "queued", False))
        # Without a rule the video waits for a choice, as before.
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id='ccccccccccc'")
        self.archive.capture_failed({"id": "ccccccccccc"}, collector.ResolutionChoiceNeeded([240, 1080]))
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT error FROM video WHERE id='ccccccccccc'").fetchone()[0], "resolution_choice")

    def test_the_rule_survives_the_start_of_the_download(self):
        # The download reads the video's details from YouTube before it finds the missing resolution.
        self.download("below")
        def download(url, prefs, work, bundle, progress, *, on_title, cancel=None, kind="videos", check_policy=None):
            check_policy("videos", {"id": "ccccccccccc", "title": "Part 3", "duration": 60})
            raise collector.ResolutionChoiceNeeded([144, 240])
        with self.archive.db() as db:
            item = dict(db.execute("SELECT * FROM video WHERE id='ccccccccccc'").fetchone())
            db.execute("UPDATE video SET state='running' WHERE id='ccccccccccc'")
        with patch.object(collector, "download", side_effect=download):
            with self.assertRaises(collector.ResolutionChoiceNeeded) as caught:
                self.archive.capture(item)
        self.archive.capture_failed(item, caught.exception)
        quality, metadata, state = self.video("ccccccccccc")
        self.assertEqual((quality, state, metadata.get("title")), ("240", "queued", "Part 3"))

    def test_the_global_preference_decides_when_nothing_else_was_chosen(self):
        response = self.client.put("/api/settings", json={"quality_fallback": "below"})
        self.assertLess(response.status_code, 300, response.json)
        self.client.post("/api/downloads", json={"url": "https://youtu.be/ddddddddddd", "overrides": {"quality": "480"}})
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id='ddddddddddd'")
        self.archive.capture_failed({"id": "ddddddddddd"}, collector.ResolutionChoiceNeeded([144, 360, 720]))
        self.assertEqual(self.video("ddddddddddd")[::2], ("360", "queued"))
        # A playlist that chose to ask still asks.
        self.download("ask")
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id='ccccccccccc'")
        self.archive.capture_failed({"id": "ccccccccccc"}, collector.ResolutionChoiceNeeded([144, 360]))
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT error FROM video WHERE id='ccccccccccc'").fetchone()[0], "resolution_choice")
        # Channels and single links cannot override it.
        self.assertEqual(self.client.post("/api/downloads", json={"url": "https://youtu.be/eeeeeeeeeee",
                                                                  "overrides": {"quality_fallback": "above"}}).status_code, 400)

    def test_asking_keeps_the_previous_behaviour(self):
        self.download("ask")
        self.assertEqual(self.video("aaaaaaaaaaa")[:2], ("480", {"duration": 60, "quality_fallback": "ask"}))
        self.assertEqual(self.download("sideways").json["error"], "invalid_resolution_choice")


if __name__ == "__main__":
    unittest.main()
