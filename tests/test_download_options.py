import json
import subprocess
import unittest

import collector

from test_full_backup_takeout import FOLDER, VIDEO, Library
from test_library_check import wait_for_check


class DownloadOptionTests(Library):
    def row(self, video_id=VIDEO):
        with self.archive.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
        return row, json.loads(row["prefs"]), json.loads(row["capture_overrides"]), json.loads(row["metadata"] or "{}")

    def test_a_single_link_keeps_its_own_missing_resolution_rule(self):
        response = self.client.post("/api/downloads", json={"url": "https://youtu.be/bbbbbbbbbbb", "quality_fallback": "above"})
        self.assertEqual(response.json["queued"], 1)
        self.assertEqual(self.row("bbbbbbbbbbb")[3].get("quality_fallback"), "above")
        plain = self.client.post("/api/downloads", json={"url": "https://youtu.be/ccccccccccc"})
        self.assertEqual(plain.json["queued"], 1)
        self.assertNotIn("quality_fallback", self.row("ccccccccccc")[3])
        wrong = self.client.post("/api/downloads", json={"url": "https://youtu.be/ddddddddddd", "quality_fallback": "sideways"})
        self.assertEqual(wrong.json["error"], "invalid_resolution_choice")

    def test_a_retry_can_choose_the_rule(self):
        self.client.post("/api/downloads", json={"url": "https://youtu.be/bbbbbbbbbbb"})
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='failed',error='network' WHERE id='bbbbbbbbbbb'")
        self.client.post("/api/videos/bbbbbbbbbbb/retry", json={"overrides": {"quality": "480"}, "quality_fallback": "below"})
        row, prefs, overrides, metadata = self.row("bbbbbbbbbbb")
        self.assertEqual((row["state"], prefs["quality"], overrides, metadata.get("quality_fallback")),
                         ("queued", "480", {"quality": "480"}, "below"))

    def test_download_again_with_other_options_keeps_the_current_copy_until_replaced(self):
        response = self.client.post(f"/api/videos/{VIDEO}/redownload", json={"overrides": {"quality": "360"},
                                                                            "quality_fallback": "below"})
        self.assertEqual(response.status_code, 200, response.json)
        row, prefs, overrides, metadata = self.row()
        self.assertEqual((row["state"], prefs["quality"], overrides["quality"], metadata["redownloading"]),
                         ("queued", "360", "360", True))
        self.assertEqual((metadata["filename"], metadata["quality_fallback"]), ("Part 1.mp4", "below"))
        self.assertTrue((self.archive.library / FOLDER / "Part 1.mp4").exists())
        # Without options, the video is captured again with the ones it had.
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready' WHERE id=?", (VIDEO,))
        self.client.post(f"/api/videos/{VIDEO}/redownload", json={})
        self.assertEqual(self.row()[2], {"quality": "360"})
        self.assertEqual(self.client.post(f"/api/videos/{VIDEO}/redownload",
                                          json={"overrides": {"shorts": "only"}}).status_code, 400)

    def test_listed_videos_carry_their_download_options(self):
        with self.archive.db() as db:
            db.execute("UPDATE video SET capture_overrides=? WHERE id=?", (json.dumps({"quality": "480"}), VIDEO))
        videos = self.client.get("/api/videos?summary=1").json["videos"]
        self.assertEqual(videos[0]["capture_overrides"], {"quality": "480"})


class ArchiveCheckTests(Library):
    def check(self, repair):
        response = self.client.post("/api/system/library/check", json={"repair": repair})
        self.assertEqual(response.status_code, 202, response.json)
        status = wait_for_check(self)
        self.assertEqual(status["state"], "done", status)
        return status["counts"]

    def metadata(self):
        with self.archive.db() as db:
            row = db.execute("SELECT state,metadata FROM video WHERE id=?", (VIDEO,)).fetchone()
        return row["state"], json.loads(row["metadata"])

    def test_an_unreadable_file_is_flagged_and_can_be_repaired(self):
        result = self.check(False)
        self.assertEqual((result["incomplete"], result["repairing"]), (1, 0))
        state, metadata = self.metadata()
        self.assertEqual((state, metadata["media_incomplete"]), ("ready", "download"))
        result = self.check(True)
        self.assertEqual((result["incomplete"], result["repairing"]), (1, 1))
        state, metadata = self.metadata()
        self.assertEqual((state, metadata["redownloading"]), ("queued", True))
        self.assertTrue((self.archive.library / FOLDER / "Part 1.mp4").exists())
        events = [row["code"] for row in self.client.get("/api/system").json["events"]]
        self.assertIn("media_redownloading", events)
        self.assertEqual(self.client.post("/api/system/library/check", json={"repair": "yes"}).status_code, 400)

    def test_the_check_reports_progress_and_runs_once_at_a_time(self):
        with self.archive.library_check_lock:
            self.archive.library_check = {"state": "running", "done": 3, "total": 10}
        self.assertEqual(self.client.get("/api/system/library/check").json["done"], 3)
        self.assertEqual(self.client.post("/api/system/library/check", json={}).json["error"], "library_check_running")
        with self.archive.library_check_lock:
            self.archive.library_check = {"state": "idle"}
        self.assertEqual(self.check(False)["incomplete"], 1)
        status = self.client.get("/api/system/library/check").json
        self.assertEqual((status["done"], status["total"]), (1, 1))

    def test_a_complete_file_is_left_alone_and_a_silent_one_is_damaged(self):
        target = self.archive.library / FOLDER / "Part 1.mp4"
        complete = ["-f", "lavfi", "-i", "color=c=black:s=64x36:r=5:d=2", "-f", "lavfi", "-i", "anullsrc=r=8000:cl=mono",
                    "-t", "2", "-c:v", "libx264", "-c:a", "aac", "-shortest"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *complete, str(target)], check=True)
        with self.archive.db() as db:
            db.execute("UPDATE video SET metadata=? WHERE id=?",
                       (json.dumps({"title": "Part 1", "filename": "Part 1.mp4", "duration": 2}), VIDEO))
        self.assertEqual(self.check(True)["incomplete"], 0)
        self.assertEqual(self.metadata()[0], "ready")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=64x36:r=5:d=2",
                        "-c:v", "libx264", str(target)], check=True)
        self.assertEqual(self.check(False)["incomplete"], 1)


class HiddenEntryTests(unittest.TestCase):
    def test_private_and_deleted_playlist_entries_are_left_out(self):
        listed = [{"id": "aaaaaaaaaaa", "title": "Kept"}, {"id": "bbbbbbbbbbb", "title": "[Private video]"},
                  {"id": "ccccccccccc", "title": "[Deleted video]"}, {"id": "ddddddddddd", "title": "Members", "availability": "subscriber_only"},
                  {"id": "eeeeeeeeeee", "title": "Public", "availability": "public"},
                  {"id": "fffffffffff", "title": "[Vídeo privado]"}, {"id": "ggggggggggg", "title": "[Live] Music", "duration": 300}]
        self.assertEqual([video["id"] for entry in listed if (video := collector.catalog_video(entry))],
                         ["aaaaaaaaaaa", "eeeeeeeeeee", "ggggggggggg"])


if __name__ == "__main__":
    unittest.main()
