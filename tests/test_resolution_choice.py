import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import collector
from app import create_app, picked_resolution


def picture(width, height, format_id="v"):
    return {"format_id": format_id, "vcodec": "vp9", "acodec": "none", "width": width, "height": height}


class OfferedResolutionTests(unittest.TestCase):
    def test_each_picture_is_listed_under_the_limit_that_reaches_it(self):
        cases = (
            ([(256, 144), (640, 360), (1280, 720), (1920, 1080)], [144, 360, 720, 1080]),
            ([(1080, 1920), (360, 640)], [360, 1080]),
            ([(1920, 800)], [1080]),
            ([(854, 360)], [480]),
            ([(640, 480), (480, 360)], [360, 480]),
            ([(7680, 4320)], [4320]),
        )
        for sizes, expected in cases:
            with self.subTest(sizes=sizes):
                self.assertEqual(collector.offered_resolutions([picture(*size) for size in sizes]), expected)

    def test_audio_protected_and_unusable_formats_are_not_offered(self):
        formats = [{"format_id": "a", "vcodec": "none", "acodec": "opus"},
                   {**picture(1280, 720), "has_drm": True},
                   {**picture(854, 480), "format_id": ""},
                   {"format_id": "s", "vcodec": "none", "width": 160, "height": 90},
                   picture(640, 360)]
        self.assertEqual(collector.offered_resolutions(formats), [360])

    def test_download_stops_before_fetching_when_the_limit_is_not_offered(self):
        info = {"id": "abcdefghijk", "title": "Fixture", "duration": 60,
                "formats": [picture(640, 360), picture(1280, 720)]}
        prefs = {"quality": "480", "audio": "original", "subtitles": "none", "auto_subtitles": False,
                 "download_mode": "compact", "shorts": "include", "lives": "include", "max_duration": 0}
        with tempfile.TemporaryDirectory() as temp, mock.patch.object(collector, "read_video", return_value=info), \
                mock.patch.object(collector, "format_choice") as choice:
            with self.assertRaises(collector.ResolutionChoiceNeeded) as caught:
                collector.download("https://youtu.be/abcdefghijk", prefs, Path(temp) / "work",
                                   Path(temp) / "bundle", lambda *args, **kwargs: None, on_title=lambda title: None)
        self.assertEqual(caught.exception.offered, [360, 720])
        choice.assert_not_called()

    def test_bulk_choices_follow_what_each_video_offers(self):
        offered = [144, 360, 720, 1080]
        self.assertEqual(picked_resolution("below", "480", offered), "360")
        self.assertEqual(picked_resolution("above", "480", offered), "720")
        self.assertEqual(picked_resolution("below", "480", [720]), "720")
        self.assertEqual(picked_resolution("above", "2160", offered), "1080")
        self.assertEqual(picked_resolution("720", "480", offered), "720")
        self.assertIsNone(picked_resolution("480", "480", offered))
        self.assertIsNone(picked_resolution("below", "480", None))
        self.assertEqual(picked_resolution("best", "480", offered), "best")


class ResolutionChoiceApiTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = create_app(Path(temp.name) / "data", Path(temp.name) / "archive", workers=False)
        self.archive = app.extensions["archive"]
        self.client = app.test_client()
        self.channel_id = self.client.post("/api/channels", json={"name": "Capped",
                                                                  "overrides": {"quality": "480"}}).json["id"]

    def queue(self, video_id, offered=None):
        with self.archive.db() as db:
            channel = self.archive.channel(db, self.channel_id)
            entry = {"id": video_id, "title": video_id, "kind": "videos", "url": f"https://youtu.be/{video_id}"}
            self.archive.enqueue(db, entry, channel, self.archive.effective(db, channel))
            if offered:
                row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
                self.archive.await_resolution_choice(db, row, offered)

    def stored(self, video_id):
        with self.archive.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
        return row["state"], row["error"], json.loads(row["prefs"])["quality"]

    def test_waiting_video_is_listed_with_its_options_and_logged(self):
        self.queue("wait0000001", [360, 720])
        video = self.client.get("/api/videos", query_string={"summary": "1", "state": "jobs"}).json["videos"][0]
        self.assertEqual((video["state"], video["error"]), ("failed", "resolution_choice"))
        self.assertEqual((video["requested_quality"], video["offered_resolutions"]), ("480", [360, 720]))
        with self.archive.db() as db:
            events = db.execute("SELECT severity, detail FROM system_event WHERE code='resolution_choice'").fetchall()
        self.assertEqual([tuple(event) for event in events], [("warning", "wait0000001 · 480p")])

    def test_all_waiting_videos_can_change_at_once(self):
        self.queue("wait0000001", [360, 720])
        self.queue("wait0000002", [144, 240])
        self.queue("queued00001")
        response = self.client.post("/api/videos/resolution", json={"all": True, "quality": "below"})
        self.assertEqual(response.json, {"changed": 2, "skipped": 0})
        self.assertEqual(self.stored("wait0000001"), ("queued", None, "360"))
        self.assertEqual(self.stored("wait0000002"), ("queued", None, "240"))
        self.assertEqual(self.stored("queued00001"), ("queued", None, "480"))

    def test_selected_videos_without_the_option_stay_waiting(self):
        self.queue("wait0000001", [360, 720])
        self.queue("wait0000002", [144, 240])
        self.queue("queued00001")
        response = self.client.post("/api/videos/resolution", json={
            "ids": ["wait0000001", "wait0000002", "queued00001"], "quality": "720"})
        self.assertEqual(response.json, {"changed": 2, "skipped": 1})
        self.assertEqual(self.stored("wait0000001"), ("queued", None, "720"))
        self.assertEqual(self.stored("wait0000002"), ("failed", "resolution_choice", "480"))
        self.assertEqual(self.stored("queued00001"), ("queued", None, "720"))

    def test_a_newer_listing_accepts_a_resolution_that_appeared_later(self):
        self.queue("wait0000001", [360])
        with mock.patch.object(collector, "read_resolutions", return_value=[360, 1080]):
            self.client.post("/api/resolutions", json={"url": "https://youtu.be/wait0000001"})
        response = self.client.post("/api/videos/resolution", json={"ids": ["wait0000001"], "quality": "1080"})
        self.assertEqual(response.json, {"changed": 1, "skipped": 0})
        self.assertEqual(self.stored("wait0000001"), ("queued", None, "1080"))

    def test_invalid_choices_are_rejected(self):
        for payload in ({"all": True, "quality": "500"}, {"quality": "720"}, {"ids": [], "quality": "720"},
                        {"all": True}, {"ids": "wait0000001", "quality": "720"}):
            with self.subTest(payload=payload):
                response = self.client.post("/api/videos/resolution", json=payload)
                self.assertEqual((response.status_code, response.json["error"]), (400, "invalid_resolution_choice"))

    def test_resolution_listing_is_cached_and_reports_failures(self):
        url = {"url": "https://www.youtube.com/watch?v=abcdefghijk"}
        with mock.patch.object(collector, "read_resolutions", return_value=[360, 1080]) as read:
            first = self.client.post("/api/resolutions", json=url)
            second = self.client.post("/api/resolutions", json=url)
        self.assertEqual(first.json, {"id": "abcdefghijk", "resolutions": [360, 1080]})
        self.assertEqual(second.json, first.json)
        self.assertEqual(read.call_count, 1)
        with mock.patch.object(collector, "read_resolutions", side_effect=OSError("offline")), \
                self.assertLogs(level="WARNING"):
            failed = self.client.post("/api/resolutions", json={"url": "https://youtu.be/otheridhere"})
        self.assertEqual((failed.status_code, failed.json["error"]), (502, "resolutions_unavailable"))

    def test_resolution_picked_for_a_selection_applies_only_to_those_videos(self):
        source = "https://www.youtube.com/@fixture"
        channel_id = self.client.post("/api/channels", json={"name": "Remote",
                                                             "overrides": {"quality": "480"}}).json["id"]
        with self.archive.db() as db:
            db.execute("UPDATE channel SET source=? WHERE id=?", (source, channel_id))
            db.execute("INSERT INTO scan(source,name,state) VALUES(?,?,'ready')", (source, "Remote"))
            for video_id in ("scan0000001", "scan0000002"):
                db.execute("INSERT INTO entry(source,id,title,url,kind,ordinal) VALUES(?,?,?,?,'videos',0)",
                           (source, video_id, video_id, f"https://youtu.be/{video_id}"))
        queue = f"/api/channels/{channel_id}/queue"
        first = self.client.post(queue, json={"selected": ["scan0000001"], "capture_overrides": {"quality": "360"}})
        second = self.client.post(queue, json={"selected": ["scan0000002"]})
        self.assertEqual((first.json["queued"], second.json["queued"]), (1, 1))
        self.assertEqual(self.stored("scan0000001")[2], "360")
        self.assertEqual(self.stored("scan0000002")[2], "480")


if __name__ == "__main__":
    unittest.main()
