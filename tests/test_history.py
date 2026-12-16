import io
import json
import tempfile
import unittest
from pathlib import Path

from app import create_app

TOKEN = "a1b2c3d4e5f6a1b2c3d4e5f6"


class WatchHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        app = create_app(root / "data", root / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]
        self.add_ready_video("abcdefghijk", "First video")
        self.add_ready_video("bcdefghijkl", "Second video")

    def add_ready_video(self, video_id, title):
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready', title=?, metadata=? WHERE id=?",
                       (title, json.dumps({"duration": 200, "thumbnail": "thumb.jpg"}), video_id))

    def report(self, day="2026-12-01", seconds=30, video="abcdefghijk", token=TOKEN, hour=21, weekday=1, position=40, **extra):
        return self.client.post("/api/watch-time", json={"day": day, "seconds": seconds, "normal_seconds": seconds * 2,
                                                          "session": token, "video_id": video, "hour": hour,
                                                          "weekday": weekday, "position": position, **extra})

    def history(self, page=0):
        return self.client.get(f"/api/history?page={page}").json

    def test_reports_without_a_session_still_count_but_leave_no_history(self):
        response = self.client.post("/api/watch-time", json={"day": "2026-12-01", "seconds": 30})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.history()["items"], [])

    def test_a_session_accumulates_and_keeps_a_copy_of_the_video(self):
        self.assertEqual(self.report(seconds=30, position=30).status_code, 200)
        self.assertEqual(self.report(seconds=20, position=55).status_code, 200)
        item, = self.history()["items"]
        self.assertEqual((item["day"], item["video_id"], item["title"], item["seconds"], item["sessions"], item["duration"],
                          item["end_position"], item["completed"], item["available"]),
                         ("2026-12-01", "abcdefghijk", "First video", 50, 1, 200, 55.0, 0, True))
        self.assertEqual(item["thumbnail"], "thumb.jpg")
        self.assertEqual(self.client.delete("/api/videos/abcdefghijk", json={"disk": False}).status_code, 200)
        item, = self.history()["items"]
        self.assertFalse(item["available"])
        self.assertEqual(item["title"], "First video")
        self.assertIsNone(item["thumbnail"])

    def test_completion_survives_the_final_request_arriving_first(self):
        response = self.client.post("/api/watch-video", json={"day": "2026-12-01", "video_id": "abcdefghijk", "completed": True,
                                                              "session": TOKEN, "hour": 21, "weekday": 1, "position": 200})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.report(seconds=10).status_code, 200)
        item, = self.history()["items"]
        self.assertEqual((item["completed"], item["seconds"]), (1, 10))

    def test_entries_are_grouped_per_day_and_listed_newest_day_first(self):
        self.report(day="2026-12-01", token="aaaaaaaa1")
        self.report(day="2026-12-02", token="bbbbbbbb2")
        self.report(day="2026-12-02", token="cccccccc3", video="bcdefghijkl")
        self.report(day="2026-12-02", token="dddddddd4")
        items = self.history()["items"]
        self.assertEqual([i["day"] for i in items], ["2026-12-02", "2026-12-02", "2026-12-01"])
        by_video = {(i["day"], i["video_id"]): i["sessions"] for i in items}
        self.assertEqual(by_video, {("2026-12-02", "abcdefghijk"): 2, ("2026-12-02", "bcdefghijkl"): 1, ("2026-12-01", "abcdefghijk"): 1})

    def test_history_is_paged(self):
        with self.archive.db() as db:
            for number in range(45):
                db.execute("""INSERT INTO watch_session(id,video_id,title,day,hour,weekday,started_at,ended_at,seconds)
                    VALUES (?,?,?,?,?,?,?,?,?)""", (f"session{number:04d}", f"v{number:010d}", "T", f"2026-11-{number % 28 + 1:02d}", 1, 1, 1, number, 5))
        first, second = self.history(0), self.history(1)
        self.assertEqual((len(first["items"]), first["more"], len(second["items"]), second["more"]), (40, True, 5, False))
        self.assertEqual(self.client.get("/api/history?page=-1").status_code, 400)
        self.assertEqual(self.client.get("/api/history?page=x").status_code, 400)

    def test_remove_and_clear_leave_statistics_alone(self):
        self.report(day="2026-12-01", token="aaaaaaaa1")
        self.report(day="2026-12-02", token="bbbbbbbb2", video="bcdefghijkl")
        self.assertEqual(self.client.post("/api/history/remove", json={"day": "2026-12-01", "video_id": "abcdefghijk"}).status_code, 200)
        self.assertEqual([i["video_id"] for i in self.history()["items"]], ["bcdefghijkl"])
        self.report(day="2026-12-01", token="cccccccc3")
        self.assertEqual(self.client.post("/api/history/clear", json={"since": "2026-12-02"}).status_code, 200)
        self.assertEqual([i["day"] for i in self.history()["items"]], ["2026-12-01"])
        self.assertEqual(self.client.post("/api/history/clear", json={}).status_code, 200)
        self.assertEqual(self.history()["items"], [])
        stats = self.client.get("/api/statistics?today=2026-12-02&week=2026-11-30&month=2026-12-01").json
        self.assertEqual(stats["all_time"], 90)
        for body in ({"since": "2026-02-30"}, {"since": 5}):
            self.assertEqual(self.client.post("/api/history/clear", json=body).status_code, 400)
        self.assertEqual(self.client.post("/api/history/remove", json={"day": "2026-12-01", "video_id": "bad"}).status_code, 400)

    def test_pausing_stops_new_entries_but_not_statistics(self):
        self.assertEqual(self.client.put("/api/history/setting", json={"enabled": False}).json, {"enabled": False})
        self.report(token="aaaaaaaa1")
        data = self.history()
        self.assertEqual((data["items"], data["enabled"]), ([], False))
        stats = self.client.get("/api/statistics?today=2026-12-01&week=2026-11-30&month=2026-12-01").json
        self.assertEqual(stats["today"], 30)
        self.client.put("/api/history/setting", json={"enabled": True})
        self.report(token="bbbbbbbb2")
        self.assertEqual(len(self.history()["items"]), 1)
        self.assertEqual(self.client.put("/api/history/setting", json={"enabled": "yes"}).status_code, 400)

    def test_session_fields_are_validated(self):
        bad = ({"token": "short"}, {"token": "has space!!"}, {"video_id": "nope"}, {"hour": 24}, {"hour": True}, {"weekday": 7},
               {"position": -1}, {"position": "3"}, {"position": float("inf")})
        for change in bad:
            with self.subTest(change=change):
                self.assertEqual(self.report(**change).status_code, 400)
        self.assertEqual(self.history()["items"], [])
        mismatch = self.client.post("/api/watch-video", json={"day": "2026-12-01", "video_id": "bcdefghijkl", "session": TOKEN,
                                                              "hour": 1, "weekday": 1, "completed": True})
        self.assertEqual(mismatch.status_code, 200)
        self.client.post("/api/watch-video", json={"day": "2026-12-01", "video_id": "abcdefghijk", "session": TOKEN,
                                                   "hour": 1, "weekday": 1})
        item, = self.history()["items"]
        self.assertEqual(item["video_id"], "bcdefghijkl")

    def test_a_token_cannot_be_reused_for_another_video(self):
        self.report(seconds=20)
        self.report(seconds=20, video="bcdefghijkl")
        item, = self.history()["items"]
        self.assertEqual((item["video_id"], item["seconds"]), ("abcdefghijk", 20))

    def test_insights_cover_streaks_hours_channels_and_rewatches(self):
        for day in ("2026-12-01", "2026-12-02", "2026-12-03", "2026-12-07"):
            self.client.post("/api/watch-time", json={"day": day, "seconds": 10})
        self.report(day="2026-12-01", token="aaaaaaaa1", hour=21, weekday=1, seconds=40, position=100)
        self.report(day="2026-12-02", token="bbbbbbbb2", hour=8, weekday=2, seconds=20, position=50)
        insights = self.client.get("/api/statistics/insights").json
        self.assertEqual((insights["longest_streak"], insights["days_watched"], insights["sessions"]), (3, 4, 2))
        self.assertEqual((insights["by_hour"][21], insights["by_hour"][8], insights["by_weekday"][1], insights["by_weekday"][2]), (40, 20, 40, 20))
        self.assertEqual([c["seconds"] for c in insights["top_channels"]], [60])
        self.assertEqual([(r["video_id"], r["days"]) for r in insights["rewatched"]], [("abcdefghijk", 2)])
        self.assertEqual(insights["average_completion"], 0.5)
        self.assertTrue(insights["history_enabled"])

    def test_insights_on_an_empty_library(self):
        insights = self.client.get("/api/statistics/insights").json
        self.assertEqual((insights["longest_streak"], insights["sessions"], insights["average_completion"], insights["top_channels"]),
                         (0, 0, None, []))
        self.assertEqual(insights["by_hour"], [0] * 24)

    def test_history_is_part_of_a_backup(self):
        self.report()
        self.client.put("/api/history/setting", json={"enabled": False})
        export = self.client.get("/api/system/backup").data.decode()
        tables = {json.loads(line).get("table") for line in export.splitlines()}
        self.assertTrue({"watch_session", "app_option"} <= tables)
        row = next(json.loads(line)["row"] for line in export.splitlines() if json.loads(line).get("table") == "watch_session")
        self.assertFalse(self.archive.validate_backup_row("watch_session", dict(row)))
        for key, value in (("day", "2026-13-45"), ("id", "<script>"), ("hour", "21"), ("title", None), ("channel_id", "../x")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.archive.validate_backup_row("watch_session", {**row, key: value})
        with self.assertRaises(ValueError):
            self.archive.validate_backup_row("app_option", {"key": "other", "value": "on"})

    def test_removing_an_entry_needs_a_real_day(self):
        self.assertEqual(self.client.post("/api/history/remove", json={"day": "today", "video_id": "abcdefghijk"}).status_code, 400)

    def test_insights_name_channels_and_videos_by_their_latest_copy(self):
        self.report(day="2026-12-01")
        with self.archive.db() as db:
            db.execute("UPDATE watch_session SET title='Old title'")
            db.execute("UPDATE video SET title='New title' WHERE id='abcdefghijk'")
        self.report(day="2026-12-02", token="b1b2c3d4e5f6a1b2c3d4e5f6")
        rewatched = self.client.get("/api/statistics/insights").json["rewatched"]
        self.assertEqual(rewatched, [{"video_id": "abcdefghijk", "title": "New title", "days": 2}])


if __name__ == "__main__":
    unittest.main()
