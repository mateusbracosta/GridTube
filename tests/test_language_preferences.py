import tempfile
import unittest
from pathlib import Path

from app import create_app


class LanguagePreferenceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        app = create_app(root / "data", root / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]

    def save(self, **values):
        current = self.client.get("/api/state").json["settings"]
        return self.client.put("/api/settings", json={**current, **values})

    def test_any_language_tag_is_accepted_for_audio_and_subtitles(self):
        for audio, subtitles in (("de", "ja"), ("zh-Hans", "pt-PT"), ("original", "both"), ("fil", "none"), ("pt-BR", "en")):
            with self.subTest(audio=audio, subtitles=subtitles):
                response = self.save(audio=audio, subtitles=subtitles)
                self.assertEqual(response.status_code, 200)
                self.assertEqual((response.json["audio"], response.json["subtitles"]), (audio, subtitles))

    def test_malformed_language_values_are_rejected(self):
        for field, value in (("audio", ""), ("audio", "en us"), ("audio", "x" * 40), ("audio", 5), ("audio", "en;rm"),
                             ("subtitles", "../x"), ("subtitles", "<b>"), ("subtitles", None), ("subtitles", ["en"])):
            with self.subTest(field=field, value=value):
                self.assertEqual(self.save(**{field: value}).status_code, 400)

    def test_a_chosen_subtitle_language_is_queued_for_new_videos(self):
        self.assertEqual(self.save(subtitles="ja").status_code, 200)
        self.client.post("/api/downloads", json={"url": "https://youtu.be/abcdefghijk"})
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready' WHERE id='abcdefghijk'")
            row = db.execute("SELECT * FROM video WHERE id='abcdefghijk'").fetchone()
            self.archive.queue_default_subtitles(db, row)
            jobs = [(job["kind"], job["code"]) for job in db.execute("SELECT kind, code FROM track_job")]
        self.assertEqual(jobs, [("subtitle", "ja")])


if __name__ == "__main__":
    unittest.main()
