import io
import json
import shutil
import tempfile
import unittest
import zipfile
from collections import namedtuple
from pathlib import Path
from unittest.mock import patch

import full_backup
import youtube_takeout
from app import create_app


VIDEO = "aaaaaaaaaaa"
FOLDER = f"Avulsos/Part 1 [{VIDEO}]"


class Library(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.open()
        self.client.post("/api/downloads", json={"url": f"https://youtu.be/{VIDEO}"})
        bundle = self.archive.library / FOLDER
        bundle.mkdir(parents=True)
        (bundle / "Part 1.mp4").write_bytes(b"video" * 1000)
        (bundle / "Part 1.jpg").write_bytes(b"picture")
        with self.archive.db() as db:
            db.execute("UPDATE video SET state='ready',title='Part 1',folder=?,metadata=? WHERE id=?",
                       (FOLDER, json.dumps({"title": "Part 1", "filename": "Part 1.mp4"}), VIDEO))

    def open(self):
        self.app = create_app(self.root / "data", self.root / "archive", workers=False)
        self.client = self.app.test_client()
        self.archive = self.app.extensions["archive"]

    def state(self, video_id=VIDEO):
        with self.archive.db() as db:
            row = db.execute("SELECT state,error,watched FROM video WHERE id=?", (video_id,)).fetchone()
        return tuple(row) if row else None


class FullBackupTests(Library):
    def backup(self):
        self.archive.begin_full_job("backup")
        self.archive.run_full_job(self.archive.create_full_backup)
        self.assertEqual(self.archive.full_job["state"], "done", self.archive.full_job)
        return self.client.get("/api/system/full-backups").json["backups"][0]

    def test_backup_copies_catalog_and_videos(self):
        item = self.backup()
        folder = self.archive.backups / item["name"]
        self.assertEqual((item["videos"], item["files"], item["bytes"]), (1, 2, 5007))
        self.assertEqual((folder / "library" / FOLDER / "Part 1.mp4").read_bytes(), b"video" * 1000)
        self.assertIn(f'"id": "{VIDEO}"', (folder / "catalog.jsonl").read_text(encoding="utf-8"))
        self.assertFalse(list(self.archive.backups.glob("*.partial")))

    def test_restore_brings_back_videos_and_catalog(self):
        item = self.backup()
        shutil.rmtree(self.archive.library / "Avulsos")
        with self.archive.db() as db:
            db.execute("UPDATE video SET title='Changed' WHERE id=?", (VIDEO,))
        self.archive.begin_full_job("restore", name=item["name"])
        self.archive.run_full_job(lambda: self.archive.restore_full_backup(self.archive.backups / item["name"]))
        job = self.archive.full_job
        self.assertEqual((job["state"], job["preview"]["video"], job["preview"]["missing"]), ("done", 1, 0))
        self.assertTrue((self.archive.library / FOLDER / "Part 1.mp4").is_file())
        response = self.client.post("/api/system/backup/restore", json={"token": job["preview"]["token"]})
        self.assertEqual(response.status_code, 202, response.json)
        self.open()
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT title,state FROM video").fetchone()[:], ("Part 1", "ready"))

    def test_restore_can_queue_videos_without_files(self):
        backup = self.client.get("/api/system/backup").data
        shutil.rmtree(self.archive.library / "Avulsos")
        token = self.client.post("/api/system/backup/preview",
                                 data={"backup": (io.BytesIO(backup), "backup.jsonl")}).json["token"]
        self.client.post("/api/system/backup/restore", json={"token": token, "redownload_missing": True})
        self.open()
        self.assertEqual(self.state()[:2], ("queued", None))
        events = [event["code"] for event in self.client.get("/api/system").json["events"]]
        self.assertIn("backup_missing_queued", events)
        self.assertIn("backup_restored", events)

    def test_restore_without_the_option_keeps_missing_videos_removed(self):
        backup = self.client.get("/api/system/backup").data
        shutil.rmtree(self.archive.library / "Avulsos")
        token = self.client.post("/api/system/backup/preview",
                                 data={"backup": (io.BytesIO(backup), "backup.jsonl")}).json["token"]
        self.assertEqual(self.client.post("/api/system/backup/restore", json={"token": token, "redownload_missing": "yes"}).status_code, 400)
        self.client.post("/api/system/backup/restore", json={"token": token})
        self.open()
        self.assertEqual(self.state()[:2], ("removed", "external_media_missing"))

    def test_cancel_and_failures_leave_no_partial_folder(self):
        self.archive.begin_full_job("backup")
        self.archive.cancel_full_job()
        self.archive.run_full_job(self.archive.create_full_backup)
        self.assertEqual(self.archive.full_job["state"], "cancelled")
        usage = namedtuple("usage", "total used free")(10, 10, 0)
        with patch.object(full_backup.shutil, "disk_usage", return_value=usage), self.assertLogs(level="ERROR"):
            self.archive.begin_full_job("backup")
            self.archive.run_full_job(self.archive.create_full_backup)
        self.assertEqual((self.archive.full_job["state"], self.archive.full_job["error"]), ("failed", "full_backup_no_space"))
        self.assertEqual(list(self.archive.backups.iterdir()), [])

    def test_an_unexpected_error_still_ends_the_job(self):
        self.archive.begin_full_job("backup")
        self.archive.run_full_job(lambda: (_ for _ in ()).throw(RuntimeError("disk vanished")))
        self.assertEqual((self.archive.full_job["state"], self.archive.full_job["error"]), ("failed", "full_backup_failed"))
        self.archive.begin_full_job("backup")

    def test_a_video_deleted_while_downloading_is_ignored(self):
        self.archive.capture_failed({"id": "zzzzzzzzzzz"}, RuntimeError("gone"))

    def test_names_are_checked_and_backups_can_be_deleted(self):
        item = self.backup()
        for name in ("../data", "2026-01-01 00-00-00", "x"):
            self.assertIn(self.client.post(f"/api/system/full-backups/{name}/restore", json={}).status_code, {400, 404})
        self.assertEqual(self.client.delete(f"/api/system/full-backups/{item['name']}", json={}).status_code, 200)
        self.assertEqual(self.client.get("/api/system/full-backups").json["backups"], [])
        self.assertTrue((self.archive.library / FOLDER / "Part 1.mp4").is_file())

    def test_a_running_job_blocks_restore_and_reset(self):
        self.archive.begin_full_job("backup")
        self.addCleanup(self.archive.update_full_job, state="done")
        response = self.client.post("/api/system/reset", json={"disk": False, "confirmation": "RESET"})
        self.assertEqual(response.json["error"], "full_backup_busy")
        self.assertEqual(self.client.post("/api/system/full-backups", json={}).json["error"], "full_backup_busy")


class TakeoutTests(Library):
    def export(self):
        files = {
            "Takeout/YouTube e YouTube Music/inscrições/inscrições.csv":
                "ID do canal,URL do canal,Título do canal\nUCabcdefghijklmnopqrstuv,http://www.youtube.com/channel/UCabcdefghijklmnopqrstuv,Maluco Archive\n",
            "Takeout/YouTube e YouTube Music/playlists/playlists.csv":
                "ID da playlist,Adicionar novos vídeos ao início,Descrição da playlist (original),Título da playlist (original),Idioma do título da playlist (original)\n"
                "PLabcdefghij0123456789,False,,Zelda,pt\n",
            "Takeout/YouTube e YouTube Music/playlists/Zelda-vídeos.csv":
                f"ID do vídeo,Carimbo de data/hora de criação do vídeo da playlist\n{VIDEO},2026-01-01\nbbbbbbbbbbb,2026-01-02\n",
            "Takeout/YouTube e YouTube Music/playlists/Assistir mais tarde-vídeos.csv":
                "ID do vídeo,Carimbo\nccccccccccc,2026-01-03\n",
            "Takeout/YouTube e YouTube Music/histórico/histórico-de-visualização.json": json.dumps([
                {"title": "Assistiu a Part 1", "titleUrl": f"https://www.youtube.com/watch?v={VIDEO}"},
                {"title": "Assistiu a Other", "titleUrl": "https://www.youtube.com/watch?v=ddddddddddd"},
                {"title": "Ad", "titleUrl": "https://www.youtube.com/watch?v=eeeeeeeeeee", "details": [{"name": "From Google Ads"}]},
                {"title": "Pesquisou", "titleUrl": "https://www.youtube.com/results?search_query=zelda"}]),
            "Takeout/YouTube e YouTube Music/vídeos/meu vídeo.mp4": "not read",
        }
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w") as archive:
            for name, text in files.items():
                archive.writestr(name, text)
        return data.getvalue()

    def preview(self):
        response = self.client.post("/api/takeout/preview", data={"files": (io.BytesIO(self.export()), "takeout.zip")})
        self.assertEqual(response.status_code, 200, response.json)
        return response.json

    def test_preview_reads_subscriptions_playlists_and_history(self):
        preview = self.preview()
        self.assertEqual(preview["subscriptions"], {"total": 1, "new": 1})
        self.assertEqual([(item["key"], item["title"], item["total"], item["present"]) for item in preview["playlists"]],
                         [("PLabcdefghij0123456789", "Zelda", 2, 1), (preview["playlists"][1]["key"], "Assistir mais tarde", 1, 0)])
        self.assertTrue(preview["playlists"][1]["key"].startswith("takeout-"))
        self.assertEqual(preview["history"], {"total": 2, "present": 1})

    def test_import_adds_channels_playlists_and_queues_missing_videos(self):
        preview = self.preview()
        result = self.client.post("/api/takeout/import", json={
            "token": preview["token"], "channels": True, "auto": True, "playlists": [preview["playlists"][0]["key"]],
            "history_watched": True, "history_download": False}).json
        self.assertEqual({key: result[key] for key in ("channels", "playlists", "queued", "present", "watched")},
                         {"channels": 1, "playlists": 1, "queued": 1, "present": 1, "watched": 1})
        with self.archive.db() as db:
            channel = db.execute("SELECT name,source,auto FROM channel").fetchone()
            self.assertEqual(tuple(channel), ("Maluco Archive", "https://www.youtube.com/channel/UCabcdefghijklmnopqrstuv", 1))
            items = {row[0] for row in db.execute("SELECT video_id FROM playlist_item")}
            self.assertEqual(items, {VIDEO, "bbbbbbbbbbb"})
        self.assertEqual(self.state("bbbbbbbbbbb")[0], "queued")
        self.assertIsNone(self.state("ccccccccccc"))
        self.assertIsNone(self.state("ddddddddddd"))
        self.assertEqual(self.state()[2], 1)
        again = self.client.post("/api/takeout/import", json={"token": preview["token"], "channels": True})
        self.assertEqual(again.json["error"], "takeout_preview_missing")
        second = self.preview()
        self.assertEqual(second["subscriptions"]["new"], 0)
        result = self.client.post("/api/takeout/import", json={"token": second["token"], "channels": True,
                                                               "playlists": [second["playlists"][0]["key"]], "history_download": True}).json
        self.assertEqual((result["channels"], result["queued"]), (0, 1))
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM playlist").fetchone()[0], 1)
        self.assertEqual(self.state("ddddddddddd")[0], "queued")

    def test_loose_files_and_html_history_are_read(self):
        history = (f'<a href="https://www.youtube.com/watch?v={VIDEO}">Part 1</a>'
                   '<a href="https://www.youtube.com/channel/UCabcdefghijklmnopqrstuv">Channel</a>')
        export = youtube_takeout.read_export([("watch-history.html", io.BytesIO(history.encode())),
                                              ("search-history.html", io.BytesIO(b'href="https://www.youtube.com/watch?v=zzzzzzzzzzz"'))])
        self.assertEqual(export["history"], [VIDEO])

    def test_a_damaged_member_is_refused(self):
        data = io.BytesIO()
        with zipfile.ZipFile(data, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("subscriptions.csv", "".join(f"UC{index:022d},url,Channel {index * 7919}\n" for index in range(3000)))
        damaged = bytearray(data.getvalue())
        for index in range(60, len(damaged) // 2):
            damaged[index] ^= 0x5A
        response = self.client.post("/api/takeout/preview", data={"files": (io.BytesIO(bytes(damaged)), "takeout.zip")})
        self.assertEqual((response.status_code, response.json["error"]), (400, "takeout_invalid"))

    def test_a_failed_import_keeps_the_preview_and_a_finished_one_cannot_repeat(self):
        preview = self.preview()
        with patch.object(self.archive, "apply_takeout", side_effect=ValueError("takeout_invalid")):
            failed = self.client.post("/api/takeout/import", json={"token": preview["token"], "channels": True})
        self.assertEqual(failed.json["error"], "takeout_invalid")
        done = self.client.post("/api/takeout/import", json={"token": preview["token"], "channels": True})
        self.assertEqual(done.json["channels"], 1)
        repeated = self.client.post("/api/takeout/import", json={"token": preview["token"], "channels": True})
        self.assertEqual(repeated.json["error"], "takeout_preview_missing")

    def test_invalid_uploads_are_refused(self):
        for name, data, error in (("takeout.zip", b"not a zip", "takeout_invalid"),
                                  ("notes.csv", b"nothing,here\n", "takeout_empty")):
            response = self.client.post("/api/takeout/preview", data={"files": (io.BytesIO(data), name)})
            self.assertEqual(response.json["error"], error)
        preview = self.preview()
        response = self.client.post("/api/takeout/import", json={"token": preview["token"], "playlists": "all"})
        self.assertEqual(response.json["error"], "takeout_invalid")


if __name__ == "__main__":
    unittest.main()
