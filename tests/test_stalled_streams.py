import json
import socket
import tempfile
import threading
import time
import unittest
import urllib.request
from pathlib import Path

from waitress import create_server

import app as gridtube


MEDIA_SIZE = 24 * 1024 * 1024  # Larger than Waitress's 16 MiB output high watermark.


class StalledStreamTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.app = gridtube.create_app(root / "data", root / "archive", workers=False)
        archive = self.app.extensions["archive"]
        client = self.app.test_client()
        client.post("/api/downloads", json={"url": "https://youtu.be/stall000001"})
        folder = archive.library / "Avulsos" / "Fixture [stall000001]"
        folder.mkdir(parents=True)
        pattern = bytes(range(256)) * 4096
        with (folder / "main.webm").open("wb") as media:
            for _ in range(MEDIA_SIZE // len(pattern)):
                media.write(pattern)
        metadata = {"title": "Fixture", "filename": "main.webm"}
        with archive.db() as db:
            db.execute("UPDATE video SET state='ready',folder=?,metadata=? WHERE id=?",
                       (str(folder.relative_to(archive.library)), json.dumps(metadata), "stall000001"))
        self.server = create_server(self.app, host="127.0.0.1", port=0, **gridtube.SERVER_OPTIONS)
        thread = threading.Thread(target=self.server.run, daemon=True)
        thread.start()
        self.port = int(self.server.effective_port)
        self.addCleanup(self.server.close)
        self.sockets = []
        self.addCleanup(lambda: [connection.close() for connection in self.sockets])

    def request(self, path, headers=None, timeout=5):
        request = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}", headers=headers or {})
        return urllib.request.urlopen(request, timeout=timeout)

    def stall(self, path, range_header):
        connection = socket.socket()
        connection.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
        connection.connect(("127.0.0.1", self.port))
        connection.sendall(f"GET {path} HTTP/1.1\r\nHost: localhost\r\nRange: {range_header}\r\n\r\n".encode())
        self.sockets.append(connection)

    def test_range_requests_from_stalled_clients_do_not_exhaust_worker_threads(self):
        for _ in range(gridtube.SERVER_OPTIONS["threads"] + 4):
            self.stall("/media/stall000001/main.webm", "bytes=0-")
        time.sleep(1.5)
        started = time.monotonic()
        with self.request("/healthz", timeout=5) as response:
            self.assertEqual(response.status, 204)
        self.assertLess(time.monotonic() - started, 2)

    def test_byte_ranges_still_return_the_requested_slice(self):
        pattern = bytes(range(256))
        with self.request("/media/stall000001/main.webm", {"Range": "bytes=1000-1099"}) as response:
            self.assertEqual(response.status, 206)
            self.assertEqual(response.headers["Content-Range"], f"bytes 1000-1099/{MEDIA_SIZE}")
            self.assertEqual(response.read(), (pattern * 5)[1000 % 256:1000 % 256 + 100])
        start = MEDIA_SIZE - 300
        with self.request("/media/stall000001/main.webm", {"Range": f"bytes={start}-"}) as response:
            self.assertEqual(response.status, 206)
            self.assertEqual(int(response.headers["Content-Length"]), 300)
            self.assertEqual(response.read(), (pattern * 3)[start % 256:start % 256 + 300])
        with self.request("/media/stall000001/main.webm") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(len(response.read()), MEDIA_SIZE)


if __name__ == "__main__":
    unittest.main()
