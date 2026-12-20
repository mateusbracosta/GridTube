import json
import unittest

from test_full_backup_takeout import VIDEO, Library

OTHERS = {"bbbbbbbbbbb": "20240301", "ccccccccccc": "20240201", "ddddddddddd": "20240101"}


class ManualOrderTests(Library):
    def setUp(self):
        super().setUp()
        for video_id in OTHERS:
            self.client.post("/api/downloads", json={"url": f"https://youtu.be/{video_id}"})
        with self.archive.db() as db:
            db.execute("UPDATE video SET metadata=? WHERE id=?",
                       (json.dumps({"title": "Part 1", "filename": "Part 1.mp4", "upload_date": "20240401"}), VIDEO))
            for video_id, day in OTHERS.items():
                folder = f"Avulsos/{video_id} [{video_id}]"
                (self.archive.library / folder).mkdir(parents=True)
                (self.archive.library / folder / "video.mp4").write_bytes(b"video")
                db.execute("UPDATE video SET state='ready',title=?,folder=?,metadata=? WHERE id=?",
                           (video_id, folder, json.dumps({"title": video_id, "filename": "video.mp4", "upload_date": day}), video_id))
            db.execute("INSERT INTO playlist(id,name) VALUES ('mix','Mix')")
            db.executemany("INSERT INTO playlist_item(playlist_id,video_id) VALUES ('mix',?)",
                           [(VIDEO,), *[(video_id,) for video_id in OTHERS]])
        self.ids = [VIDEO, *OTHERS]

    def listed(self, sort="manual", scope="playlist:mix"):
        response = self.client.get(f"/api/videos?scope={scope}&sort={sort}&summary=1")
        self.assertEqual(response.status_code, 200, response.json)
        return [video["id"] for video in response.json["videos"]]

    def move(self, **body):
        return self.client.post("/api/order", json={"scope": "playlist:mix", **body})

    def test_manual_order_starts_from_newest_and_follows_each_move(self):
        a, b, c, d = self.ids
        self.assertEqual(self.listed(), [a, b, c, d])
        self.assertEqual(self.move(video_id=d, before=b).json["position"], 2)
        self.assertEqual(self.listed(), [a, d, b, c])
        self.move(video_id=a, after=c)
        self.assertEqual(self.listed(), [d, b, c, a])
        self.move(video_id=c, to="up")
        self.assertEqual(self.listed(), [d, c, b, a])
        self.move(video_id=d, to="down")
        self.assertEqual(self.listed(), [c, d, b, a])
        self.move(video_id=a, to="start")
        self.move(video_id=c, to="end")
        self.assertEqual(self.listed(), [a, d, b, c])
        self.move(video_id=a, to="up")
        self.assertEqual(self.listed(), [a, d, b, c])
        # The other orders and other pages are unaffected; the arrangement is shared with every device.
        self.assertEqual(self.listed("newest"), [a, b, c, d])
        self.assertEqual(self.listed("oldest"), [d, c, b, a])
        self.assertEqual(self.client.get("/api/state").json["manual_order"], ["playlist:mix"])
        self.assertEqual(self.listed("manual", ""), self.listed("newest", ""))
        # The playlist file read by other players follows the arranged order.
        m3u = next(self.archive.playlist_directory.glob("Mix */playlist.m3u8")).read_text(encoding="utf-8")
        entries = [line for line in m3u.splitlines() if line.endswith(".mp4")]
        self.assertEqual([a if line.endswith("Part 1.mp4") else line.split("/")[-2].split(" ")[0] for line in entries], [a, d, b, c])

    def test_arranging_can_start_from_the_oldest_or_newest_order(self):
        a, b, c, d = self.ids
        self.move(video_id=b, to="start", base="oldest")
        self.assertEqual(self.listed(), [b, d, c, a])
        self.assertEqual(self.listed("newest"), [a, b, c, d])
        # Moving again from the newest order starts over from it.
        self.move(video_id=d, after=a, base="newest")
        self.assertEqual(self.listed(), [a, d, b, c])
        self.assertEqual(self.move(video_id=a, to="end", base="random").status_code, 400)

    def test_new_videos_go_after_the_arranged_ones(self):
        a, b, c, d = self.ids
        with self.archive.db() as db:
            db.execute("DELETE FROM playlist_item WHERE video_id=?", (a,))
        self.move(video_id=d, to="start")
        with self.archive.db() as db:
            db.execute("INSERT INTO playlist_item(playlist_id,video_id) VALUES ('mix',?)", (a,))
        self.assertEqual(self.listed(), [d, b, c, a])

    def test_removing_a_video_or_the_playlist_forgets_its_place(self):
        a, b, c, d = self.ids
        self.move(video_id=d, to="start")
        self.assertEqual(self.client.delete(f"/api/playlists/mix/videos/{d}").status_code, 200)
        with self.archive.db() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM video_order WHERE video_id=?", (d,)).fetchone()[0], 0)
            db.execute("DELETE FROM playlist WHERE id='mix'")
            self.assertEqual(db.execute("SELECT count(*) FROM video_order").fetchone()[0], 0)

    def test_invalid_moves_change_nothing(self):
        a, b, c, d = self.ids
        self.move(video_id=b, to="end")
        before = self.listed()
        for body in ({"video_id": a, "before": a}, {"video_id": a}, {"video_id": a, "before": b, "to": "end"},
                     {"video_id": a, "to": "sideways"}, {"video_id": "zzzzzzzzzzz", "to": "end"},
                     {"video_id": a, "before": "zzzzzzzzzzz"}):
            self.assertEqual(self.move(**body).status_code, 400, body)
        self.assertEqual(self.client.post("/api/order", json={"scope": "inbox", "video_id": a, "to": "end"}).status_code, 400)
        self.assertEqual(self.client.post("/api/order", json={"scope": "playlist:none", "video_id": a, "to": "end"}).status_code, 404)
        self.assertEqual(self.listed(), before)

    def test_the_catalog_backup_keeps_the_order(self):
        self.move(video_id=self.ids[3], to="start")
        lines = self.client.get("/api/system/backup").get_data(as_text=True).splitlines()
        rows = [json.loads(line)["row"] for line in lines if '"table": "video_order"' in line]
        self.assertEqual([(row["video_id"], row["position"]) for row in rows][0], (self.ids[3], 1))


class LibrarySummaryTests(Library):
    def test_the_summary_counts_the_archive_and_its_space(self):
        summary = self.client.get("/api/statistics/library").json
        self.assertEqual((summary["videos"], summary["channels"], summary["playlists"]), (1, 0, 0))
        self.assertEqual((summary["bytes"], summary["files"]), (5007, 2))
        self.assertIsInstance(summary["free_bytes"], int)


if __name__ == "__main__":
    unittest.main()
