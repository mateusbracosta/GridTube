"""Read a Google Takeout export of YouTube: subscriptions, playlists and watch history."""
import csv
import hashlib
import io
import json
import re
import zipfile
import zlib
from pathlib import PurePosixPath
from urllib.parse import parse_qs, urlsplit


VIDEO_ID = re.compile(r"[A-Za-z0-9_-]{11}")
CHANNEL_ID = re.compile(r"UC[A-Za-z0-9_-]{22}")
PLAYLIST_ID = re.compile(r"[A-Za-z0-9_-]{2,64}")
FILE_LIMIT = 64 * 1024 ** 2
MEMBER_LIMIT = 4000
VIDEO_LIMIT = 20000
# Takeout names the per-playlist files "<title>-videos.csv" in the account's language.
VIDEOS_SUFFIX = re.compile(r"[\s_-]+(videos|vídeos|vidéos|video|vídeo)$", re.IGNORECASE)
HISTORY_NAME = re.compile(r"watch|visualiza|wiedergabe|visionn|visualizz|просмотр|視聴|시청|观看", re.IGNORECASE)
HISTORY_LINK = re.compile(r'href="(https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11})"')
YOUTUBE_HOSTS = {"www.youtube.com", "youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be"}


def video_id(url):
    try:
        parts = urlsplit(url)
    except (TypeError, ValueError):
        return None
    if parts.scheme not in {"http", "https"} or parts.hostname not in YOUTUBE_HOSTS:
        return None
    value = parts.path.strip("/") if parts.hostname == "youtu.be" else parse_qs(parts.query).get("v", [""])[0]
    return value if VIDEO_ID.fullmatch(value) else None


def read_rows(data):
    text = data.decode("utf-8-sig", errors="replace")
    return [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text)) if any(cell.strip() for cell in row)]


def title_column(header):
    for index, cell in enumerate(header):
        name = cell.casefold()
        if re.search(r"tit|tít|titel|titolo|назв|タイトル|제목|标题", name) and not re.search(r"lang|idioma|sprach|langue|lingua|язык|言語|언어|语言", name):
            return index
    return 3


class Export:
    def __init__(self):
        self.subscriptions = {}
        self.playlist_titles = {}
        self.playlist_files = []
        self.history = []

    def add(self, name, data):
        if len(data) > FILE_LIMIT:
            raise ValueError("takeout_file_too_large")
        path = PurePosixPath(name.replace("\\", "/"))
        suffix = path.suffix.casefold()
        if suffix == ".csv":
            self.add_csv(path, read_rows(data))
        elif suffix == ".json":
            self.add_json(data)
        elif suffix in {".html", ".htm"} and HISTORY_NAME.search(path.stem):
            text = data.decode("utf-8", errors="replace")
            self.history.extend(match.group(1)[-11:] for match in HISTORY_LINK.finditer(text))

    def add_csv(self, path, rows):
        if not rows:
            return
        if any(len(row) > 1 and CHANNEL_ID.fullmatch(row[0]) for row in rows):
            for row in rows:
                if CHANNEL_ID.fullmatch(row[0]):
                    self.subscriptions.setdefault(row[0], row[2] if len(row) > 2 and row[2] else row[0])
            return
        videos = [row[0] for row in rows[1:] if VIDEO_ID.fullmatch(row[0])]
        if videos:
            title = VIDEOS_SUFFIX.sub("", path.stem).strip() or path.stem
            self.playlist_files.append((title, list(dict.fromkeys(videos))))
            return
        # The playlist index: one row per playlist with its id and title.
        column = title_column(rows[0])
        for row in rows[1:]:
            if row and PLAYLIST_ID.fullmatch(row[0]) and len(row) > column and row[column]:
                self.playlist_titles[row[column]] = row[0]

    def add_json(self, data):
        try:
            entries = json.loads(data.decode("utf-8-sig"))
        except ValueError:
            return
        if not isinstance(entries, list):
            return
        for entry in entries:
            # Ads shown on YouTube are listed with "details"; they were not chosen by the viewer.
            if isinstance(entry, dict) and not entry.get("details") and (found := video_id(entry.get("titleUrl"))):
                self.history.append(found)

    def result(self):
        playlists = []
        for title, videos in self.playlist_files:
            key = self.playlist_titles.get(title)
            if not key or not PLAYLIST_ID.fullmatch(key):
                key = "takeout-" + hashlib.sha1(title.encode("utf-8"), usedforsecurity=False).hexdigest()[:16]
            playlists.append({"key": key, "title": title[:100], "videos": videos[:VIDEO_LIMIT]})
        return {"subscriptions": [{"id": key, "title": title[:100]} for key, title in self.subscriptions.items()],
                "playlists": playlists, "history": list(dict.fromkeys(self.history))[:VIDEO_LIMIT]}


def read_export(files):
    """files: iterable of (name, binary stream). Zip archives are read member by member."""
    export = Export()
    for name, stream in files:
        if name.casefold().endswith(".zip"):
            try:
                with zipfile.ZipFile(stream) as archive:
                    members = [member for member in archive.infolist() if not member.is_dir()
                               and PurePosixPath(member.filename).suffix.casefold() in {".csv", ".json", ".html", ".htm"}]
                    if len(members) > MEMBER_LIMIT:
                        raise ValueError("takeout_invalid")
                    for member in members:
                        if member.file_size > FILE_LIMIT:
                            continue
                        with archive.open(member) as content:
                            export.add(member.filename, content.read(FILE_LIMIT + 1))
            except (zipfile.BadZipFile, zlib.error, EOFError, NotImplementedError, RuntimeError) as exc:
                raise ValueError("takeout_invalid") from exc
        else:
            export.add(name, stream.read(FILE_LIMIT + 1))
    result = export.result()
    if not (result["subscriptions"] or result["playlists"] or result["history"]):
        raise ValueError("takeout_empty")
    return result
