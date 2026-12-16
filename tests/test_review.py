import base64
import json
import os
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from app import create_app
import dependencies


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.app = create_app(root / "data", root / "archive", workers=False)
        self.archive = self.app.extensions["archive"]
        self.client = self.app.test_client()

    def ready_video(self, video_id):
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
        folder = self.archive.library / "Avulsos" / f"Fixture [{video_id}]"
        folder.mkdir(parents=True)
        (folder / "main.mp4").write_bytes(b"main media")
        (folder / "main.en.m4a").write_bytes(b"extra audio")
        metadata = {"title": "Fixture", "filename": "main.mp4", "audio_tracks": {"en": "main.en.m4a"}}
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready',folder=?,metadata=? WHERE id=?",
                       (str(folder.relative_to(self.archive.library)), json.dumps(metadata), video_id))
        return folder

    def test_invalid_api_input_returns_validation_errors(self):
        for channel in (["invalid"], [], {}, False, 0):
            response = self.client.post("/api/downloads",
                                        json={"url": "https://youtu.be/fixture0001", "channel": channel})
            self.assertEqual(response.status_code, 400)
            self.assertEqual(response.json["error"], "invalid_channel")
        response = self.client.post("/api/playlists", json={"name": "Fixture", "video": ["invalid"]})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get("/api/videos?page=" + "9" * 40).status_code, 200)

    def test_all_state_changing_routes_reject_cross_origin_requests(self):
        before = self.client.get("/api/state").json
        response = self.client.post("/api/playlists", json={"name": "Cross-site"},
                                    headers={"Origin": "https://other.example"})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(self.client.get("/api/state").json["playlists"], before["playlists"])
        self.assertEqual(self.client.post("/api/playlists", json={"name": "Same-site"},
                                          headers={"Origin": "http://localhost"}).status_code, 201)
        self.assertEqual(self.client.post("/api/playlists", json={"name": "Proxied"}, headers={
            "Origin": "https://gridtube.example", "X-Forwarded-Proto": "https", "X-Forwarded-Host": "gridtube.example"
        }).status_code, 201)

    def test_optional_basic_auth_checks_username_password_and_keeps_health_open(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        with patch.dict(os.environ, {"GRIDTUBE_API_KEY": "long-test-key"}):
            client = create_app(root / "data", root / "archive", workers=False).test_client()
        self.assertEqual(client.get("/api/state").status_code, 401)
        self.assertEqual(client.get("/healthz").status_code, 204)
        wrong_user = base64.b64encode(b"someone:long-test-key").decode()
        self.assertEqual(client.get("/", headers={"Authorization": f"Basic {wrong_user}"}).status_code, 401)
        valid = base64.b64encode(b"gridtube:long-test-key").decode()
        response = client.get("/api/state", headers={"Authorization": f"Basic {valid}"})
        self.assertEqual(response.status_code, 200)

    def test_preparing_audio_keeps_other_media_and_cached_audio_available(self):
        first, second = "fixture0001", "fixture0002"
        self.ready_video(first)
        self.ready_video(second)
        with patch("collector.mux_video", side_effect=lambda source, target, *args, **kwargs: target.write_bytes(b"cached")):
            with self.client.get(f"/playback/{second}/en") as response:
                self.assertEqual(response.data, b"cached")

        started, release, base_ready, cached_ready = (threading.Event() for _ in range(4))
        failures = []

        def mux(source, target, *args, **kwargs):
            started.set()
            if not release.wait(8):
                raise TimeoutError("Test did not release audio preparation")
            target.write_bytes(b"prepared")

        def request(path, expected, finished=None):
            try:
                with self.app.test_client().get(path) as response:
                    if response.data != expected:
                        failures.append((path, response.status_code))
            except Exception as exc:
                failures.append(exc)
            finally:
                if finished:
                    finished.set()

        workers = []
        with patch("collector.mux_video", side_effect=mux):
            active = threading.Thread(target=request, args=(f"/playback/{first}/en", b"prepared"), daemon=True)
            active.start()
            workers.append(active)
            try:
                self.assertTrue(started.wait(5))
                for path, payload, finished in (
                    (f"/media/{first}/main.mp4", b"main media", base_ready),
                    (f"/playback/{second}/en", b"cached", cached_ready),
                ):
                    reader = threading.Thread(target=request, args=(path, payload, finished), daemon=True)
                    reader.start()
                    workers.append(reader)
                self.assertTrue(base_ready.wait(3), "Main media was blocked by audio preparation")
                self.assertTrue(cached_ready.wait(3), "Cached audio was blocked by another preparation")
                blocked = self.client.delete(f"/api/videos/{first}", json={"disk": True})
                self.assertEqual(blocked.json["error"], "playback_busy")
            finally:
                release.set()
                for worker in workers:
                    worker.join(timeout=5)
        self.assertFalse(any(worker.is_alive() for worker in workers))
        self.assertEqual(failures, [])
        self.assertFalse(self.archive.preparing_playback)

    def test_missing_saved_audio_returns_not_found(self):
        folder = self.ready_video("fixture0001")
        (folder / "main.en.m4a").unlink()
        self.assertEqual(self.client.get("/playback/fixture0001/en").status_code, 404)

    def test_dependency_probe_accepts_equivalent_date_versions(self):
        package = self.archive.work / "probe" / "yt_dlp"
        networking = package / "networking"
        networking.mkdir(parents=True)
        (package / "__init__.py").write_text(
            "class YoutubeDL:\n"
            "    def __init__(self, options): pass\n"
            "    def __enter__(self): return self\n"
            "    def __exit__(self, *args): pass\n", encoding="utf-8")
        (package / "version.py").write_text("__version__ = '2026.01.02'\n", encoding="utf-8")
        (networking / "__init__.py").write_text("class Request: pass\n", encoding="utf-8")
        (networking / "exceptions.py").write_text("class HTTPError(Exception): pass\n", encoding="utf-8")
        dependencies.probe(package.parent, "2026.1.2")
        with self.assertRaises(subprocess.CalledProcessError):
            dependencies.probe(package.parent, "2026.1.3")

    def test_stale_yt_dlp_installs_are_pruned(self):
        root = self.archive.data / "dependencies" / "yt-dlp"
        for name in ("2025.1.1", "2099.1.1", "install-abc", "notes"):
            (root / name / "yt_dlp").mkdir(parents=True)
        (root / "installed").write_text("2099.1.1\n", encoding="ascii")
        dependencies.prune(self.archive.data, "2099.1.1")
        self.assertEqual(sorted(path.name for path in root.iterdir()), ["2099.1.1", "installed", "notes"])
        dependencies.prune(self.archive.data, None)
        self.assertEqual(sorted(path.name for path in root.iterdir()), ["notes"])


    def test_unknown_public_host_is_rejected_without_credentials(self):
        self.assertEqual(self.client.get("/api/state", headers={"Host": "rebind.example:3987"}).status_code, 400)
        self.assertEqual(self.client.get("/healthz", headers={"Host": "rebind.example"}).status_code, 204)
        for host in ("localhost:3987", "127.0.0.1:3987", "192.168.0.10", "[::1]:3987", "orangepi",
                     "gridtube.local", "gridtube.home.arpa"):
            with self.subTest(host=host):
                self.assertEqual(self.client.get("/api/state", headers={"Host": host}).status_code, 200)
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        with patch.dict(os.environ, {"GRIDTUBE_ALLOWED_HOSTS": "videos.example, .tail.example"}):
            client = create_app(root / "data", root / "archive", workers=False).test_client()
        for host, expected in (("videos.example", 200), ("box.tail.example", 200), ("other.example", 400)):
            with self.subTest(host=host):
                self.assertEqual(client.get("/api/state", headers={"Host": host}).status_code, expected)
        with patch.dict(os.environ, {"GRIDTUBE_API_KEY": "long-test-key"}):
            client = create_app(root / "data", root / "archive", workers=False).test_client()
        valid = base64.b64encode(b"gridtube:long-test-key").decode()
        self.assertEqual(client.get("/api/state", headers={"Host": "public.example",
                                                           "Authorization": f"Basic {valid}"}).status_code, 200)

    def test_responses_carry_browser_security_headers(self):
        for path in ("/", "/api/state", "/static/app.js"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
                self.assertEqual(response.headers["X-Frame-Options"], "DENY")
                policy = response.headers["Content-Security-Policy"]
                self.assertIn("frame-ancestors 'none'", policy)
                self.assertIn("script-src 'self';", policy)
                self.assertNotIn("unsafe-eval", policy)
                response.close()
        folder = self.ready_video("fixture0001")
        (folder / "main.en.vtt").write_text("WEBVTT" + chr(10), encoding="utf-8")
        with self.archive.db() as db:
            metadata = json.loads(db.execute("SELECT metadata FROM video WHERE id='fixture0001'").fetchone()[0])
            metadata["subtitles"] = {"en": "main.en.vtt"}
            db.execute("UPDATE video SET metadata=? WHERE id='fixture0001'", (json.dumps(metadata),))
        with self.client.get("/media/fixture0001/main.en.vtt") as response:
            self.assertEqual(response.mimetype, "text/vtt")

    def test_adding_to_missing_playlist_or_video_is_not_found(self):
        self.ready_video("fixture0001")
        playlist = self.client.post("/api/playlists", json={"name": "Fixture"}).json["id"]
        self.assertEqual(self.client.put("/api/playlists/0123456789/videos/fixture0001").status_code, 404)
        self.assertEqual(self.client.put(f"/api/playlists/{playlist}/videos/fixture0009").status_code, 404)
        self.assertEqual(self.client.put(f"/api/playlists/{playlist}/videos/fixture0001").status_code, 200)

    def test_retention_skips_videos_removed_during_the_batch(self):
        for video_id in ("fixture0001", "fixture0002"):
            self.ready_video(video_id)
        with self.archive.db() as db:
            prefs = json.loads(db.execute("SELECT prefs FROM settings").fetchone()[0])
            db.execute("UPDATE settings SET prefs=?", (json.dumps({**prefs, "auto_delete_days": 1}),))
            db.execute("UPDATE video SET created=1")
        original = self.archive.remove_video

        def remove(video_id, disk):
            if video_id == "fixture0001":
                self.archive.remove_video_locked(video_id, False)
                with self.archive.db() as db:
                    db.execute("DELETE FROM video WHERE id=?", (video_id,))
            return original(video_id, disk)

        with patch.object(self.archive, "remove_video", side_effect=remove):
            self.assertEqual(self.archive.expire_videos(), 1)
        with self.archive.db() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM video WHERE id='fixture0002'").fetchone())


if __name__ == "__main__":
    unittest.main()
