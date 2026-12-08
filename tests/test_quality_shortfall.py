import json
import tempfile
import unittest
from pathlib import Path

import collector
from app import create_app, quality_shortfall


class QualityShortfallTests(unittest.TestCase):
    def test_reports_only_when_youtube_lacked_the_requested_tier(self):
        row = {"prefs": "{}"}
        cases = (
            ({"quality_requested": "480", "width": 640, "height": 360}, (480, 360)),
            ({"quality_requested": "480", "width": 854, "height": 480}, None),
            ({"quality_requested": "480", "width": 640, "height": 480}, None),
            ({"quality_requested": "1080", "width": 1920, "height": 800}, None),
            ({"quality_requested": "1080", "width": 1280, "height": 720}, (1080, 720)),
            ({"quality_requested": "480", "width": 360, "height": 640}, (480, 360)),
            ({"quality_requested": "720", "width": 720, "height": 1280}, None),
            ({"quality_requested": "best", "width": 640, "height": 360}, None),
            ({"quality_requested": "480", "height": 360}, (480, 360)),
            ({"quality_requested": "480"}, None),
            ({"quality_requested": "480", "width": 640, "height": "360"}, None),
        )
        for meta, expected in cases:
            with self.subTest(meta=meta):
                self.assertEqual(quality_shortfall(row, meta), expected)

    def test_videos_saved_before_the_field_use_their_queued_preferences(self):
        meta = {"width": 640, "height": 360}
        self.assertEqual(quality_shortfall({"prefs": json.dumps({"quality": "480"})}, meta), (480, 360))
        self.assertIsNone(quality_shortfall({"prefs": json.dumps({"quality": "360"})}, meta))
        self.assertIsNone(quality_shortfall({"prefs": "not json"}, meta))
        self.assertIsNone(quality_shortfall({"prefs": None}, meta))

    def test_library_and_activity_log_carry_the_warning(self):
        with tempfile.TemporaryDirectory() as temp:
            app = create_app(Path(temp) / "data", Path(temp) / "archive", workers=False)
            archive = app.extensions["archive"]
            client = app.test_client()
            channel_id = client.post("/api/channels", json={"name": "Capped", "overrides": {"quality": "480"}}).json["id"]
            for number, (width, height) in enumerate(((640, 360), (854, 480)), 1):
                video_id = f"cap{number:08d}"
                with archive.db() as db:
                    channel = archive.channel(db, channel_id)
                    entry = {"id": video_id, "title": f"Video {number}", "kind": "videos",
                             "url": f"https://youtu.be/{video_id}"}
                    archive.enqueue(db, entry, channel, archive.effective(db, channel))
                    folder = archive.library / channel["folder"] / f"Video [{video_id}]"
                    folder.mkdir(parents=True)
                    (folder / "main.mp4").write_bytes(b"fixture")
                    collector.write_manifest(folder, {"title": entry["title"], "filename": "main.mp4",
                                                      "quality_requested": "480", "width": width, "height": height})
                    db.execute("UPDATE video SET pending_folder=?, pending_channel=? WHERE id=?",
                               (str(folder.relative_to(archive.library)), channel_id, video_id))
                    archive.finish_publish(db, db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone())

            for summary in ("0", "1"):
                videos = {video["id"]: video for video in
                          client.get("/api/videos", query_string={"summary": summary}).json["videos"]}
                self.assertEqual((videos["cap00000001"]["quality_unavailable"], videos["cap00000001"]["quality_saved"]),
                                 (480, 360))
                self.assertNotIn("quality_unavailable", videos["cap00000002"])

            with archive.db() as db:
                events = db.execute("SELECT severity, detail FROM system_event WHERE code='quality_unavailable'").fetchall()
            self.assertEqual([tuple(event) for event in events], [("warning", "Video 1 · 480p → 360p")])


if __name__ == "__main__":
    unittest.main()
