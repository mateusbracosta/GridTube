import tempfile
import unittest
from pathlib import Path

from app import create_app


class WatchTimeStatisticsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        self.data = root / "data"
        self.archive_path = root / "archive"
        app = create_app(self.data, self.archive_path, workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]

    def add_ready_video(self, video_id):
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready' WHERE id=?", (video_id,))

    def record(self, day, seconds, normal_seconds=None):
        data = {"day": day, "seconds": seconds}
        if normal_seconds is not None:
            data["normal_seconds"] = normal_seconds
        return self.client.post("/api/watch-time", json=data)

    def test_watch_time_accumulates_and_periods_aggregate(self):
        self.assertEqual(self.record("2026-11-26", 30, 60).status_code, 200)
        self.assertEqual(self.record("2026-11-26", 45, 45).status_code, 200)
        self.assertEqual(self.record("2026-11-24", 60, 30).status_code, 200)
        self.assertEqual(self.record("2026-11-24", 60, 90).status_code, 200)
        self.assertEqual(self.record("2026-10-31", 60, 120).status_code, 200)
        response = self.client.get("/api/statistics?today=2026-11-26&week=2026-11-23&month=2026-11-01")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"today": 75, "week": 195, "month": 195, "all_time": 255,
                                        "normal_today": 105, "normal_week": 225, "normal_month": 225,
                                        "normal_all_time": 345,
                                        "videos_today": 0, "videos_week": 0, "videos_month": 0,
                                        "videos_all_time": 0, "completed_today": 0, "completed_week": 0,
                                        "completed_month": 0, "completed_all_time": 0})

    def test_records_are_bounded_and_input_is_validated(self):
        for day, seconds in (("2026-02-30", 10), ("2026-11-26", 0), ("2026-11-26", 61),
                             ("2026-11-26", True), ("2026-11-26x", 1)):
            self.assertEqual(self.record(day, seconds).status_code, 400)
        for normal_seconds in (-1, 121, True, 0):
            self.assertEqual(self.record("2026-11-26", 0, normal_seconds).status_code, 400)
        self.assertEqual(self.record("2026-11-26", 60, 121).status_code, 400)
        with self.archive.db() as db:
            db.execute("INSERT INTO watch_time(day,seconds) VALUES('2026-11-26',86400)")
        self.record("2026-11-26", 60)
        stats = self.client.get("/api/statistics?today=2026-11-26&week=2026-11-23&month=2026-11-01")
        self.assertEqual(stats.json["today"], 86400)
        self.assertEqual(stats.json["all_time"], 86400)

    def test_existing_watch_time_table_migrates_normal_duration_from_real_duration(self):
        with self.archive.db() as db:
            db.execute("INSERT INTO watch_time(day,seconds,normal_seconds) VALUES('2026-11-26',125,250)")
            db.execute("ALTER TABLE watch_time DROP COLUMN normal_seconds")
        app = create_app(self.data, self.archive_path, workers=False)
        with app.extensions["archive"].db() as db:
            columns = {row["name"] for row in db.execute("PRAGMA table_info(watch_time)")}
            self.assertIn("normal_seconds", columns)
            self.assertEqual(db.execute("SELECT normal_seconds FROM watch_time WHERE day='2026-11-26'").fetchone()[0], 125)

    def test_invalid_or_reversed_periods_are_rejected(self):
        for query in ("today=bad&week=2026-11-23&month=2026-11-01",
                      "today=2026-11-26&week=2026-11-27&month=2026-11-01",
                      "today=2026-11-26&week=2026-11-23&month=2026-12-01"):
            self.assertEqual(self.client.get(f"/api/statistics?{query}").status_code, 400)

    def test_watched_video_counts_are_distinct_per_period_and_included_in_backup(self):
        first, second = "fixture0001", "fixture0002"
        self.add_ready_video(first)
        self.add_ready_video(second)
        for day, video_id, completed in (("2026-11-26", first, False), ("2026-11-26", first, True),
                                         ("2026-11-24", first, False), ("2026-11-20", second, True)):
            response = self.client.post("/api/watch-video", json={"day": day, "video_id": video_id,
                                                                  "completed": completed})
            self.assertEqual(response.status_code, 200, response.json)
        response = self.client.get("/api/statistics?today=2026-11-26&week=2026-11-23&month=2026-11-01")
        self.assertEqual(response.json["videos_today"], 1)
        self.assertEqual(response.json["videos_week"], 1)
        self.assertEqual(response.json["videos_month"], 2)
        self.assertEqual(response.json["videos_all_time"], 2)
        self.assertEqual(response.json["completed_today"], 1)
        self.assertEqual(response.json["completed_week"], 1)
        self.assertEqual(response.json["completed_month"], 2)
        self.assertEqual(response.json["completed_all_time"], 2)
        self.assertEqual(self.client.post("/api/watch-video", json={
            "day": "2026-11-26", "video_id": first, "completed": "yes"
        }).status_code, 400)
        with self.client.get("/api/system/backup") as backup:
            self.assertIn(b'"table": "watch_video_day"', backup.data)

    def test_existing_watch_video_table_migrates_with_completion_default(self):
        with self.archive.db() as db:
            db.execute("INSERT INTO watch_video_day(day,video_id) VALUES('2026-11-26','fixture0001')")
            db.execute("ALTER TABLE watch_video_day DROP COLUMN completed")
        app = create_app(self.data, self.archive_path, workers=False)
        with app.extensions["archive"].db() as db:
            columns = {row["name"] for row in db.execute("PRAGMA table_info(watch_video_day)")}
            self.assertIn("completed", columns)
            self.assertEqual(db.execute("SELECT completed FROM watch_video_day WHERE video_id='fixture0001'").fetchone()[0], 0)

    def test_invalid_video_view_is_rejected(self):
        self.add_ready_video("fixture0001")
        self.assertEqual(self.client.post("/api/watch-video", json={
            "day": "2026-02-30", "video_id": "fixture0001"
        }).status_code, 400)
        self.assertEqual(self.client.post("/api/watch-video", json={
            "day": "2026-11-26", "video_id": "invalid"
        }).status_code, 400)
        self.client.post("/api/downloads", json={"url": "https://youtu.be/fixture0002"})
        self.assertEqual(self.client.post("/api/watch-video", json={
            "day": "2026-11-26", "video_id": "fixture0002"
        }).status_code, 404)


    def test_week_starting_in_the_previous_month_is_accepted(self):
        self.assertEqual(self.record("2026-11-30", 60).status_code, 200)
        self.assertEqual(self.record("2026-12-01", 30).status_code, 200)
        response = self.client.get("/api/statistics?today=2026-12-02&week=2026-11-30&month=2026-12-01")
        self.assertEqual(response.status_code, 200)
        self.assertEqual((response.json["today"], response.json["week"], response.json["month"]), (0, 90, 30))


if __name__ == "__main__":
    unittest.main()
