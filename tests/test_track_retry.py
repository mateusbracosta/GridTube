import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import app as gridtube
import collector

DELAYS = gridtube.TRACK_RETRY_DELAYS


class Idle(Exception):
    pass


class TrackRetryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.app = gridtube.create_app(root / "data", root / "archive", workers=False)
        self.archive = self.app.extensions["archive"]
        self.client = self.app.test_client()
        self.now = 1_800_000_000
        clock = patch.object(gridtube, "timestamp", lambda: self.now)
        clock.start()
        self.addCleanup(clock.stop)
        for video_id in ("video000001", "video000002"):
            self.add_video(video_id)

    def add_video(self, video_id):
        with self.archive.db() as db:
            self.archive.enqueue(db, {"id": video_id, "url": f"https://youtu.be/{video_id}", "title": video_id,
                                      "kind": "videos"}, None, self.archive.effective(db, None))
            folder = self.archive.library / "Avulsos" / f"Video [{video_id}]"
            folder.mkdir(parents=True)
            (folder / "main.mp4").write_bytes(b"fixture")
            metadata = {"title": video_id, "filename": "main.mp4"}
            collector.write_manifest(folder, metadata)
            db.execute("UPDATE video SET state='ready',metadata=?,folder=? WHERE id=?",
                       (json.dumps(metadata), str(folder.relative_to(self.archive.library)), video_id))

    def add_job(self, video_id, state="queued", error=None, kind="subtitle", retry_at=0, attempts=0):
        with self.archive.db() as db:
            db.execute("""INSERT INTO track_job (video_id,kind,code,allow_auto,exact,state,error,retry_at,attempts)
                          VALUES (?,?,'pt-BR',1,0,?,?,?,?)""", (video_id, kind, state, error, retry_at, attempts))

    def job(self, video_id="video000001"):
        with self.archive.db() as db:
            return dict(db.execute("SELECT * FROM track_job WHERE video_id=?", (video_id,)).fetchone())

    def requeue(self):
        with self.archive.db() as db:
            return self.archive.requeue_rate_limited_track(db)

    def events(self):
        with self.archive.db() as db:
            return db.execute("SELECT count(*) FROM system_event WHERE code='track_rate_limited'").fetchone()[0]

    def run_worker_until_idle(self):
        def idle(*_):
            raise Idle

        with patch.object(self.archive, "fetch_queued_track", side_effect=collector.TrackRateLimited("120")), \
                patch.object(self.archive.changed, "wait", idle), self.assertRaises(Idle):
            self.archive.download_loop()

    def test_waits_grow_and_stop_after_the_last_attempt(self):
        self.add_job("video000001")
        failures = 0
        while True:
            self.run_worker_until_idle()
            failures += 1
            job = self.job()
            self.assertEqual((job["state"], job["error"], job["retry_at"]), ("failed", "track_rate_limited", self.now + 120))
            due = gridtube.automatic_track_retry(job)
            if due is None:
                break
            self.assertEqual(due, job["retry_at"] + DELAYS[failures - 1])
            self.now = due - 1
            self.assertFalse(self.requeue())
            self.now = max(due, self.archive.next_track_retry)
            self.assertTrue(self.requeue())
            self.assertEqual((self.job()["state"], self.job()["attempts"]), ("queued", failures))
        self.assertEqual(failures, len(DELAYS) + 1)
        self.now += 10 * DELAYS[-1]
        self.assertFalse(self.requeue())
        self.assertEqual(self.events(), 2, "only the first refusal and the last one are logged")

    def test_a_missing_track_is_a_warning(self):
        self.add_job("video000001")

        def idle(*_):
            raise Idle

        with patch.object(self.archive, "fetch_queued_track", side_effect=ValueError("track_unavailable")), \
                patch.object(self.archive.changed, "wait", idle), self.assertRaises(Idle):
            self.archive.download_loop()
        with self.archive.db() as db:
            severity = db.execute("SELECT severity FROM system_event WHERE code='track_unavailable'").fetchone()[0]
        self.assertEqual((self.job()["state"], severity), ("failed", "warning"))

    def test_releases_one_job_at_a_time(self):
        for video_id in ("video000001", "video000002"):
            self.add_job(video_id, "failed", "track_rate_limited", retry_at=self.now - 2 * DELAYS[0])
        self.assertTrue(self.requeue())
        self.assertFalse(self.requeue())
        self.assertEqual([self.job(v)["state"] for v in ("video000001", "video000002")], ["queued", "failed"])
        self.now += 60
        self.assertTrue(self.requeue())

    def test_other_failures_and_audio_are_left_to_the_user(self):
        self.add_job("video000001", "failed", "track_unavailable", retry_at=0)
        self.add_job("video000002", "failed", "track_rate_limited", kind="audio", retry_at=0)
        self.now += 10 * DELAYS[-1]
        self.assertFalse(self.requeue())

    def test_api_reports_the_next_attempt_and_manual_retry_resets_the_count(self):
        self.add_job("video000001", "failed", "track_rate_limited", retry_at=self.now - 1, attempts=3)
        with patch.object(self.archive, "schedule_video_origin"):
            job = self.client.get("/api/videos/video000001/tracks").json["jobs"][0]
        self.assertEqual(job["auto_retry_at"], self.now - 1 + DELAYS[3])
        self.assertNotIn("attempts", job)
        response = self.client.post("/api/videos/video000001/tracks",
                                    json={"kind": "subtitle", "code": "pt-BR", "retry": True})
        self.assertTrue(response.json["queued"])
        self.assertEqual((self.job()["state"], self.job()["attempts"]), ("queued", 0))

    def test_backups_without_the_attempt_count_still_restore(self):
        self.add_job("video000001", "failed", "track_rate_limited", retry_at=5, attempts=2)
        lines = self.client.get("/api/system/backup").data.decode().splitlines()
        old = []
        for line in lines:
            record = json.loads(line)
            if record.get("table") == "track_job":
                del record["row"]["attempts"]
            old.append(json.dumps(record))
        response = self.client.post("/api/system/backup/preview", content_type="multipart/form-data",
                                    data={"backup": (io.BytesIO(("\n".join(old) + "\n").encode()), "old.jsonl")})
        self.assertEqual(response.status_code, 200, response.json)


if __name__ == "__main__":
    unittest.main()
