import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collector
from app import create_app
from test_library_check import wait_for_check


def encode_media(path, video_seconds, audio_seconds):
    """A tiny real file whose audio may end before its picture, like a capture cut short by the network."""
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s=64x36:r=5:d={video_seconds}",
                    "-f", "lavfi", "-i", f"anullsrc=r=8000:cl=mono:d={audio_seconds}", "-t", str(video_seconds),
                    "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", "-b:a", "16k", str(path)],
                   check=True, timeout=60)


class StreamLengthTests(unittest.TestCase):
    def test_short_audio_is_measured_from_the_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cut.mp4"
            encode_media(path, 30, 8)
            lengths = collector.stream_durations(path)
        self.assertAlmostEqual(lengths["video"], 30, delta=0.5)
        self.assertAlmostEqual(lengths["audio"], 8, delta=0.5)
        self.assertEqual(set(collector.short_streams(lengths, 30)), {"audio"})
        self.assertEqual(collector.short_streams({"audio": 29.2, "video": 30}, 30), {})
        self.assertEqual(collector.stream_durations(Path(folder) / "missing.mp4"), {})

    def test_matroska_duration_tags_are_read(self):
        self.assertEqual(collector.parse_clock("05:37:01.678000000"), 5 * 3600 + 37 * 60 + 1.678)
        self.assertIsNone(collector.parse_clock("soon"))


class DownloadVerificationTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.work = Path(folder.name) / "work"
        self.bundle = Path(folder.name) / "bundle"
        self.work.mkdir()
        self.bundle.mkdir()
        self.calls = []

    def run_download(self, sound_lengths, final=None):
        """Download with a separate audio stream whose successive attempts end at the given lengths."""
        lengths = iter(sound_lengths)
        recorded = {}
        info = {"id": "abcdefghijk", "title": "Long", "duration": 36133, "formats": []}
        picture = {"format_id": "136", "vcodec": "avc1", "height": 720}
        sound = {"format_id": "140", "acodec": "mp4a", "language": None}

        def download_input(info, format_id, work, kind, update=None):
            self.calls.append(kind)
            path = work / f"{kind}-{len(self.calls)}.mp4"
            path.write_bytes(b"x")
            recorded[path.name] = {"video": 36133.0} if kind == "picture" else {"audio": next(lengths)}
            return path

        def mux(source, target, language, audio_source=None, **options):
            target.write_bytes(b"x")
            recorded[target.name] = final or {**recorded[source.name], **recorded[audio_source.name]}

        with patch.object(collector, "read_video", return_value=info), \
             patch.object(collector, "format_choice", return_value=(picture, sound)), \
             patch.object(collector, "download_input", side_effect=download_input), \
             patch.object(collector, "stream_durations", side_effect=lambda path: recorded.get(Path(path).name, {})), \
             patch.object(collector, "media_duration", return_value=36133.0), \
             patch.object(collector, "audio_label", return_value={"audio": None}), \
             patch.object(collector, "mux_video", side_effect=mux), \
             patch.object(collector, "save_video_thumbnail", return_value="thumb.jpg"), \
             self.assertLogs(level="WARNING") if sound_lengths[0] < 36000 else patch.object(collector, "logging"):
            return collector.download("https://www.youtube.com/watch?v=abcdefghijk",
                                      {"quality": "720", "audio": "original"}, self.work, self.bundle,
                                      lambda *args: None, on_title=lambda title: None)

    def test_a_stream_cut_short_is_downloaded_again(self):
        meta = self.run_download([20221.7, 36133.0])
        self.assertEqual(self.calls, ["picture", "sound", "sound"])
        self.assertNotIn("media_incomplete", meta)

    def test_a_source_that_is_always_short_is_kept_and_marked(self):
        meta = self.run_download([20221.7, 20221.9])
        self.assertEqual(meta["media_incomplete"], "source")

    def test_a_stream_that_keeps_breaking_fails_the_capture(self):
        with self.assertRaisesRegex(RuntimeError, "media_incomplete"):
            self.run_download([20221.7, 12000.0, 30000.0])
        self.assertEqual(self.calls, ["picture", "sound", "sound", "sound"])

    def test_a_mux_that_drops_audio_fails_the_capture(self):
        with self.assertRaisesRegex(RuntimeError, "media_incomplete"):
            self.run_download([36133.0], final={"video": 36133.0, "audio": 900.0})


class LibraryRepairTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        app = create_app(Path(folder.name) / "data", Path(folder.name) / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]
        self.video_id = "abcdefghijk"
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{self.video_id}", "overrides": {"subtitles": "none"}})
        self.folder = f"Avulsos/Zelda [{self.video_id}]"
        bundle = self.archive.library / self.folder
        bundle.mkdir(parents=True)
        encode_media(bundle / "Zelda.mp4", 30, 8)
        meta = {"title": "Zelda", "filename": "Zelda.mp4", "duration": 30}
        collector.write_manifest(bundle, meta)
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready',folder=?,title='Zelda',metadata=? WHERE id=?",
                       (self.folder, json.dumps(meta), self.video_id))

    def video(self):
        with self.archive.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=?", (self.video_id,)).fetchone()
        return row, json.loads(row["metadata"])

    def capture(self, download):
        row, _ = self.video()
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='running' WHERE id=?", (self.video_id,))
        with patch.object(collector, "download", side_effect=download), patch.object(self.archive, "schedule_video_origin"):
            self.archive.capture(dict(self.video()[0]))

    def check(self):
        self.assertEqual(self.client.post("/api/system/library/check", json={}).status_code, 202)
        status = wait_for_check(self)
        self.assertEqual(status["state"], "done", status)
        return status["counts"]

    def test_library_check_flags_a_cut_file_and_a_new_copy_replaces_it(self):
        self.assertEqual(self.check()["incomplete"], 1)
        self.assertEqual(self.video()[1]["media_incomplete"], "download")
        self.assertEqual(self.client.post(f"/api/videos/{self.video_id}/redownload", json={}).status_code, 200)
        self.assertEqual(self.video()[0]["state"], "queued")
        self.assertTrue((self.archive.library / self.folder / "Zelda.mp4").is_file())

        def download(url, prefs, work, bundle, progress, *, on_title, cancel=None, kind=None, check_policy=None):
            encode_media(bundle / "Zelda.mp4", 30, 30)
            return {"title": "Zelda", "filename": "Zelda.mp4", "duration": 30}

        self.capture(download)
        row, meta = self.video()
        self.assertEqual((row["state"], row["folder"]), ("ready", self.folder))
        self.assertNotIn("media_incomplete", meta)
        lengths = collector.stream_durations(self.archive.library / self.folder / "Zelda.mp4")
        self.assertAlmostEqual(lengths["audio"], 30, delta=0.5)
        self.assertEqual([path.name for path in (self.archive.library / "Avulsos").iterdir()], [f"Zelda [{self.video_id}]"])
        self.assertEqual(self.check()["incomplete"], 0)

    def test_a_failed_new_copy_keeps_the_current_one(self):
        self.check()
        self.client.post(f"/api/videos/{self.video_id}/redownload", json={})
        with self.archive.db() as db:
            item = db.execute("UPDATE video SET state='running' WHERE id=? RETURNING *", (self.video_id,)).fetchone()
        with self.assertLogs(level="WARNING"):
            self.archive.capture_failed(item, RuntimeError("media_incomplete"))
        row, meta = self.video()
        self.assertEqual((row["state"], row["folder"], meta["media_incomplete"]), ("ready", self.folder, "download"))
        self.assertNotIn("redownloading", meta)

    def test_a_new_copy_that_fails_after_reading_youtube_keeps_the_current_one(self):
        self.check()
        self.client.post(f"/api/videos/{self.video_id}/redownload", json={})
        with self.archive.db() as db:
            item = db.execute("UPDATE video SET state='running' WHERE id=? RETURNING *", (self.video_id,)).fetchone()

        def download(url, prefs, work, bundle, progress, *, on_title, cancel=None, kind="videos", check_policy=None):
            check_policy("videos", {"id": self.video_id, "title": "New title", "duration": 60})
            raise RuntimeError("network")
        with patch.object(collector, "download", side_effect=download), self.assertRaises(RuntimeError) as caught:
            self.archive.capture(dict(item))
        with self.assertLogs(level="WARNING"):
            self.archive.capture_failed(dict(item), caught.exception)
        row, meta = self.video()
        self.assertEqual((row["state"], row["folder"]), ("ready", self.folder))
        self.assertNotIn("redownloading", meta)

    def test_only_ready_videos_can_be_downloaded_again(self):
        self.assertEqual(self.client.post("/api/videos/zzzzzzzzzzz/redownload", json={}).status_code, 404)


class LoosePlaylistTests(unittest.TestCase):
    LIST = "PLabcdefghij0123456789"

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        app = create_app(Path(folder.name) / "data", Path(folder.name) / "archive", workers=False)
        self.client = app.test_client()
        self.archive = app.extensions["archive"]
        self.client.post("/api/downloads", json={"url": "https://youtu.be/aaaaaaaaaaa"})
        bundle = self.archive.library / "Avulsos" / "Part 1 [aaaaaaaaaaa]"
        bundle.mkdir(parents=True)
        (bundle / "Part 1.mp4").write_bytes(b"x")
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready',folder=?,metadata=? WHERE id='aaaaaaaaaaa'",
                       ("Avulsos/Part 1 [aaaaaaaaaaa]", json.dumps({"title": "Part 1", "filename": "Part 1.mp4"})))
        videos = [collector.catalog_video({"id": video_id, "title": f"Part {index}", "duration": 60})
                  for index, video_id in enumerate(["aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc"], 1)]
        reader = patch.object(collector, "read_playlist", return_value={"id": self.LIST, "title": "Zelda", "videos": videos})
        self.reader = reader.start()
        self.addCleanup(reader.stop)
        self.url = f"https://www.youtube.com/watch?v=bbbbbbbbbbb&list={self.LIST}"

    def test_links_are_parsed_and_mixes_refused(self):
        self.assertEqual(collector.playlist_link(f"https://youtube.com/playlist?list={self.LIST}"), self.LIST)
        for value, error in (("https://youtu.be/aaaaaaaaaaa", "invalid_playlist"), ("https://example.com/playlist?list=" + self.LIST, "invalid_playlist"),
                             ("https://www.youtube.com/watch?v=aaaaaaaaaaa&list=RDaaaaaaaaaaa", "playlist_mix")):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, error):
                collector.playlist_link(value)
        self.assertEqual(self.client.post("/api/playlist-downloads/preview", json={"url": "https://youtu.be/x"}).json["error"],
                         "invalid_playlist")

    def test_preview_marks_what_is_already_in_the_library(self):
        preview = self.client.post("/api/playlist-downloads/preview", json={"url": self.url}).json
        self.assertEqual([entry["state"] for entry in preview["entries"]], ["ready", "missing", "missing"])
        self.assertEqual((preview["total"], preview["ready"], preview["missing"], preview["playlist"]), (3, 1, 2, None))

    def test_only_missing_videos_are_queued_and_the_playlist_holds_all(self):
        first = self.client.post("/api/playlist-downloads", json={"url": self.url}).json
        self.assertEqual((first["created"], first["queued"], first["present"], first["playlist"]["name"]), (True, 2, 1, "Zelda"))
        with self.archive.db() as db:
            items = {row[0] for row in db.execute("SELECT video_id FROM playlist_item WHERE playlist_id=?",
                                                  (first["playlist"]["id"],))}
            loose = db.execute("SELECT count(*) FROM video WHERE channel_id IS NULL").fetchone()[0]
        self.assertEqual(items, {"aaaaaaaaaaa", "bbbbbbbbbbb", "ccccccccccc"})
        self.assertEqual(loose, 3)
        again = self.client.post("/api/playlist-downloads", json={"url": self.url}).json
        self.assertEqual((again["created"], again["queued"], again["present"], again["playlist"]["id"]),
                         (False, 0, 3, first["playlist"]["id"]))
        state = self.client.get("/api/state").json
        playlist = next(item for item in state["playlists"] if item["id"] == first["playlist"]["id"])
        self.assertEqual(playlist["youtube"], {"channel": None, "id": self.LIST})
        preview = self.client.post("/api/playlist-downloads/preview", json={"url": self.url}).json
        self.assertEqual(preview["playlist"]["id"], first["playlist"]["id"])


if __name__ == "__main__":
    unittest.main()
