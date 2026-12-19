import tempfile
import unittest
from pathlib import Path

from app import create_app


IDS = ["aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc"]


class QueueControlTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.open()
        for video_id in IDS:
            response = self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
            self.assertLess(response.status_code, 300, response.json)

    def open(self):
        self.app = create_app(self.root / "data", self.root / "archive", workers=False)
        self.client = self.app.test_client()
        self.archive = self.app.extensions["archive"]

    def states(self):
        with self.archive.db() as db:
            return {row["id"]: (row["state"], row["error"]) for row in db.execute("SELECT id,state,error FROM video")}

    def test_pause_survives_a_restart_and_shows_in_the_queue(self):
        self.assertEqual(self.client.post("/api/queue/pause", json={"paused": True}).json, {"paused": True})
        self.assertTrue(self.archive.capture_cancelled.is_set())
        self.open()
        listing = self.client.get("/api/videos?state=jobs&summary=1").json
        self.assertEqual(listing["queue"], {"paused": True, "failed": 0})
        self.client.post("/api/queue/pause", json={"paused": False})
        self.assertFalse(self.archive.queue_paused())
        self.assertEqual(self.client.post("/api/queue/pause", json={"paused": "yes"}).status_code, 400)
        self.assertNotIn("queue", self.client.get("/api/videos?summary=1").json)

    def test_a_paused_download_goes_back_to_the_queue(self):
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running',percent=40 WHERE id=?", (IDS[0],))
        self.archive.pause_queue(True)
        self.archive.capture_failed({"id": IDS[0]}, RuntimeError("interrupted"))
        self.assertEqual(self.states()[IDS[0]], ("queued", None))

    def test_without_a_pause_an_interrupted_download_still_fails(self):
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id=?", (IDS[0],))
        self.archive.capture_failed({"id": IDS[0]}, RuntimeError("network"))
        self.assertEqual(self.states()[IDS[0]][0], "failed")

    def test_retry_requeues_failures_but_not_resolution_choices(self):
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='failed',error='network' WHERE id IN (?,?)", IDS[:2])
            db.execute("UPDATE video SET state='failed',error='resolution_choice' WHERE id=?", (IDS[2],))
        self.assertEqual(self.client.get("/api/videos?state=jobs&summary=1").json["queue"]["failed"], 2)
        self.assertEqual(self.client.post("/api/queue/retry", json={}).json, {"retried": 2, "skipped": 0})
        states = self.states()
        self.assertEqual([states[video][0] for video in IDS], ["queued", "queued", "failed"])

    def test_cancel_all_empties_the_queue(self):
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='failed',error='resolution_choice' WHERE id=?", (IDS[2],))
        self.assertEqual(self.client.post("/api/queue/cancel", json={}).json, {"cancelled": 3, "failed": 0})
        self.assertEqual(self.states(), {})
        self.assertEqual(self.client.get("/api/videos?state=jobs&summary=1").json["total"], 0)


if __name__ == "__main__":
    unittest.main()
