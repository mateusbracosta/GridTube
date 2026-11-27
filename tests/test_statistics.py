import tempfile
import unittest
from pathlib import Path

from app import create_app


class WatchTimeStatisticsTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        app = create_app(root / "data", root / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]

    def record(self, day, seconds):
        return self.client.post("/api/watch-time", json={"day": day, "seconds": seconds})

    def test_watch_time_accumulates_and_periods_aggregate(self):
        self.assertEqual(self.record("2026-11-26", 30).status_code, 200)
        self.assertEqual(self.record("2026-11-26", 45).status_code, 200)
        self.assertEqual(self.record("2026-11-24", 60).status_code, 200)
        self.assertEqual(self.record("2026-11-24", 60).status_code, 200)
        self.assertEqual(self.record("2026-10-31", 60).status_code, 200)
        response = self.client.get("/api/statistics?today=2026-11-26&week=2026-11-23&month=2026-11-01")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"today": 75, "week": 195, "month": 195, "all_time": 255})

    def test_records_are_bounded_and_input_is_validated(self):
        for day, seconds in (("2026-02-30", 10), ("2026-11-26", 0), ("2026-11-26", 61),
                             ("2026-11-26", True), ("2026-11-26x", 1)):
            self.assertEqual(self.record(day, seconds).status_code, 400)
        with self.archive.db() as db:
            db.execute("INSERT INTO watch_time(day,seconds) VALUES('2026-11-26',86400)")
        self.record("2026-11-26", 60)
        stats = self.client.get("/api/statistics?today=2026-11-26&week=2026-11-23&month=2026-11-01")
        self.assertEqual(stats.json["today"], 86400)
        self.assertEqual(stats.json["all_time"], 86400)

    def test_invalid_or_reversed_periods_are_rejected(self):
        for query in ("today=bad&week=2026-11-23&month=2026-11-01",
                      "today=2026-11-26&week=2026-11-27&month=2026-11-01",
                      "today=2026-11-26&week=2026-11-23&month=2026-12-01"):
            self.assertEqual(self.client.get(f"/api/statistics?{query}").status_code, 400)


if __name__ == "__main__":
    unittest.main()
