import hashlib
import base64
import hmac
import ipaddress
import json
import logging
import math
import mimetypes
import os
import re
import shutil
import signal
import sqlite3
import stat
import tempfile
import threading
import time
import uuid
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote

from flask import Flask, Response, abort, jsonify, request, send_from_directory
from werkzeug.exceptions import BadRequest, HTTPException
from werkzeug.wsgi import _RangeWrapper

import collector
import catalog_backup
import full_backup
import youtube_takeout
import dependencies
import playlist_files


# Register media types explicitly so subtitles and sidecars are never served as octet-stream.
for _type, _suffix in (("text/vtt", ".vtt"), ("audio/mp4", ".m4a"), ("video/webm", ".webm"),
                       ("video/mp4", ".mp4"), ("image/webp", ".webp"), ("image/avif", ".avif")):
    mimetypes.add_type(_type, _suffix)
LOCAL_HOST_SUFFIXES = (".localhost", ".local", ".lan", ".home.arpa", ".internal")


def configured_hosts(value):
    return {item.strip().lower().rstrip(".") for item in (value or "").split(",") if item.strip()}


def host_allowed(host, extra):
    """Accept addresses and local names; public names must be listed to block DNS rebinding."""
    if "*" in extra:
        return True
    name = (host or "").strip().lower()
    if name.startswith("["):
        name = name[1:name.find("]")] if "]" in name else name
    elif name.count(":") == 1:
        name = name.rsplit(":", 1)[0]
    name = name.rstrip(".")
    try:
        ipaddress.ip_address(name)
        return True
    except ValueError:
        pass
    if name == "localhost" or "." not in name or name.endswith(LOCAL_HOST_SUFFIXES):
        return True
    return name in extra or any(item.startswith(".") and name.endswith(item) for item in extra)


def requested_profile_locale():
    value = request.headers.get("X-GridTube-Locale") or request.accept_languages.best_match(
        ["pt-BR", "pt", "en-US", "en-GB", "en-IN", "en", *collector.PROFILE_LANGUAGES, "zh"])
    return collector.profile_locale(value)


def localized_profile(profile, locale):
    variants = profile.get("localizations", {})
    variant = variants.get(locale, {})
    return {**{key: value for key, value in profile.items() if key != "localizations"},
            **{key: value for key, value in variant.items() if value is not None and value != ""},
            "requested_locale": locale, "locale_available": bool(variant)}


DEFAULTS = {"download_mode": "compact", "quality": "720", "shorts": "include", "audio": "original",
            "subtitles": "both", "auto_subtitles": True, "lives": "include",
            "max_duration": 0, "auto_delete_days": 0, "new_badge_days": 0, "quality_fallback": "ask"}
NUMERIC_PREFS = {"max_duration", "auto_delete_days", "new_badge_days"}
CHOICES = {"download_mode": {"compact", "original"},
           "quality": {"144", "240", "360", "480", "720", "1080", "1440", "2160", "4320", "best"},
           "lives": {"include", "exclude", "only"},
           "shorts": {"include", "exclude", "only"},
           # What a download does when the video lacks the chosen resolution.
           "quality_fallback": {"ask", "below", "above"}}
# Audio and subtitle preferences take any language tag the source can offer, plus these special values.
LANGUAGE_PREFS = {"audio": {"original"}, "subtitles": {"none", "both"}}
COLLECTION_ICONS = {"folder", "list", "book", "film", "music", "gamepad", "star", "compass", "tools"}
# Use the publication day, falling back to the capture day for older/missing metadata.
PUBLICATION_DATE = """COALESCE(CASE WHEN typeof(json_extract(metadata,'$.upload_date'))='text'
    AND length(json_extract(metadata,'$.upload_date'))=8
    AND json_extract(metadata,'$.upload_date') NOT GLOB '*[^0-9]*'
    THEN json_extract(metadata,'$.upload_date') END,strftime('%Y%m%d',created,'unixepoch'))"""
PUBLICATION_ORDER = f"{PUBLICATION_DATE} DESC,created DESC,video.id DESC"
DOWNLOAD_DATE = """CASE WHEN json_type(metadata,'$.downloaded_at') IN ('integer','real')
    AND json_extract(metadata,'$.downloaded_at')>0 THEN json_extract(metadata,'$.downloaded_at') ELSE created END"""


def publication_order(value):
    if value not in {"newest", "oldest"}:
        raise ValueError("invalid_sort")
    return PUBLICATION_ORDER if value == "newest" else PUBLICATION_ORDER.replace("DESC", "ASC")


# Manual order of a playlist or channel page: positioned videos first, then the rest, newest first. Takes the scope twice.
MANUAL_POSITION = "(SELECT o.position FROM video_order o WHERE o.scope=? AND o.video_id=video.id)"
MANUAL_ORDER = f"{MANUAL_POSITION} IS NULL,{MANUAL_POSITION},{PUBLICATION_ORDER}"
ORDER_SCOPE = re.compile(r"(playlist|channel):[^\s]{1,200}\Z")

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY CHECK(id=1), prefs TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS watch_time (day TEXT PRIMARY KEY,
    seconds INTEGER NOT NULL DEFAULT 0 CHECK(seconds BETWEEN 0 AND 86400),
    normal_seconds INTEGER NOT NULL DEFAULT 0 CHECK(normal_seconds BETWEEN 0 AND 172800));
CREATE TABLE IF NOT EXISTS watch_video_day (day TEXT NOT NULL, video_id TEXT NOT NULL,
    completed INTEGER NOT NULL DEFAULT 0 CHECK(completed IN (0,1)), PRIMARY KEY(day,video_id));
CREATE TABLE IF NOT EXISTS watch_session (
    id TEXT PRIMARY KEY, video_id TEXT NOT NULL, title TEXT NOT NULL, channel_id TEXT,
    channel_name TEXT NOT NULL DEFAULT '', duration INTEGER NOT NULL DEFAULT 0, day TEXT NOT NULL,
    hour INTEGER NOT NULL CHECK(hour BETWEEN 0 AND 23), weekday INTEGER NOT NULL CHECK(weekday BETWEEN 0 AND 6),
    started_at INTEGER NOT NULL, ended_at INTEGER NOT NULL,
    seconds INTEGER NOT NULL DEFAULT 0 CHECK(seconds BETWEEN 0 AND 86400),
    normal_seconds INTEGER NOT NULL DEFAULT 0 CHECK(normal_seconds BETWEEN 0 AND 172800),
    end_position REAL NOT NULL DEFAULT 0, completed INTEGER NOT NULL DEFAULT 0 CHECK(completed IN (0,1))
);
CREATE INDEX IF NOT EXISTS watch_session_day ON watch_session(day DESC, ended_at DESC);
CREATE INDEX IF NOT EXISTS watch_session_video ON watch_session(video_id);
CREATE TABLE IF NOT EXISTS app_option (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS system_event (
    id INTEGER PRIMARY KEY, timestamp INTEGER NOT NULL, area TEXT NOT NULL,
    code TEXT NOT NULL, severity TEXT NOT NULL, detail TEXT
);
CREATE TABLE IF NOT EXISTS channel (
    id TEXT PRIMARY KEY, name TEXT NOT NULL, folder TEXT NOT NULL, source TEXT UNIQUE,
    overrides TEXT NOT NULL, auto INTEGER DEFAULT 0, next_sync INTEGER NOT NULL DEFAULT 0,
    baseline INTEGER NOT NULL DEFAULT 0, title_filter TEXT NOT NULL DEFAULT '', tags TEXT NOT NULL DEFAULT '[]',
    listed INTEGER NOT NULL DEFAULT 1 CHECK(listed IN (0,1)), ordinal INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS playlist (
    id TEXT PRIMARY KEY, name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '', tags TEXT NOT NULL DEFAULT '[]', ordinal INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS channel_style (
    id TEXT PRIMARY KEY REFERENCES channel(id) ON DELETE CASCADE,
    icon TEXT NOT NULL, color TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS playlist_style (
    id TEXT PRIMARY KEY REFERENCES playlist(id) ON DELETE CASCADE,
    icon TEXT NOT NULL, color TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS video (
    id TEXT PRIMARY KEY, url TEXT NOT NULL, title TEXT NOT NULL,
    channel_id TEXT REFERENCES channel(id), kind TEXT NOT NULL,
    state TEXT NOT NULL, prefs TEXT NOT NULL, capture_overrides TEXT NOT NULL DEFAULT '{}',
    metadata TEXT, folder TEXT,
    pending_folder TEXT, pending_channel TEXT, percent INTEGER DEFAULT 0, error TEXT,
    progress_phase TEXT, progress_estimated INTEGER NOT NULL DEFAULT 0,
    position REAL DEFAULT 0, watched_at INTEGER, created INTEGER NOT NULL,
    unopened_auto INTEGER NOT NULL DEFAULT 0, watched INTEGER NOT NULL DEFAULT 0,
    ignored INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS playlist_item (
    playlist_id TEXT NOT NULL REFERENCES playlist(id) ON DELETE CASCADE,
    video_id TEXT NOT NULL REFERENCES video(id) ON DELETE CASCADE,
    PRIMARY KEY(playlist_id, video_id)
);
CREATE TABLE IF NOT EXISTS scan (
    source TEXT PRIMARY KEY, name TEXT, state TEXT NOT NULL, error TEXT,
    playlists_state TEXT NOT NULL DEFAULT 'idle'
);
CREATE TABLE IF NOT EXISTS entry (
    source TEXT NOT NULL, id TEXT NOT NULL, title TEXT NOT NULL, kind TEXT NOT NULL,
    duration REAL, url TEXT NOT NULL, ordinal INTEGER NOT NULL, PRIMARY KEY(source,id)
);
CREATE TABLE IF NOT EXISTS source_playlist (
    source TEXT NOT NULL, id TEXT NOT NULL, title TEXT NOT NULL, ordinal INTEGER NOT NULL,
    state TEXT NOT NULL DEFAULT 'idle', error TEXT, PRIMARY KEY(source,id)
);
CREATE TABLE IF NOT EXISTS playlist_entry (
    source TEXT NOT NULL, playlist_id TEXT NOT NULL, video_id TEXT NOT NULL, ordinal INTEGER NOT NULL,
    PRIMARY KEY(source,playlist_id,video_id)
);
CREATE INDEX IF NOT EXISTS playlist_entry_video ON playlist_entry(source,video_id);
CREATE TABLE IF NOT EXISTS playlist_link (
    playlist_id TEXT PRIMARY KEY REFERENCES playlist(id) ON DELETE CASCADE,
    source TEXT NOT NULL, youtube_id TEXT NOT NULL, UNIQUE(source,youtube_id)
);
CREATE TRIGGER IF NOT EXISTS playlist_link_new_video AFTER INSERT ON video BEGIN
    INSERT OR IGNORE INTO playlist_item (playlist_id,video_id)
    SELECT l.playlist_id,NEW.id FROM playlist_link l
    JOIN playlist_entry e ON e.source=l.source AND e.playlist_id=l.youtube_id WHERE e.video_id=NEW.id;
END;
CREATE INDEX IF NOT EXISTS playlist_item_video ON playlist_item(video_id,playlist_id);
CREATE TABLE IF NOT EXISTS seen (
    channel_id TEXT NOT NULL REFERENCES channel(id) ON DELETE CASCADE, id TEXT NOT NULL,
    PRIMARY KEY(channel_id,id)
);
CREATE TABLE IF NOT EXISTS channel_profile (
    source TEXT PRIMARY KEY, profile TEXT NOT NULL, asset_key TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS channel_description (
    channel_id TEXT PRIMARY KEY REFERENCES channel(id) ON DELETE CASCADE, description TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS track_job (
    video_id TEXT NOT NULL REFERENCES video(id) ON DELETE CASCADE,
    kind TEXT NOT NULL, code TEXT NOT NULL, allow_auto INTEGER NOT NULL,
    exact INTEGER NOT NULL, state TEXT NOT NULL, resolved TEXT, error TEXT, retry_at INTEGER NOT NULL DEFAULT 0,
    attempts INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY(video_id,kind,code)
);
CREATE INDEX IF NOT EXISTS track_pending ON track_job(state);
CREATE INDEX IF NOT EXISTS video_state ON video(state,created);
CREATE INDEX IF NOT EXISTS video_channel_recent ON video(state,channel_id,created);
CREATE INDEX IF NOT EXISTS video_resume ON video(state,watched_at) WHERE position>0;
CREATE INDEX IF NOT EXISTS entry_order ON entry(source,ordinal);
CREATE TABLE IF NOT EXISTS playlist_owner (
    playlist_id TEXT PRIMARY KEY REFERENCES playlist(id) ON DELETE CASCADE, source TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS video_order (
    scope TEXT NOT NULL, video_id TEXT NOT NULL REFERENCES video(id) ON DELETE CASCADE,
    position INTEGER NOT NULL, PRIMARY KEY(scope, video_id)
);
CREATE TRIGGER IF NOT EXISTS video_order_playlist_gone AFTER DELETE ON playlist
    BEGIN DELETE FROM video_order WHERE scope='playlist:'||old.id; END;
CREATE TRIGGER IF NOT EXISTS video_order_channel_gone AFTER DELETE ON channel
    BEGIN DELETE FROM video_order WHERE scope='channel:'||old.id; END;
CREATE TRIGGER IF NOT EXISTS video_order_item_gone AFTER DELETE ON playlist_item
    BEGIN DELETE FROM video_order WHERE scope='playlist:'||old.playlist_id AND video_id=old.video_id; END;
"""
SCHEMA += f"""
CREATE INDEX IF NOT EXISTS video_publication ON video(state,{PUBLICATION_DATE} DESC,created DESC,id DESC);
CREATE INDEX IF NOT EXISTS video_kind_publication ON video(state,kind,{PUBLICATION_DATE} DESC,created DESC,id DESC);
CREATE INDEX IF NOT EXISTS video_channel_kind_publication ON video(state,channel_id,kind,{PUBLICATION_DATE} DESC,created DESC,id DESC);
CREATE INDEX IF NOT EXISTS video_watched_publication ON video(state,watched,{PUBLICATION_DATE} DESC,created DESC,id DESC);
CREATE INDEX IF NOT EXISTS video_ignored ON video(ignored,state);
DROP INDEX IF EXISTS video_download_age;
CREATE INDEX IF NOT EXISTS video_download_order ON video(state,{DOWNLOAD_DATE},id);
CREATE INDEX IF NOT EXISTS video_library_kind ON video(ignored,kind,{PUBLICATION_DATE} DESC,created DESC,id DESC,state);
CREATE INDEX IF NOT EXISTS video_library_channel ON video(ignored,channel_id,kind,{PUBLICATION_DATE} DESC,created DESC,id DESC,state);
"""


def encode(value):
    return json.dumps(value, ensure_ascii=False)


def preferences(data, partial=False):
    if not isinstance(data, dict):
        raise ValueError("invalid_preferences")
    values = {}
    for key, value in data.items():
        if key not in DEFAULTS:
            raise ValueError("invalid_preferences")
        if partial and value is None:
            continue
        if partial and key in {"auto_delete_days", "new_badge_days", "quality_fallback"}:
            raise ValueError("invalid_preferences")
        if key in NUMERIC_PREFS:
            valid = type(value) is int and 0 <= value <= 1000000
        elif key == "auto_subtitles":
            valid = type(value) is bool
        elif key in LANGUAGE_PREFS:
            valid = isinstance(value, str) and (value in LANGUAGE_PREFS[key] or bool(collector.LANGUAGE_TAG.fullmatch(value)))
        else:
            valid = isinstance(value, str) and value in CHOICES[key]
        if not valid:
            raise ValueError("invalid_preferences")
        values[key] = value
    return values if partial else {**DEFAULTS, **values}


def fallback_choice(data):
    """The missing-resolution rule chosen for one download; None keeps the global preference."""
    value = data.get("quality_fallback")
    if value in (None, ""):
        return None
    if value not in CHOICES["quality_fallback"]:
        raise ValueError("invalid_resolution_choice")
    return value


def capture_preferences(data):
    overrides = preferences(data, partial=True)
    if {"shorts", "lives", *NUMERIC_PREFS} & overrides.keys():
        raise ValueError("invalid_preferences")
    return overrides


def label(value):
    if not isinstance(value, str) or not value.strip() or len(value.strip()) > 100:
        raise ValueError("invalid_name")
    return value.strip()


def checked_tags(value):
    if not isinstance(value, list) or len(value) > 30 or any(
            not isinstance(tag, str) or not tag.strip() or len(tag.strip()) > 32 for tag in value):
        raise ValueError("invalid_tags")
    return sorted({tag.strip() for tag in value}, key=str.casefold)


def checked_description(value):
    if not isinstance(value, str) or len(value) > 5000:
        raise ValueError("invalid_description")
    return value.strip()


def checked_rule(value):
    if not isinstance(value, str) or len(value) > 120:
        raise ValueError("invalid_title_filter")
    return value.strip()


def allowed(kind, mode, lives="include"):
    return collector.content_allowed(kind, {"shorts": mode, "lives": lives})


def valid_selection(items):
    return isinstance(items, list) and all(isinstance(item, str) and collector.VIDEO_ID.fullmatch(item)
                                           for item in items)


def timestamp():
    return int(time.time())


# Waits added after YouTube's own retry time before a rate-limited subtitle is requested again.
# YouTube playlists counted right after a channel's playlists are listed; the rest are counted when opened.
PLAYLIST_AUTO_SCAN = 100
TRACK_RETRY_DELAYS = (15 * 60, 60 * 60, 6 * 60 * 60, 24 * 60 * 60)


def automatic_track_retry(job):
    """Return when a rate-limited subtitle will be requested again, or None."""
    if (job["state"] != "failed" or job["kind"] != "subtitle" or job["error"] != "track_rate_limited"
            or job["attempts"] >= len(TRACK_RETRY_DELAYS)):
        return None
    return job["retry_at"] + TRACK_RETRY_DELAYS[job["attempts"]]


def collection_appearance(value, default_icon="folder"):
    if not isinstance(value, dict):
        raise ValueError("invalid_appearance")
    icon, color = value.get("icon", default_icon), value.get("color", "#bebebe")
    if (not isinstance(icon, str) or icon not in COLLECTION_ICONS
            or not isinstance(color, str) or not re.fullmatch(r"#[a-fA-F0-9]{6}", color)):
        raise ValueError("invalid_appearance")
    return {"icon": icon, "color": color.lower()}


def save_collection_appearance(db, table, item_id, value, default_icon="folder"):
    style = collection_appearance(value, default_icon)
    db.execute(f"""INSERT INTO {table} (id,icon,color) VALUES (?,?,?)
        ON CONFLICT(id) DO UPDATE SET icon=excluded.icon,color=excluded.color""",
               (item_id, style["icon"], style["color"]))


def system_event(db, area, code, detail=None, severity="info"):
    if detail:
        detail = re.sub(r"https?://\S+", "[URL]", str(detail))[-1200:]
    db.execute("INSERT INTO system_event(timestamp,area,code,severity,detail) VALUES (?,?,?,?,?)",
               (timestamp(), area, code, severity, detail))
    db.execute("DELETE FROM system_event WHERE id <= (SELECT max(id)-100 FROM system_event)")


class ArchiveConnection(sqlite3.Connection):
    """A connection carrying file snapshots for its metadata transaction."""


class Archive:
    def __init__(self, data, root):
        self.data = Path(data).resolve()
        self.library = Path(root).resolve() / "library"
        self.work = self.library.parent / "work"
        self.playlist_directory = self.library.parent / "Playlists"
        self.exporting = Counter()
        self.preparing_playback = Counter()
        self.maintenance = self.data / "maintenance"
        self.pending_maintenance = self.maintenance / "pending.json"
        self.maintenance_lock = threading.Lock()
        self.branding = self.data / "branding"
        self.playback = self.work / "playback"
        self.loose_playlists = {}
        self.takeout_previews = {}
        self.takeout_lock = threading.Lock()
        self.playback_budget = max(1, int(os.environ.get("GRIDTUBE_PLAYBACK_CACHE_MIB", "4096"))) * 1024 ** 2
        self.playback_lock = threading.Lock()
        self.dependency_lock = threading.Lock()
        self.backups = Path(os.environ.get("GRIDTUBE_BACKUP_DIR") or self.library.parent / "Backups").resolve()
        self.full_job = {"state": "idle"}
        self.full_job_lock = threading.Lock()
        # The archive check runs in the background and reports how far it got.
        self.library_check = {"state": "idle"}
        self.library_check_lock = threading.Lock()
        self.full_cancel = threading.Event()
        for path in (self.data, self.library, self.work, self.branding, self.playback):
            path.mkdir(parents=True, exist_ok=True)
        self.changed = threading.Event()
        self.capture_cancelled = threading.Event()
        self.catalog = ThreadPoolExecutor(max_workers=1, thread_name_prefix="catalog")
        self.playlist_worker = ThreadPoolExecutor(max_workers=1, thread_name_prefix="playlist-scan")
        self.origins = ThreadPoolExecutor(max_workers=1, thread_name_prefix="video-origin")
        self.titles = ThreadPoolExecutor(max_workers=1, thread_name_prefix="video-title")
        self.origin_lock = threading.Lock()
        self.origin_attempts = {}
        self.profile_lock = threading.Lock()
        self.profile_attempts = {}
        self.profile_fetching = set()
        self.files_lock = threading.Lock()
        self.next_retention_check = 0
        self.next_track_retry = 0
        self.resolution_cache = {}
        with self.db() as db:
            db.execute("PRAGMA journal_mode=WAL")
            # Add fields referenced by new indexes before running the full schema.
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='video'").fetchone():
                columns = {row["name"] for row in db.execute("PRAGMA table_info(video)")}
                for column in ("watched", "ignored"):
                    if column not in columns:
                        db.execute(f"ALTER TABLE video ADD COLUMN {column} INTEGER NOT NULL DEFAULT 0")
            db.executescript(SCHEMA)
            watch_time_columns = {row["name"] for row in db.execute("PRAGMA table_info(watch_time)")}
            if "normal_seconds" not in watch_time_columns:
                db.execute("ALTER TABLE watch_time ADD COLUMN normal_seconds INTEGER NOT NULL DEFAULT 0 CHECK(normal_seconds BETWEEN 0 AND 172800)")
                db.execute("UPDATE watch_time SET normal_seconds=seconds")
            watch_video_columns = {row["name"] for row in db.execute("PRAGMA table_info(watch_video_day)")}
            if "completed" not in watch_video_columns:
                db.execute("ALTER TABLE watch_video_day ADD COLUMN completed INTEGER NOT NULL DEFAULT 0 CHECK(completed IN (0,1))")
            playlist_columns = {row["name"] for row in db.execute("PRAGMA table_info(playlist)")}
            if "description" not in playlist_columns:
                db.execute("ALTER TABLE playlist ADD COLUMN description TEXT NOT NULL DEFAULT ''")
            if "tags" not in playlist_columns:
                db.execute("ALTER TABLE playlist ADD COLUMN tags TEXT NOT NULL DEFAULT '[]'")
            if "title_filter" not in {row["name"] for row in db.execute("PRAGMA table_info(channel)")}:
                db.execute("ALTER TABLE channel ADD COLUMN title_filter TEXT NOT NULL DEFAULT ''")
            if "tags" not in {row["name"] for row in db.execute("PRAGMA table_info(channel)")}:
                db.execute("ALTER TABLE channel ADD COLUMN tags TEXT NOT NULL DEFAULT '[]'")
            if "listed" not in {row["name"] for row in db.execute("PRAGMA table_info(channel)")}:
                db.execute("ALTER TABLE channel ADD COLUMN listed INTEGER NOT NULL DEFAULT 1 CHECK(listed IN (0,1))")
            if "playlists_state" not in {row["name"] for row in db.execute("PRAGMA table_info(scan)")}:
                db.execute("ALTER TABLE scan ADD COLUMN playlists_state TEXT NOT NULL DEFAULT 'idle'")
                db.execute("UPDATE scan SET state='stale' WHERE state='ready'")
            if "cover" not in {row["name"] for row in db.execute("PRAGMA table_info(source_playlist)")}:
                db.execute("ALTER TABLE source_playlist ADD COLUMN cover TEXT")
            if "ordinal" not in {row["name"] for row in db.execute("PRAGMA table_info(channel)")}:
                db.execute("ALTER TABLE channel ADD COLUMN ordinal INTEGER NOT NULL DEFAULT 0")
            if "ordinal" not in {row["name"] for row in db.execute("PRAGMA table_info(playlist)")}:
                db.execute("ALTER TABLE playlist ADD COLUMN ordinal INTEGER NOT NULL DEFAULT 0")
            db.execute("UPDATE scan SET playlists_state='idle' WHERE playlists_state='loading'")
            db.execute("UPDATE source_playlist SET state='idle' WHERE state='loading'")
            columns = {row["name"] for row in db.execute("PRAGMA table_info(video)")}
            if "capture_overrides" not in columns:
                db.execute("ALTER TABLE video ADD COLUMN capture_overrides TEXT NOT NULL DEFAULT '{}'")
            if "unopened_auto" not in columns:
                db.execute("ALTER TABLE video ADD COLUMN unopened_auto INTEGER NOT NULL DEFAULT 0")
            if "progress_phase" not in columns:
                db.execute("ALTER TABLE video ADD COLUMN progress_phase TEXT")
            if "progress_estimated" not in columns:
                db.execute("ALTER TABLE video ADD COLUMN progress_estimated INTEGER NOT NULL DEFAULT 0")
            track_columns = {row["name"] for row in db.execute("PRAGMA table_info(track_job)")}
            if "retry_at" not in track_columns:
                db.execute("ALTER TABLE track_job ADD COLUMN retry_at INTEGER NOT NULL DEFAULT 0")
            if "attempts" not in track_columns:
                db.execute("ALTER TABLE track_job ADD COLUMN attempts INTEGER NOT NULL DEFAULT 0")
            db.execute("INSERT OR IGNORE INTO settings VALUES (1,?)", (encode(DEFAULTS),))
            if collector.DEPENDENCY_STARTUP_ERROR:
                system_event(db, "dependency", collector.DEPENDENCY_STARTUP_ERROR, severity="error")
            db.execute("UPDATE scan SET state='error', error='interrupted' WHERE state='loading'")
            self.recover_downloads(db)
            db.execute("""UPDATE video SET state='queued',percent=0,error=NULL,progress_phase=NULL,progress_estimated=0
                          WHERE state='failed' AND (lower(error) LIKE '%unable to download video subtitles%'
                            OR error LIKE '%Postprocessing: Conversion failed!%')""")
        self.apply_pending_maintenance()
        try:
            full_backup.remove_partials(self.backups)
        except OSError:
            logging.exception("Could not remove an interrupted full backup")
        self.expire_badges()
        self.refresh_playlist_files()

    @contextmanager
    def db(self):
        db = sqlite3.connect(self.data / "library.sqlite", timeout=15, factory=ArchiveConnection)
        db.manifest_snapshots = {}
        db.row_factory = sqlite3.Row
        db.create_function("fold", 1, str.casefold, deterministic=True)
        db.create_function("title_key", 1, collector.title_key, deterministic=True)
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA synchronous=NORMAL")
        try:
            with db:
                yield db
        except BaseException:
            for bundle, previous in reversed(db.manifest_snapshots.items()):
                try:
                    self.restore_manifest_snapshot(bundle, previous)
                except OSError:
                    logging.exception("Could not restore a video manifest after a database rollback")
            raise
        finally:
            db.manifest_snapshots.clear()
            db.close()

    def defaults(self, db):
        return {**DEFAULTS, **json.loads(db.execute("SELECT prefs FROM settings").fetchone()["prefs"])}

    def playlist_rows(self, db, playlist_id, sort=None):
        scope = f"playlist:{playlist_id}"
        if sort is None:
            # Playlist files follow the order the owner arranged by hand, when there is one.
            sort = "manual" if db.execute("SELECT 1 FROM video_order WHERE scope=? LIMIT 1", (scope,)).fetchone() else "newest"
        if sort == "manual":
            return db.execute(f"""SELECT video.id,video.folder,video.metadata FROM playlist_item p
                JOIN video ON video.id=p.video_id WHERE p.playlist_id=? AND video.state='ready'
                ORDER BY {MANUAL_ORDER}""", (playlist_id, scope, scope)).fetchall()
        return db.execute(f"""SELECT video.id,video.folder,video.metadata FROM playlist_item p
            JOIN video ON video.id=p.video_id WHERE p.playlist_id=? AND video.state='ready'
            ORDER BY {publication_order(sort)}""", (playlist_id,)).fetchall()

    def library_summary(self):
        """What the archive holds: counts from the catalog and the space its files take on disk."""
        with self.db() as db:
            summary = dict(db.execute("""SELECT
                COUNT(CASE WHEN state='ready' THEN 1 END) AS videos,
                COUNT(CASE WHEN state='ready' AND kind='shorts' THEN 1 END) AS shorts,
                COUNT(CASE WHEN state='ready' AND kind='streams' THEN 1 END) AS streams,
                COALESCE(SUM(CASE WHEN state='ready' AND json_type(metadata,'$.duration') IN ('integer','real')
                    THEN json_extract(metadata,'$.duration') END),0) AS duration,
                COUNT(CASE WHEN state='ready' AND watched=1 THEN 1 END) AS watched,
                COUNT(CASE WHEN state IN ('queued','running','cancelling') THEN 1 END) AS queued,
                COUNT(CASE WHEN state='failed' THEN 1 END) AS failed FROM video""").fetchone())
            summary["channels"] = db.execute("SELECT count(*) FROM channel").fetchone()[0]
            summary["playlists"] = db.execute("SELECT count(*) FROM playlist").fetchone()[0]
        # Walking a large archive is slow on small boards, so the size is reused for a few minutes.
        cached = getattr(self, "_storage_summary", None)
        if not cached or time.monotonic() - cached[0] > 300:
            size = files = 0
            pending = [self.library]
            while pending:
                try:
                    with os.scandir(pending.pop()) as entries:
                        for entry in entries:
                            try:
                                if entry.is_dir(follow_symlinks=False):
                                    pending.append(entry.path)
                                elif entry.is_file(follow_symlinks=False):
                                    size += entry.stat(follow_symlinks=False).st_size
                                    files += 1
                            except OSError:
                                continue
                except OSError:
                    continue
            try:
                free = shutil.disk_usage(self.library).free
            except OSError:
                free = None
            cached = self._storage_summary = (time.monotonic(), {"bytes": size, "files": files, "free_bytes": free})
        return {**summary, **cached[1]}

    @staticmethod
    def scope_filter(scope):
        """The SQL condition and parameters selecting the videos shown on a playlist or channel page."""
        kind, key = scope.split(":", 1)
        if kind == "playlist":
            return "id IN (SELECT video_id FROM playlist_item WHERE playlist_id=?)", [key]
        # Loose videos from this YouTube channel appear on its page too; they stay in Unfiled.
        return """(channel_id=? OR (channel_id IS NULL AND json_extract(metadata,'$.source_channel_url')
                IN (SELECT source FROM channel WHERE id=? AND source IS NOT NULL)))""", [key, key]

    def move_in_order(self, scope, video_id, before=None, after=None, to=None, base="manual"):
        """Place a video before or after another one, one step up or down, or at the start or end,
        in the manual order of a playlist or channel. The move starts from the order on screen (base): from
        newest or oldest it replaces any earlier arrangement, so arranging by hand can start from either."""
        if base not in {"manual", "newest", "oldest"}:
            raise ValueError("invalid_order")
        if not isinstance(scope, str) or not ORDER_SCOPE.fullmatch(scope) or not isinstance(video_id, str):
            raise ValueError("invalid_order")
        targets = [value for value in (before, after, to) if value is not None]
        if len(targets) != 1 or not isinstance(targets[0], str) or to not in {None, "start", "end", "up", "down"}:
            raise ValueError("invalid_order")
        anchor = before if before is not None else after
        kind, key = scope.split(":", 1)
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            if not db.execute(f"SELECT 1 FROM {kind} WHERE id=?", (key,)).fetchone():
                abort(404)
            where, params = self.scope_filter(scope)
            order, order_params = (MANUAL_ORDER, (scope, scope)) if base == "manual" else (publication_order(base), ())
            ids = [row["id"] for row in db.execute(
                f"SELECT id FROM video WHERE {where} AND state NOT IN ('removed') ORDER BY {order}",
                (*params, *order_params))]
            if video_id not in ids or anchor == video_id or (anchor is not None and anchor not in ids):
                raise ValueError("invalid_order")
            current = ids.index(video_id)
            ids.remove(video_id)
            index = {"start": 0, "end": len(ids), "up": max(current - 1, 0), "down": min(current + 1, len(ids))}.get(to)
            if index is None:
                index = ids.index(anchor) + (after is not None)
            ids.insert(index, video_id)
            db.execute("DELETE FROM video_order WHERE scope=?", (scope,))
            db.executemany("INSERT INTO video_order(scope,video_id,position) VALUES (?,?,?)",
                           [(scope, value, number) for number, value in enumerate(ids, 1)])
        if kind == "playlist":
            self.refresh_playlist_files([key])
        return ids.index(video_id) + 1

    @staticmethod
    def playlist_asset(bundle, filename):
        if not isinstance(filename, str) or not filename or filename in {".", ".."} or re.search(r"[/\\:\r\n\0]", filename):
            raise ValueError("playlist_media_missing")
        path = bundle / filename
        if path.resolve() != path:
            raise ValueError("playlist_media_missing")
        return path

    def refresh_playlist_files(self, playlist_ids=None):
        if playlist_ids == []:
            return
        try:
            self.playlist_directory.mkdir(exist_ok=True)
        except OSError:
            logging.exception("Could not create the on-disk playlist directory")
            with self.db() as db:
                system_event(db, "library", "playlist_write_failed", severity="error")
            return
        with self.db() as db:
            if playlist_ids is None:
                playlist_ids = [row["id"] for row in db.execute("SELECT id FROM playlist")]
            for playlist_id in playlist_ids:
                playlist = db.execute("SELECT name FROM playlist WHERE id=?", (playlist_id,)).fetchone()
                if not playlist:
                    continue
                try:
                    paths = []
                    for row in self.playlist_rows(db, playlist_id):
                        video = self.playlist_asset(self.video_bundle(row), json.loads(row["metadata"])["filename"])
                        paths.append((Path("../..") / video.relative_to(self.library.parent)).as_posix())
                    folder = self.playlist_directory / f"{collector.safe_name(playlist['name'])} [{playlist_id}]"
                    if folder.resolve() != folder:
                        raise ValueError("playlist_write_failed")
                    playlist_files.write_m3u(folder, paths)
                except (OSError, KeyError, ValueError, TypeError, RuntimeError):
                    logging.exception("Could not update the on-disk playlist %s", playlist_id)
                    system_event(db, "library", "playlist_write_failed", playlist_id, "error")

    def refresh_video_playlists(self, video_id):
        with self.db() as db:
            ids = [row["playlist_id"] for row in db.execute(
                "SELECT playlist_id FROM playlist_item WHERE video_id=?", (video_id,))]
        self.refresh_playlist_files(ids)

    def export_playlist(self, playlist_id, sort="newest"):
        if sort not in {"newest", "oldest", "manual"}:
            raise ValueError("invalid_sort")
        with self.files_lock, self.db() as db:
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            playlist = db.execute("SELECT name FROM playlist WHERE id=?", (playlist_id,)).fetchone()
            if not playlist:
                abort(404)
            paths, files, ids = [], [], []
            for row in self.playlist_rows(db, playlist_id, sort):
                bundle = self.video_bundle(row)
                meta = json.loads(row["metadata"])
                video = self.playlist_asset(bundle, meta["filename"])
                if not video.is_file():
                    raise ValueError("playlist_media_missing")
                prefix = Path("Videos") / f"{len(ids) + 1:04d} - {bundle.name}"
                paths.append((prefix / video.name).as_posix())
                files.append((video, paths[-1]))
                sidecars = {"video.json", meta.get("thumbnail"), *meta.get("subtitles", {}).values(),
                            *meta.get("audio_tracks", {}).values()} - {None, video.name}
                for name in sorted(sidecars):
                    source = self.playlist_asset(bundle, name)
                    if source.is_file():
                        files.append((source, (prefix / name).as_posix()))
                ids.append(row["id"])
            self.exporting.update(ids)

        def release():
            with self.files_lock:
                self.exporting.subtract(ids)
                for video_id in ids:
                    if self.exporting[video_id] <= 0:
                        del self.exporting[video_id]

        filename = quote(collector.safe_name(playlist["name"]) + ".zip")
        response = Response(playlist_files.export_zip(paths, files), mimetype="application/zip",
                            headers={"Content-Disposition": f"attachment; filename=playlist.zip; filename*=UTF-8''{filename}",
                                     "Cache-Control": "no-store"})
        response.call_on_close(release)
        return response

    def validate_backup_row(self, table, row):
        if table == "settings":
            if row["id"] != 1:
                raise ValueError("backup_invalid")
            preferences(json.loads(row["prefs"]))
        elif table in {"channel", "playlist"}:
            if not re.fullmatch(r"[a-f0-9]{10}", row["id"]):
                raise ValueError("backup_invalid")
            label(row["name"])
            if table == "playlist":
                checked_tags(json.loads(row["tags"]))
                checked_description(row["description"])
            else:
                folder = self.playlist_asset(self.library, row["folder"])
                if not folder.name.endswith(f" [{row['id']}]"):
                    raise ValueError("backup_invalid")
                if row["source"] and collector.youtube_url(row["source"], "channel")[0] != row["source"]:
                    raise ValueError("backup_invalid")
                preferences(json.loads(row["overrides"]), partial=True)
                checked_rule(row["title_filter"])
        elif table in {"channel_style", "playlist_style"}:
            collection_appearance(row)
        elif table == "track_job":
            if row["kind"] not in {"audio", "subtitle"} or not collector.LANGUAGE_TAG.fullmatch(row["code"]):
                raise ValueError("backup_invalid")
            if row["state"] == "running":
                row["state"] = "queued"
        elif table == "video":
            return self.validate_backup_video(row)
        elif table == "watch_session":
            checked_session_row(row)
        elif table == "app_option":
            if row["key"] != "watch_history" or row["value"] not in {"on", "off"}:
                raise ValueError("backup_invalid")
        return False

    def validate_backup_video(self, row):
        if type(row["ignored"]) is not int or row["ignored"] not in {0, 1}:
            raise ValueError("backup_invalid")
        if type(row["watched"]) is not int or row["watched"] not in {0, 1}:
            raise ValueError("backup_invalid")
        if type(row["unopened_auto"]) is not int or row["unopened_auto"] not in {0, 1}:
            raise ValueError("backup_invalid")
        if collector.youtube_url(row["url"], "video")[1] != row["id"]:
            raise ValueError("backup_invalid")
        if row["state"] not in {"ready", "removed", "queued", "running", "failed", "cancelling"}:
            raise ValueError("backup_invalid")
        prefs = json.loads(row["prefs"])
        rule = checked_rule(prefs.pop("title_filter", ""))
        prefs = preferences(prefs)
        if rule:
            prefs["title_filter"] = rule
        row["prefs"] = encode(prefs)
        capture_preferences(json.loads(row["capture_overrides"]))
        row["pending_folder"] = row["pending_channel"] = None
        if row["state"] == "running":
            row.update(state="queued", percent=0, progress_phase=None, progress_estimated=0)
        if row["state"] == "cancelling":
            row.update(state="failed", error="download_cancelled", progress_phase=None, progress_estimated=0)
        if row["state"] in {"ready", "removed"}:
            bundle = self.video_bundle(row)
            meta = json.loads(row["metadata"])
            picture = self.playlist_asset(bundle, meta["filename"])
            for name in (meta.get("thumbnail"), *meta.get("audio_tracks", {}).values(), *meta.get("subtitles", {}).values()):
                if name is not None:
                    self.playlist_asset(bundle, name)
            source = meta.get("source_channel_url")
            if source and collector.youtube_url(source, "channel")[0] != source:
                raise ValueError("backup_invalid")
            if row["state"] == "ready" and not picture.is_file():
                row.update(state="removed", error="external_media_missing")
                return True
        return False

    def preview_backup(self, upload):
        with self.maintenance_lock:
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            self.maintenance.mkdir(exist_ok=True)
            token = uuid.uuid4().hex
            with tempfile.TemporaryDirectory(dir=self.maintenance) as scratch:
                candidate = Path(scratch) / "catalog.sqlite3"
                try:
                    counts = catalog_backup.load_backup(upload, candidate, SCHEMA, self.validate_backup_row)
                except (sqlite3.Error, ValueError, AttributeError, KeyError, TypeError) as exc:
                    raise ValueError("backup_invalid") from exc
                for previous in self.maintenance.glob("preview-*.sqlite3"):
                    previous.unlink(missing_ok=True)
                candidate.rename(self.maintenance / f"preview-{token}.sqlite3")
            return {"token": token, **counts}

    def stage_maintenance(self, operation):
        with self.maintenance_lock, self.files_lock:
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            if self.exporting:
                raise ValueError("playlist_export_busy")
            if self.preparing_playback:
                raise ValueError("playback_busy")
            if self.full_job.get("state") == "running":
                raise ValueError("full_backup_busy")
            token = operation.get("token")
            if operation["action"] == "restore" and not self.backup_candidate(token).is_file():
                raise ValueError("backup_preview_missing")
            self.maintenance.mkdir(exist_ok=True)
            staged = self.maintenance / "pending.tmp"
            staged.write_text(encode(operation), encoding="utf-8")
            staged.replace(self.pending_maintenance)

    def backup_candidate(self, token):
        if not isinstance(token, str) or not re.fullmatch(r"[a-f0-9]{32}", token):
            raise ValueError("backup_preview_missing")
        return self.maintenance / f"preview-{token}.sqlite3"

    def apply_pending_maintenance(self):
        if not self.pending_maintenance.is_file():
            return
        candidate = None
        operation = {}
        try:
            operation = json.loads(self.pending_maintenance.read_text(encoding="utf-8"))
            action = operation["action"]
            if action == "restore":
                candidate = self.backup_candidate(operation["token"])
                if not candidate.is_file():
                    raise ValueError("backup_preview_missing")
                targets = [self.playlist_directory]
            elif action == "reset":
                targets = [self.branding, self.playlist_directory, self.work]
                if operation["disk"] is True:
                    targets.append(self.library)
            else:
                raise ValueError("backup_invalid")
            if any(path.resolve() != path for path in targets):
                raise ValueError("maintenance_invalid_path")
            with self.db() as db:
                catalog_backup.replace_catalog(db, candidate)
                db.execute("INSERT OR IGNORE INTO settings VALUES (1,?)", (encode(DEFAULTS),))
                if candidate:
                    catalog_backup.verify_restored_catalog(db)
            for path in targets:
                if path.exists():
                    shutil.rmtree(path)
                path.mkdir()
            self.playback.mkdir(exist_ok=True)
            with self.db() as db:
                if candidate:
                    db.execute("ATTACH DATABASE ? AS restored", (str(candidate),))
                    catalog_backup.verify_restored_catalog(db)
                    db.execute("DETACH DATABASE restored")
                    if operation.get("redownload_missing") is True:
                        system_event(db, "system", "backup_missing_queued", self.requeue_missing_media(db))
                system_event(db, "system", "backup_restored" if action == "restore" else "data_reset",
                             operation.get("token"))
        except (OSError, ValueError, KeyError, TypeError, sqlite3.Error) as exc:
            logging.exception("Could not complete the staged maintenance operation")
            with self.db() as db:
                system_event(db, "system", "maintenance_failed", exc, "error")
                if isinstance(operation, dict) and operation.get("action") == "restore":
                    system_event(db, "system", "backup_restore_failed", operation.get("token"), "error")
        finally:
            self.pending_maintenance.unlink(missing_ok=True)
            for preview in self.maintenance.glob("preview-*.sqlite3"):
                preview.unlink(missing_ok=True)

    def update_dependency(self):
        try:
            selected = dependencies.install_latest(self.data, collector.YT_DLP_VERSION)
            with self.db() as db:
                system_event(db, "dependency", "dependency_staged" if selected else "dependency_current", selected)
        except Exception as exc:
            logging.exception("yt-dlp update failed")
            with self.db() as db:
                system_event(db, "dependency", "dependency_failed", getattr(exc, "stderr", None) or exc, "error")
        finally:
            self.dependency_lock.release()

    def dependency_status(self):
        selected, problem = None, collector.DEPENDENCY_STARTUP_ERROR
        try:
            selected = dependencies.installed(self.data)
        except (OSError, ValueError):
            problem = "dependency_load_failed"
        pending = selected if selected and dependencies.order(selected) > dependencies.order(collector.YT_DLP_VERSION) else None
        return {"active": collector.YT_DLP_VERSION, "bundled": dependencies.BUNDLED,
                "pending": pending, "problem": problem,
                "updating": self.dependency_lock.locked(),
                "can_restart": os.environ.get("GRIDTUBE_RESTART_IN_DOCKER") == "1"}

    def channel(self, db, channel_id):
        if channel_id is None or channel_id == "":
            return None
        if not isinstance(channel_id, str) or not re.fullmatch(r"[a-f0-9]{10}", channel_id):
            raise ValueError("invalid_channel")
        row = db.execute("SELECT * FROM channel WHERE id=?", (channel_id,)).fetchone()
        if row is None:
            abort(404)
        return row

    def effective(self, db, channel):
        prefs = {**self.defaults(db), **(json.loads(channel["overrides"]) if channel else {})}
        if channel and channel["title_filter"]:
            prefs["title_filter"] = channel["title_filter"]
        return prefs

    def next_ordinal(self, db, table):
        """Until something in the sidebar is dragged, a table stays name-sorted and a new entry joins at 0, like
        the rest; once anything has been moved, a new one instead joins at the end of that arrangement."""
        arranged = db.execute(f"SELECT 1 FROM {table} WHERE ordinal<>0 LIMIT 1").fetchone()
        if not arranged:
            return 0
        return db.execute(f"SELECT COALESCE(MAX(ordinal),-1)+1 FROM {table}").fetchone()[0]

    def create_channel(self, db, name, source=None, overrides=None, auto=False, title_filter=""):
        channel_id = uuid.uuid4().hex[:10]
        folder = f"{collector.safe_name(name)} [{channel_id}]"
        db.execute("INSERT INTO channel (id,name,folder,source,overrides,auto,title_filter,ordinal) VALUES (?,?,?,?,?,?,?,?)",
                   (channel_id, name, folder, source, encode(overrides or {}), int(auto), title_filter, self.next_ordinal(db, "channel")))
        if source:
            # Playlists downloaded by link from this channel become its own as soon as it exists in the app.
            self.adopt_owned_playlists(db, source)
        return self.channel(db, channel_id)

    def enqueue(self, db, entry, channel, prefs, capture_overrides=None, automatic=False, defer_kind=False):
        if not defer_kind:
            collector.require_capture_allowed(entry["kind"], prefs,
                                             entry["duration"] if "duration" in entry.keys() else None)
        rule = prefs.get("title_filter")
        if (rule and entry["title"] not in {entry["url"], entry["id"]}
                and collector.title_key(rule) not in collector.title_key(entry["title"])):
            return 0
        cursor = db.execute(
            """INSERT INTO video (id,url,title,channel_id,kind,prefs,capture_overrides,metadata,state,created,unopened_auto)
               VALUES (?,?,?,?,?,?,?,?,'queued',?,?) ON CONFLICT(id) DO NOTHING""",
            (entry["id"], entry["url"], entry["title"], channel["id"] if channel else None,
             entry["kind"], encode(prefs), encode(capture_overrides or {}),
             encode({"duration": entry["duration"]}) if "duration" in entry.keys() else None,
             timestamp(), int(automatic)))
        return cursor.rowcount

    def backfill_download_titles(self):
        with self.db() as db:
            pending = db.execute("""SELECT id FROM video WHERE state IN ('queued','running','failed')
                AND title IN (url,id) ORDER BY created,rowid""").fetchall()
        for row in pending:
            self.titles.submit(self.lookup_download_title, row["id"])

    def lookup_download_title(self, video_id):
        with self.db() as db:
            unresolved = db.execute("""SELECT 1 FROM video WHERE id=? AND state IN ('queued','running','failed')
                AND title IN (url,id)""", (video_id,)).fetchone()
        if unresolved and (title := collector.read_video_title(video_id)):
            self.remember_download_title(video_id, title)

    def remember_download_title(self, video_id, title):
        with self.db() as db:
            db.execute("""UPDATE video SET title=? WHERE id=? AND state IN ('queued','running','failed')
                AND title IN (url,id)""", (title, video_id))

    def scan_source(self, source):
        try:
            found_tab = False
            batch = []
            scanned_ids = []
            entries = collector.channel_entries(source, profile=lambda profile: self.save_profile(source, profile))
            for ordinal, (name, entry) in enumerate(entries):
                if entry is None:
                    found_tab = True
                    with self.db() as db:
                        db.execute("UPDATE scan SET name=? WHERE source=?", (name, source))
                else:
                    scanned_ids.append((entry["id"],))
                    batch.append((source, entry["id"], entry["title"], entry["kind"],
                                  entry["duration"], entry["url"], ordinal))
                    if len(batch) >= 25:
                        self.write_entries(batch)
                        batch.clear()
            if batch:
                self.write_entries(batch)
            with self.db() as db:
                if found_tab:
                    db.execute("CREATE TEMP TABLE scanned (id TEXT PRIMARY KEY)")
                    db.executemany("INSERT OR IGNORE INTO scanned VALUES (?)", scanned_ids)
                    db.execute("""DELETE FROM entry WHERE source=? AND id NOT IN (SELECT id FROM scanned)
                        AND NOT EXISTS (SELECT 1 FROM playlist_entry p WHERE p.source=entry.source AND p.video_id=entry.id)""",
                               (source,))
                db.execute("UPDATE scan SET state=?, error=? WHERE source=?",
                           ("ready" if found_tab else "error", None if found_tab else "empty_catalog", source))
        except Exception as exc:
            logging.exception("Catalog scan failed")
            with self.db() as db:
                db.execute("UPDATE scan SET state='error', error=? WHERE source=?", (str(exc)[-400:], source))
                system_event(db, "catalog", "catalog_failed", exc, "error")

    def discover_playlists(self, source, rescan=False):
        try:
            entries = list({key: (key, title, cover) for key, title, cover in collector.channel_playlists(source)}.values())
            with self.db() as db:
                db.executemany("""INSERT INTO source_playlist (source,id,title,ordinal,cover)
                    VALUES (?,?,?,?,?) ON CONFLICT(source,id) DO UPDATE SET
                    title=excluded.title,ordinal=excluded.ordinal,cover=excluded.cover""",
                    [(source, key, title, index, cover) for index, (key, title, cover) in enumerate(entries)])
                listed = [key for key, _, _ in entries]
                adopted = self.adopt_loose_playlists(db, source, listed)
                marks = ",".join("?" for _ in listed)
                gone = f" AND playlist_id NOT IN ({marks})" if listed else ""
                db.execute(f"DELETE FROM playlist_entry WHERE source=?{gone}", (source, *listed))
                db.execute(f"DELETE FROM source_playlist WHERE source=?{gone.replace('playlist_id', 'id')}", (source, *listed))
                states = "('idle','error','ready')" if rescan else "('idle')"
                pending = [row["id"] for row in db.execute(
                    f"SELECT id FROM source_playlist WHERE source=? AND state IN {states} ORDER BY ordinal LIMIT ?",
                    (source, PLAYLIST_AUTO_SCAN))]
                db.executemany("UPDATE source_playlist SET state='loading',error=NULL WHERE source=? AND id=?",
                               [(source, key) for key in pending])
                db.execute("UPDATE scan SET playlists_state='ready' WHERE source=?", (source,))
            for playlist_id, name in adopted:
                self.remove_playlist_file(playlist_id, name)
            if adopted:
                self.changed.set()
            for key in pending:
                self.playlist_worker.submit(self.scan_playlist, source, key)
        except Exception as exc:
            logging.exception("Playlist listing failed")
            with self.db() as db:
                db.execute("UPDATE scan SET playlists_state='error' WHERE source=?", (source,))
                system_event(db, "catalog", "catalog_failed", exc, "error")

    def scan_playlist(self, source, playlist):
        try:
            items = list(collector.playlist_videos(playlist))
            with self.db() as db:
                previous = {row["video_id"] for row in db.execute(
                    "SELECT video_id FROM playlist_entry WHERE source=? AND playlist_id=?", (source, playlist))}
                db.execute("DELETE FROM playlist_entry WHERE source=? AND playlist_id=?", (source, playlist))
                db.executemany("""INSERT INTO entry (source,id,title,kind,duration,url,ordinal)
                      VALUES (?,?,?,?,?,?,?) ON CONFLICT(source,id) DO NOTHING""",
                    [(source, item["id"], item["title"], item["kind"], item["duration"], item["url"], 1000000 + index)
                     for index,item in enumerate(items)])
                db.executemany("INSERT OR IGNORE INTO playlist_entry VALUES (?,?,?,?)",
                               [(source, playlist, item["id"], index) for index,item in enumerate(items)])
                db.execute("UPDATE source_playlist SET state='ready',error=NULL WHERE source=? AND id=?", (source, playlist))
                pinned = db.execute("SELECT playlist_id FROM playlist_link WHERE source=? AND youtube_id=?",
                                    (source, playlist)).fetchone()
                # Only videos new to the YouTube playlist join the pinned copy, so manual removals stick.
                added = [(pinned["playlist_id"], item["id"]) for item in items if item["id"] not in previous] if pinned else []
                db.executemany("INSERT OR IGNORE INTO playlist_item SELECT ?,id FROM video WHERE id=?", added)
            if added:
                self.refresh_playlist_files([pinned["playlist_id"]])
        except Exception as exc:
            logging.exception("Playlist scan failed")
            with self.db() as db:
                db.execute("UPDATE source_playlist SET state='error',error=? WHERE source=? AND id=?",
                           (str(exc)[-400:], source, playlist))
                system_event(db, "catalog", "catalog_failed", exc, "error")

    def youtube_playlists(self, channel_id):
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            channel = self.channel(db, channel_id)
            if not channel["source"]:
                raise ValueError("channel_without_source")
            source = channel["source"]
            db.execute("INSERT OR IGNORE INTO scan (source,name,state) VALUES (?,?,'stale')", (source, channel["name"]))
            state = db.execute("SELECT playlists_state FROM scan WHERE source=?", (source,)).fetchone()["playlists_state"]
            discover = state == "idle"
            if discover:
                db.execute("UPDATE scan SET playlists_state='loading' WHERE source=?", (source,))
                state = "loading"
            rows = db.execute("""SELECT s.id,s.title,s.cover,s.state,l.playlist_id AS pinned,
                    (SELECT count(*) FROM playlist_entry e WHERE e.source=s.source AND e.playlist_id=s.id) AS total,
                    (SELECT count(*) FROM playlist_entry e JOIN video v ON v.id=e.video_id
                     WHERE e.source=s.source AND e.playlist_id=s.id AND v.state='ready') AS saved,
                    (SELECT v.id FROM playlist_entry e JOIN video v ON v.id=e.video_id
                     WHERE e.source=s.source AND e.playlist_id=s.id AND v.state='ready' ORDER BY e.ordinal LIMIT 1) AS first_saved
                FROM source_playlist s LEFT JOIN playlist_link l ON l.source=s.source AND l.youtube_id=s.id
                WHERE s.source=? ORDER BY s.ordinal,s.id""", (source,)).fetchall()
            playlists = []
            for row in rows:
                item = dict(row)
                cover = db.execute("SELECT metadata FROM video WHERE id=? AND state='ready'",
                                   (row["cover"] or row["first_saved"] or "",)).fetchone()
                thumbnail = json.loads(cover["metadata"]).get("thumbnail") if cover else None
                item["thumbnail"] = (f"/media/{row['cover'] or row['first_saved']}/{quote(thumbnail)}" if thumbnail
                                     else f"https://i.ytimg.com/vi/{row['cover']}/hqdefault.jpg" if row["cover"] else None)
                item["counted"] = row["state"] == "ready"
                item.pop("first_saved")
                playlists.append(item)
        if discover:
            # Submit after the commit so the worker never waits on this transaction.
            self.playlist_worker.submit(self.discover_playlists, source)
            return self.youtube_playlists(channel_id)
        return {"source": source, "state": state, "playlists": playlists}

    def youtube_playlist_row(self, db, channel_id, youtube_id):
        channel = self.channel(db, channel_id)
        if not channel["source"] or not isinstance(youtube_id, str) or not collector.PLAYLIST_ID.fullmatch(youtube_id):
            abort(404)
        row = db.execute("SELECT * FROM source_playlist WHERE source=? AND id=?", (channel["source"], youtube_id)).fetchone()
        if not row:
            abort(404)
        return channel, row

    def read_loose_playlist(self, playlist_id, fresh=False):
        """A standalone YouTube playlist, kept for a few minutes so checking and downloading read it once."""
        cached = self.loose_playlists.get(playlist_id)
        if cached and not fresh and cached[0] > timestamp():
            return cached[1]
        listing = collector.read_playlist(playlist_id)
        if len(self.loose_playlists) >= 50:
            self.loose_playlists.clear()
        self.loose_playlists[playlist_id] = (timestamp() + 600, listing)
        return listing

    def loose_playlist_states(self, db, videos):
        ids = [video["id"] for video in videos]
        states = {}
        for start in range(0, len(ids), 900):
            chunk = ids[start:start + 900]
            states.update((row["id"], row["state"]) for row in db.execute(
                f"SELECT id,state FROM video WHERE id IN ({','.join('?' * len(chunk))})", chunk))
        names = {"ready": "ready", "queued": "queued", "running": "queued", "cancelling": "queued", "removed": "removed"}
        return {video["id"]: names.get(states.get(video["id"]), "missing") for video in videos}

    def download_loose_playlist(self, playlist_id, channel_id, overrides, fallback=None):
        """Mirror a YouTube playlist as a GridTube playlist; only videos not in the library yet are downloaded."""
        listing = self.read_loose_playlist(playlist_id)
        source = LOOSE_PLAYLIST_SOURCE + playlist_id
        counts = {"queued": 0, "present": 0, "removed": 0, "blocked": 0}
        with self.files_lock:
            with self.db() as db:
                db.execute("BEGIN IMMEDIATE")
                channel = self.channel(db, channel_id)
                prefs = {**self.effective(db, channel), **overrides}
                target, linked = self.mirror_playlist(db, source, playlist_id, listing["title"], listing["videos"],
                                                      channel, prefs, overrides, counts)
                # Remember whose playlist it is; once that channel is in the app, the playlist becomes its own.
                listed = db.execute("SELECT source FROM source_playlist WHERE id=? ORDER BY rowid LIMIT 1",
                                    (playlist_id,)).fetchone()
                owner = listing.get("channel_url") or (listed["source"] if listed else None)
                if owner and db.execute("SELECT 1 FROM playlist_link WHERE playlist_id=? AND source=?",
                                        (target, source)).fetchone():
                    db.execute("INSERT OR REPLACE INTO playlist_owner VALUES (?,?)", (target, owner))
                    self.adopt_owned_playlists(db, owner)
                    if listed:
                        self.adopt_loose_playlists(db, listed["source"], [playlist_id])
                if fallback:
                    self.set_resolution_fallback(db, counts.get("queued_ids", []), fallback)
                name = db.execute("SELECT name FROM playlist WHERE id=?", (target,)).fetchone()["name"]
            self.refresh_playlist_files([target])
        self.changed.set()
        counts.pop("queued_ids", None)
        return {"playlist": {"id": target, "name": name}, "created": not linked, "total": len(listing["videos"]), **counts}

    def mirror_playlist(self, db, source, key, title, videos, channel, prefs, overrides, counts):
        """Link a GridTube playlist to a list of videos and queue the ones the library does not have yet."""
        linked = db.execute("SELECT playlist_id FROM playlist_link WHERE source=? AND youtube_id=?", (source, key)).fetchone()
        if not linked and source.startswith(LOOSE_PLAYLIST_SOURCE):
            # The same YouTube playlist pinned from a channel: download into it instead of making a second one.
            linked = db.execute("""SELECT playlist_id FROM playlist_link WHERE youtube_id=? AND source NOT LIKE ?
                ORDER BY rowid LIMIT 1""", (key, LOOSE_PLAYLIST_SOURCE + "%")).fetchone()
        if linked:
            target = linked["playlist_id"]
        else:
            target = uuid.uuid4().hex[:10]
            db.execute("INSERT INTO playlist(id,name,description,tags,ordinal) VALUES (?,?,'','[]',?)",
                       (target, label(title[:100]), self.next_ordinal(db, "playlist")))
            db.execute("INSERT INTO playlist_link VALUES (?,?,?)", (target, source, key))
        # New captures join the playlist through the playlist_link trigger as soon as they are added.
        db.execute("DELETE FROM playlist_entry WHERE source=? AND playlist_id=?", (source, key))
        db.executemany("INSERT OR IGNORE INTO playlist_entry VALUES (?,?,?,?)",
                       [(source, key, video["id"], index) for index, video in enumerate(videos)])
        db.execute("""INSERT OR IGNORE INTO playlist_item SELECT ?,v.id FROM playlist_entry e
            JOIN video v ON v.id=e.video_id WHERE e.source=? AND e.playlist_id=?""", (target, source, key))
        self.queue_listed(db, videos, channel, prefs, overrides, counts)
        return target, bool(linked)

    def queue_listed(self, db, videos, channel, prefs, overrides, counts):
        states = self.loose_playlist_states(db, videos)
        for video in videos:
            state = states[video["id"]]
            if state in {"ready", "queued"}:
                counts["present"] += 1
                continue
            if state == "removed":
                counts["removed"] += 1
                continue
            try:
                if video["kind"] in {"shorts", "streams"}:
                    collector.require_content_allowed(video["kind"], prefs)
                added = self.enqueue(db, video, channel, prefs, overrides, defer_kind=video["kind"] == "videos")
            except ValueError:
                counts["blocked"] += 1
                continue
            if added:
                counts["queued"] += 1
                counts.setdefault("queued_ids", []).append(video["id"])
                continue
            requeued = db.execute("""UPDATE video SET state='queued',percent=0,error=NULL,
                progress_phase=NULL,progress_estimated=0,channel_id=?,prefs=?,capture_overrides=?
                WHERE id=? AND state='failed'""", (channel["id"] if channel else None, encode(prefs),
                                                  encode(overrides), video["id"])).rowcount
            counts["queued"] += requeued
            if requeued:
                counts.setdefault("queued_ids", []).append(video["id"])

    def preview_takeout(self, files):
        export = youtube_takeout.read_export(files)
        with self.db() as db:
            sources = {row["source"] for row in db.execute("SELECT source FROM channel WHERE source IS NOT NULL")}
            listed = {video for playlist in export["playlists"] for video in playlist["videos"]} | set(export["history"])
            states = self.loose_playlist_states(db, [{"id": video} for video in listed])
        present = {video for video, state in states.items() if state in {"ready", "queued"}}
        token = uuid.uuid4().hex
        now = timestamp()
        with self.takeout_lock:
            self.takeout_previews = {key: value for key, value in self.takeout_previews.items() if value[0] > now}
            while len(self.takeout_previews) >= 5:
                self.takeout_previews.pop(next(iter(self.takeout_previews)))
            self.takeout_previews[token] = (now + 1800, export)
        return {"token": token,
                "subscriptions": {"total": len(export["subscriptions"]),
                                  "new": sum(TAKEOUT_CHANNEL + item["id"] not in sources for item in export["subscriptions"])},
                "playlists": [{"key": item["key"], "title": item["title"], "total": len(item["videos"]),
                               "present": sum(video in present for video in item["videos"])} for item in export["playlists"]],
                "history": {"total": len(export["history"]), "present": sum(video in present for video in export["history"])}}

    def import_takeout(self, token, options):
        # Taking the preview out first keeps a double click from importing the same export twice.
        with self.takeout_lock:
            entry = self.takeout_previews.pop(token, None) if isinstance(token, str) else None
        if entry is None or entry[0] <= timestamp():
            raise ValueError("takeout_preview_missing")
        try:
            return self.apply_takeout(entry[1], options)
        except BaseException:
            with self.takeout_lock:
                self.takeout_previews.setdefault(token, entry)
            raise

    def apply_takeout(self, export, options):
        chosen = set(options["playlists"])
        counts = {"channels": 0, "playlists": 0, "watched": 0, "queued": 0, "present": 0, "removed": 0, "blocked": 0}
        targets = []
        with self.files_lock:
            with self.db() as db:
                db.execute("BEGIN IMMEDIATE")
                if options["channels"]:
                    sources = {row["source"] for row in db.execute("SELECT source FROM channel WHERE source IS NOT NULL")}
                    for item in export["subscriptions"]:
                        source = TAKEOUT_CHANNEL + item["id"]
                        if source not in sources:
                            self.create_channel(db, label(item["title"] or item["id"]), source, {}, options["auto"])
                            sources.add(source)
                            counts["channels"] += 1
                prefs = self.effective(db, None)
                for playlist in export["playlists"]:
                    if playlist["key"] in chosen:
                        videos = [takeout_entry(video) for video in playlist["videos"]]
                        target, _ = self.mirror_playlist(db, LOOSE_PLAYLIST_SOURCE + playlist["key"], playlist["key"],
                                                         playlist["title"], videos, None, prefs, {}, counts)
                        targets.append(target)
                        counts["playlists"] += 1
                history = [takeout_entry(video) for video in export["history"]]
                if options["history_download"]:
                    self.queue_listed(db, history, None, prefs, {}, counts)
                if options["history_watched"]:
                    ids = [video["id"] for video in history]
                    for start in range(0, len(ids), 900):
                        chunk = ids[start:start + 900]
                        counts["watched"] += db.execute(f"""UPDATE video SET watched=1,unopened_auto=0
                            WHERE watched=0 AND id IN ({','.join('?' * len(chunk))})""", chunk).rowcount
            if targets:
                self.refresh_playlist_files(targets)
        self.changed.set()
        return counts

    def pin_youtube_playlist(self, channel_id, youtube_id):
        with self.files_lock:
            with self.db() as db:
                db.execute("BEGIN IMMEDIATE")
                channel, row = self.youtube_playlist_row(db, channel_id, youtube_id)
                linked = db.execute("SELECT playlist_id FROM playlist_link WHERE source=? AND youtube_id=?",
                                    (channel["source"], youtube_id)).fetchone()
                if linked:
                    return linked["playlist_id"]
                # Already downloaded by its link: that playlist becomes the channel's instead of a second copy.
                loose = db.execute("SELECT playlist_id FROM playlist_link WHERE source=? AND youtube_id=?",
                                   (LOOSE_PLAYLIST_SOURCE + youtube_id, youtube_id)).fetchone()
                if loose:
                    playlist_id = loose["playlist_id"]
                    self.adopt_loose_playlists(db, channel["source"], [youtube_id])
                else:
                    playlist_id = uuid.uuid4().hex[:10]
                    db.execute("INSERT INTO playlist(id,name,description,tags,ordinal) VALUES (?,?,'','[]',?)",
                               (playlist_id, label(row["title"]), self.next_ordinal(db, "playlist")))
                    db.execute("INSERT INTO playlist_link VALUES (?,?,?)", (playlist_id, channel["source"], youtube_id))
                db.execute("""INSERT OR IGNORE INTO playlist_item SELECT ?,v.id FROM playlist_entry e
                    JOIN video v ON v.id=e.video_id WHERE e.source=? AND e.playlist_id=?""",
                           (playlist_id, channel["source"], youtube_id))
            self.refresh_playlist_files([playlist_id])
        return playlist_id

    def unpin_youtube_playlist(self, channel_id, youtube_id):
        with self.files_lock:
            with self.db() as db:
                channel, _ = self.youtube_playlist_row(db, channel_id, youtube_id)
                linked = db.execute("""SELECT p.id,p.name FROM playlist_link l JOIN playlist p ON p.id=l.playlist_id
                    WHERE l.source=? AND l.youtube_id=?""", (channel["source"], youtube_id)).fetchone()
                if not linked:
                    return
                db.execute("DELETE FROM playlist WHERE id=?", (linked["id"],))
            self.remove_playlist_file(linked["id"], linked["name"])

    def remove_playlist_file(self, playlist_id, name):
        """Remove the .m3u8 written for a playlist that no longer exists; the videos it pointed to stay."""
        folder = self.playlist_directory / f"{collector.safe_name(name)} [{playlist_id}]"
        if folder.resolve() == folder:
            (folder / "playlist.m3u8").unlink(missing_ok=True)
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()

    def delete_playlist_only(self, playlist_id):
        """Delete a playlist and keep every video in the library."""
        with self.files_lock:
            with self.db() as db:
                row = db.execute("SELECT id,name FROM playlist WHERE id=?", (playlist_id,)).fetchone()
                if row is None:
                    abort(404)
                db.execute("DELETE FROM playlist WHERE id=?", (playlist_id,))
                system_event(db, "library", "playlist_deleted", row["name"])
            self.remove_playlist_file(row["id"], row["name"])
        self.changed.set()

    def reorder_sidebar(self, db, table, item_id, before, after):
        """Move a channel or a playlist to a new place in the sidebar; everyone keeps a position (0..n-1)."""
        rows = [row["id"] for row in db.execute(f"SELECT id FROM {table} ORDER BY ordinal,name COLLATE NOCASE")]
        if item_id not in rows:
            abort(404)
        rows.remove(item_id)
        reference = before or after
        if reference not in rows:
            abort(404)
        rows.insert(rows.index(reference) + (0 if before else 1), item_id)
        db.executemany(f"UPDATE {table} SET ordinal=? WHERE id=?", list(enumerate(rows)))

    def adopt_owned_playlists(self, db, source=None):
        """Playlists downloaded by link whose owner channel exists in the app become that channel's."""
        rows = db.execute(f"""SELECT o.source,l.youtube_id FROM playlist_owner o
            JOIN playlist_link l ON l.playlist_id=o.playlist_id AND l.source=? || l.youtube_id
            WHERE EXISTS (SELECT 1 FROM channel c WHERE c.source=o.source){' AND o.source=?' if source else ''}""",
                          (LOOSE_PLAYLIST_SOURCE, *([source] if source else []))).fetchall()
        removed = []
        for row in rows:
            removed += self.adopt_loose_playlists(db, row["source"], [row["youtube_id"]])
        return removed

    def adopt_listed_loose_playlists(self):
        """Join playlists downloaded by link to the channel that lists them, merging any copy pinned from it."""
        try:
            with self.files_lock:
                with self.db() as db:
                    db.execute("BEGIN IMMEDIATE")
                    removed = self.adopt_owned_playlists(db)
                    for row in db.execute("""SELECT s.source,s.id FROM source_playlist s JOIN playlist_link l
                            ON l.source=? || s.id AND l.youtube_id=s.id""", (LOOSE_PLAYLIST_SOURCE,)).fetchall():
                        removed += self.adopt_loose_playlists(db, row["source"], [row["id"]])
                for playlist_id, name in removed:
                    self.remove_playlist_file(playlist_id, name)
        except (sqlite3.Error, OSError):
            logging.exception("Could not join playlists downloaded by link to their channels")

    def adopt_loose_playlists(self, db, source, youtube_ids):
        """A playlist first downloaded by its link becomes the channel's own once the channel lists it, so it is not
        shown twice. When both already exist, the videos and the place of the one downloaded by link are kept, and
        the duplicate pinned from the channel is removed (its videos stay in the library). Returns removed playlists."""
        removed = []
        for youtube_id in youtube_ids:
            loose = db.execute("SELECT playlist_id FROM playlist_link WHERE source=? AND youtube_id=?",
                               (LOOSE_PLAYLIST_SOURCE + youtube_id, youtube_id)).fetchone()
            if loose is None:
                continue
            keep = loose["playlist_id"]
            pinned = db.execute("""SELECT p.id,p.name FROM playlist_link l JOIN playlist p ON p.id=l.playlist_id
                WHERE l.source=? AND l.youtube_id=?""", (source, youtube_id)).fetchone()
            if pinned:
                db.execute("INSERT OR IGNORE INTO playlist_item SELECT ?,video_id FROM playlist_item WHERE playlist_id=?",
                           (keep, pinned["id"]))
                db.execute("DELETE FROM playlist WHERE id=?", (pinned["id"],))
                removed.append((pinned["id"], pinned["name"]))
            db.execute("""INSERT OR IGNORE INTO playlist_entry SELECT ?,playlist_id,video_id,ordinal FROM playlist_entry
                WHERE source=? AND playlist_id=?""", (source, LOOSE_PLAYLIST_SOURCE + youtube_id, youtube_id))
            db.execute("UPDATE playlist_link SET source=? WHERE playlist_id=?", (source, keep))
        return removed

    def save_profile(self, source, profile, locale="pt-BR"):
        locale = collector.profile_locale(locale)
        key = hashlib.sha256(source.encode()).hexdigest()
        directory = self.branding / key
        directory.mkdir(parents=True, exist_ok=True)
        with self.db() as db:
            old = db.execute("SELECT profile FROM channel_profile WHERE source=?", (source,)).fetchone()
        previous = json.loads(old["profile"]) if old else {}
        profile = dict(profile)
        updated_images = {}
        for name in ("avatar", "banner"):
            remote = profile.get(name)
            cached = previous.get(name)
            if (remote and previous.get("image_sources", {}).get(name) == remote and cached
                    and self.playlist_asset(directory, cached).is_file()):
                profile[name] = cached
                continue
            try:
                filename = collector.save_channel_image(remote, directory, name) if remote else None
            except Exception:
                logging.warning("Could not cache channel %s for %s", name, source)
                filename = None
            if filename:
                updated_images[name] = remote
            profile[name] = filename or cached
        with self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            old = db.execute("SELECT profile FROM channel_profile WHERE source=?", (source,)).fetchone()
            latest = json.loads(old["profile"]) if old else {}
            variants = latest.get("localizations", {})
            text = {name: profile.get(name) for name in ("name", "description", "handle", "channel_id")}
            if not text["description"] and variants.get(locale, {}).get("description"):
                text["description"] = variants[locale]["description"]
            variants[locale] = text
            common = {**latest, **profile} if locale == "pt-BR" or not latest else latest
            for name in ("avatar", "banner"):
                common[name] = profile.get(name) or latest.get(name)
            common["localizations"] = variants
            common["image_sources"] = {**latest.get("image_sources", {}), **updated_images}
            db.execute("""INSERT INTO channel_profile VALUES (?,?,?) ON CONFLICT(source) DO UPDATE
                          SET profile=excluded.profile, asset_key=excluded.asset_key""",
                       (source, encode(common), key))

    def refresh_profile(self, source, locale="pt-BR"):
        try:
            self.save_profile(source, collector.fetch_channel_profile(source, locale), locale)
        except Exception:
            logging.warning("Could not refresh channel profile for %s", source, exc_info=True)

    def schedule_profile(self, source, locale, force=False):
        locale = collector.profile_locale(locale)
        key = (source, locale)
        with self.profile_lock:
            if key in self.profile_fetching or (not force and self.profile_attempts.get(key, 0) > time.monotonic()):
                return False
            self.profile_attempts[key] = time.monotonic() + 600
            self.profile_fetching.add(key)

        def fetch():
            try:
                self.refresh_profile(source, locale)
            finally:
                with self.profile_lock:
                    self.profile_fetching.discard(key)

        self.catalog.submit(fetch)
        return True

    def backfill_profiles(self):
        with self.db() as db:
            missing = db.execute("""SELECT DISTINCT c.source FROM channel c
                LEFT JOIN channel_profile p ON c.source=p.source WHERE c.source IS NOT NULL AND p.source IS NULL""").fetchall()
        for row in missing:
            self.catalog.submit(self.refresh_profile, row["source"])

    def schedule_video_origin(self, video_id):
        now = time.monotonic()
        with self.origin_lock:
            if self.origin_attempts.get(video_id, 0) > now:
                return
            self.origin_attempts[video_id] = now + 600
        self.origins.submit(self.hydrate_video_origin, video_id)

    def backfill_video_origins(self):
        with self.db() as db:
            pending = db.execute("""SELECT v.id FROM video v LEFT JOIN channel_profile p
                ON p.source=json_extract(v.metadata,'$.source_channel_url')
                WHERE v.state='ready' AND (json_extract(v.metadata,'$.thumbnail_source') IS NOT 'youtube'
                    OR json_extract(v.metadata,'$.audio_label_source') IS NULL
                    OR json_extract(v.metadata,'$.source_channel_url') IS NULL OR p.source IS NULL)
                ORDER BY v.created DESC LIMIT 40""").fetchall()
        for row in pending:
            self.schedule_video_origin(row["id"])

    def hydrate_video_origin(self, video_id):
        try:
            self.update_video_thumbnail(video_id)
            with self.files_lock, self.db() as db:
                row = self.ready_video(db, video_id)
                metadata = json.loads(row["metadata"])
                if "audio_label_source" not in metadata:
                    prefs = json.loads(row["prefs"])
                    reported = metadata.get("audio")
                    preference = prefs.get("audio", "original")
                    preferred = preference != "original" and bool(collector.language_score(reported, preference))
                    path = self.library / row["folder"] / metadata["filename"]
                    metadata.update(collector.audio_label(path, reported, preferred))
                    self.save_video_metadata(db, row, metadata)
                url = row["url"]
            source = metadata.get("source_channel_url")
            if not source:
                remote = collector.video_metadata(collector.read_video(url))
                source = remote["source_channel_url"]
                if source:
                    with self.files_lock, self.db() as db:
                        row = self.ready_video(db, video_id)
                        current = json.loads(row["metadata"])
                        for field in ("source_channel", "source_channel_id", "source_channel_url"):
                            if remote[field]:
                                current[field] = remote[field]
                        self.save_video_metadata(db, row, current)
            if source:
                with self.db() as db:
                    cached = db.execute("SELECT 1 FROM channel_profile WHERE source=?", (source,)).fetchone()
                if cached is None:
                    self.refresh_profile(source)
        except Exception:
            logging.warning("Could not refresh saved video identity for %s", video_id, exc_info=True)

    def update_video_thumbnail(self, video_id):
        with self.db() as db:
            row = self.ready_video(db, video_id)
            if json.loads(row["metadata"]).get("thumbnail_source") == "youtube":
                return
        with tempfile.TemporaryDirectory(prefix="thumbnail-", dir=self.work) as temp:
            name = collector.save_video_thumbnail(video_id, Path(temp))
            if not name:
                return
            with self.files_lock:
                if self.exporting[video_id]:
                    return
                with self.db() as db:
                    row = self.ready_video(db, video_id)
                    metadata = json.loads(row["metadata"])
                    bundle = self.video_bundle(row)
                    previous = metadata.get("thumbnail")
                    (Path(temp) / name).replace(self.playlist_asset(bundle, name))
                    metadata.update(thumbnail=name, thumbnail_source="youtube")
                    self.save_video_metadata(db, row, metadata)
                if previous and previous != name and previous.endswith("-thumb.jpg"):
                    self.playlist_asset(bundle, previous).unlink(missing_ok=True)

    def ready_video(self, db, video_id):
        row = db.execute("SELECT * FROM video WHERE id=? AND state='ready'", (video_id,)).fetchone()
        if row is None:
            abort(404)
        return row

    def save_video_metadata(self, db, row, metadata):
        bundle = self.library / row["folder"]
        previous = self.manifest_snapshot(bundle)
        snapshots = getattr(db, "manifest_snapshots", None)
        if snapshots is not None:
            snapshots.setdefault(bundle, previous)
        collector.write_manifest(bundle, metadata)
        try:
            db.execute("UPDATE video SET metadata=?,title=?,kind=? WHERE id=?",
                       (encode(metadata), metadata["title"], metadata.get("kind")
                        if metadata.get("kind") in {"shorts", "streams"} else row["kind"], row["id"]))
        except Exception:
            try:
                self.restore_manifest_snapshot(bundle, previous)
            except OSError:
                logging.exception("Could not restore the previous video manifest")
            raise

    @staticmethod
    def manifest_snapshot(bundle):
        try:
            return (bundle / "video.json").read_bytes()
        except FileNotFoundError:
            return None

    @staticmethod
    def restore_manifest_snapshot(bundle, previous):
        manifest = bundle / "video.json"
        if previous is None:
            manifest.unlink(missing_ok=True)
            return
        with tempfile.NamedTemporaryFile(dir=bundle, prefix="restore-manifest-", delete=False) as temp:
            staged = Path(temp.name)
            try:
                temp.write(previous)
                temp.close()
                staged.replace(manifest)
            finally:
                temp.close()
                staged.unlink(missing_ok=True)

    def queue_default_subtitles(self, db, row):
        prefs = json.loads(row["prefs"])
        wanted = prefs["subtitles"]
        for code in (["pt-BR", "en"] if wanted == "both" else [] if wanted == "none" else [wanted]):
            db.execute("""INSERT OR IGNORE INTO track_job (video_id,kind,code,allow_auto,exact,state)
                          VALUES (?,'subtitle',?,?,0,'queued')""", (row["id"], code, int(prefs["auto_subtitles"])))

    def fetch_queued_track(self, job):
        with self.db() as db:
            row = self.ready_video(db, job["video_id"])
        with tempfile.TemporaryDirectory(prefix="track-", dir=self.work) as temp:
            resolved, path = collector.fetch_track(row["url"], job["kind"], job["code"], Path(temp),
                                                   bool(job["allow_auto"]), bool(job["exact"]))
            with self.files_lock, self.db() as db:
                row = self.ready_video(db, job["video_id"])
                metadata = json.loads(row["metadata"])
                folder = self.library / row["folder"]
                filename = f"{Path(metadata['filename']).stem}.{resolved}{path.suffix}"
                path.replace(folder / filename)
                key = "audio_tracks" if job["kind"] == "audio" else "subtitles"
                metadata.setdefault(key, {})[resolved] = filename
                if job["kind"] == "subtitle":
                    metadata["subtitles_missing"] = False
                self.save_video_metadata(db, row, metadata)
                db.execute("UPDATE track_job SET state='ready',resolved=?,error=NULL,retry_at=0 WHERE rowid=?",
                           (resolved, job["job_id"]))

    def remove_track(self, video_id, kind, code, saved):
        with self.files_lock:
            if not saved:
                with self.db() as db:
                    return bool(db.execute("""DELETE FROM track_job WHERE video_id=? AND kind=?
                        AND code=? AND state='failed'""", (video_id, kind, code)).rowcount)
            if self.exporting[video_id]:
                raise ValueError("playlist_export_busy")
            if self.preparing_playback[video_id]:
                raise ValueError("playback_busy")
            with tempfile.TemporaryDirectory(prefix="delete-track-", dir=self.work) as temp:
                staged = Path(temp) / "track"
                manifest_changed = False
                try:
                    with self.db() as db:
                        db.execute("BEGIN IMMEDIATE")
                        row = self.ready_video(db, video_id)
                        metadata = json.loads(row["metadata"])
                        key = "audio_tracks" if kind == "audio" else "subtitles"
                        tracks = metadata.get(key, {})
                        filename = tracks.get(code)
                        if not filename:
                            return False
                        active = db.execute("""SELECT code,exact FROM track_job
                            WHERE video_id=? AND kind=? AND state='running'""", (video_id, kind))
                        if any(job["code"] == code or not job["exact"] and collector.language_score(code, job["code"])
                               for job in active):
                            raise ValueError("track_active")
                        bundle = self.video_bundle(row)
                        original_manifest = self.manifest_snapshot(bundle)
                        source = self.playlist_asset(bundle, filename)
                        if (filename in {metadata["filename"], metadata.get("thumbnail")}
                                or source.suffix != (".m4a" if kind == "audio" else ".vtt")):
                            raise ValueError("invalid_track")
                        if kind == "audio":
                            self.clear_video_cache(row, bundle)
                        try:
                            source.rename(staged)
                        except FileNotFoundError:
                            pass
                        aliases = [tag for tag, asset in tracks.items() if asset == filename]
                        for tag in aliases:
                            del tracks[tag]
                            db.execute("""DELETE FROM track_job WHERE video_id=? AND kind=?
                                AND (code=? OR resolved=?)""", (video_id, kind, tag, tag))
                        self.save_video_metadata(db, row, metadata)
                        manifest_changed = True
                except Exception:
                    if staged.exists():
                        staged.rename(source)
                    if manifest_changed:
                        self.restore_manifest_snapshot(bundle, original_manifest)
                    raise
            return True

    def playback_files(self, video_id, code):
        with self.db() as db:
            row = self.ready_video(db, video_id)
            metadata = json.loads(row["metadata"])
        audio = metadata.get("audio_tracks", {}).get(code)
        if not audio:
            abort(404)
        folder = self.video_bundle(row)
        base_path = self.playlist_asset(folder, metadata["filename"])
        audio_path = self.playlist_asset(folder, audio)
        if not base_path.is_file() or not audio_path.is_file():
            abort(404)
        variant = self.playback / f"{video_id}-{self.playback_cache_name(video_id, code, base_path, audio_path)}"
        return base_path, audio_path, variant

    def serve_playback(self, variant):
        info = variant.stat()
        now = time.time_ns()
        if now - info.st_atime_ns >= 60 * 10**9:
            os.utime(variant, ns=(now, info.st_mtime_ns))
        return send_from_directory(self.playback, variant.name, conditional=True)

    def playback_variant(self, video_id, code):
        with self.files_lock:
            _, _, variant = self.playback_files(video_id, code)
            if variant.is_file():
                return self.serve_playback(variant)
        with self.playback_lock:
            with self.files_lock:
                if self.pending_maintenance.exists():
                    raise ValueError("maintenance_pending")
                base_path, audio_path, variant = self.playback_files(video_id, code)
                if variant.is_file():
                    return self.serve_playback(variant)
                self.preparing_playback[video_id] += 1
            try:
                with tempfile.TemporaryDirectory(prefix="mux-", dir=self.playback) as temp:
                    staged = Path(temp) / variant.name
                    codec = "libopus" if base_path.suffix == ".webm" else "copy"
                    collector.mux_video(base_path, staged, code, audio_path, audio_codec=codec)
                    with self.files_lock:
                        staged.replace(variant)
                        self.prune_playback(variant)
                        return self.serve_playback(variant)
            finally:
                with self.files_lock:
                    self.preparing_playback[video_id] -= 1
                    if not self.preparing_playback[video_id]:
                        del self.preparing_playback[video_id]

    @staticmethod
    def playback_cache_name(video_id, code, base_path, audio_path):
        signature = f"{video_id}:{code}:{base_path.stat().st_mtime_ns}:{audio_path.stat().st_mtime_ns}"
        return hashlib.sha256(signature.encode()).hexdigest() + base_path.suffix

    def prune_playback(self, current):
        cached = []
        for path in self.playback.iterdir():
            if path.suffix in {".mp4", ".webm"}:
                try:
                    info = path.stat()
                except OSError:
                    continue
                cached.append((info.st_atime_ns, info.st_size, path))
        used = sum(size for _, size, _ in cached)
        for _, size, path in sorted(cached):
            if used <= self.playback_budget:
                break
            if path != current:
                try:
                    path.unlink(missing_ok=True)
                    used -= size
                except OSError:
                    logging.warning("Could not clear playback cache file %s", path.name)

    def write_entries(self, batch):
        with self.db() as db:
            db.executemany("""INSERT INTO entry VALUES (?,?,?,?,?,?,?) ON CONFLICT(source,id) DO UPDATE
                              SET title=excluded.title, kind=excluded.kind, duration=excluded.duration,
                              url=excluded.url, ordinal=excluded.ordinal""", batch)

    def sync_channels(self):
        with self.db() as db:
            channels = db.execute("SELECT * FROM channel WHERE auto=1 AND source IS NOT NULL AND next_sync<=?",
                                  (timestamp(),)).fetchall()
        for channel in channels:
            try:
                entries = [entry for _, entry in collector.channel_entries(channel["source"], limit=30) if entry]
                with self.files_lock, self.db() as db:
                    current = db.execute("SELECT * FROM channel WHERE id=?", (channel["id"],)).fetchone()
                    if not current or not current["auto"]:
                        continue
                    prefs = self.effective(db, current)
                    for entry in entries:
                        new = db.execute("INSERT OR IGNORE INTO seen VALUES (?,?)",
                                         (current["id"], entry["id"])).rowcount
                        if new and current["baseline"] and allowed(entry["kind"], prefs["shorts"], prefs["lives"]):
                            self.enqueue(db, entry, current, prefs, automatic=True)
                    if entries:
                        db.execute("UPDATE channel SET baseline=1 WHERE id=?", (current["id"],))
            except Exception as exc:
                logging.exception("Subscription check failed")
                with self.db() as db:
                    system_event(db, "catalog", "catalog_failed", exc, "error")
            finally:
                with self.db() as db:
                    db.execute("UPDATE channel SET next_sync=? WHERE id=?", (timestamp() + 900, channel["id"]))

    def sync_loop(self):
        while True:
            try:
                self.sync_channels()
            except Exception:
                logging.exception("Subscription loop failed")
            try:
                self.expire_badges()
                if timestamp() >= self.next_retention_check:
                    self.expire_videos()
            except Exception:
                logging.exception("Retention check failed")
            time.sleep(20)

    @staticmethod
    def downloaded_at(row, meta=None):
        meta = meta if meta is not None else json.loads(row["metadata"] or "{}")
        value = meta.get("downloaded_at")
        return value if type(value) in (int, float) and value > 0 else row["created"]

    def expire_badges(self):
        with self.db() as db:
            days = self.defaults(db)["new_badge_days"]
            if not days:
                return
            cutoff = timestamp() - days * 86400
            db.execute(f"""UPDATE video SET unopened_auto=0 WHERE state='ready' AND unopened_auto=1
                AND {DOWNLOAD_DATE}<=?""", (cutoff,))

    def expire_videos(self):
        now = timestamp()
        self.next_retention_check = now + 600
        with self.db() as db:
            days = self.defaults(db)["auto_delete_days"]
            if not days:
                return 0
            expired = [row["id"] for row in db.execute(f"""SELECT id FROM video WHERE state='ready'
                AND {DOWNLOAD_DATE}<=? ORDER BY {DOWNLOAD_DATE},id LIMIT 100""", (now - days * 86400,))]
        removed = 0
        for video_id in expired:
            try:
                self.remove_video(video_id, True)
                removed += 1
            except HTTPException:
                continue
            except (ValueError, OSError) as exc:
                with self.db() as db:
                    system_event(db, "library", "retention_failed", f"{video_id} · {exc}", "error")
        if removed:
            with self.db() as db:
                system_event(db, "library", "retention_deleted", str(removed))
        if len(expired) == 100:
            self.next_retention_check = now + 20
        return removed

    def finish_publish(self, db, row):
        target = self.video_bundle({"folder": row["pending_folder"], "id": row["id"]})
        if not target.exists():
            db.execute("UPDATE video SET pending_folder=NULL,pending_channel=NULL WHERE id=?", (row["id"],))
            return None
        manifest = self.playlist_asset(target, "video.json")
        meta = json.loads(manifest.read_text(encoding="utf-8"))
        if not self.playlist_asset(target, meta["filename"]).is_file() or not isinstance(meta["title"], str):
            raise ValueError("publish_incomplete")
        db.execute("""UPDATE video SET folder=pending_folder, channel_id=pending_channel,
                      pending_folder=NULL,pending_channel=NULL,state='ready',metadata=?,
                      title=?,kind=?,percent=100,error=NULL,progress_phase=NULL,progress_estimated=0 WHERE id=?""",
                   (encode(meta), meta["title"], meta.get("kind") if meta.get("kind") in {"shorts", "streams"}
                    else row["kind"], row["id"]))
        if row["state"] != "ready":
            self.queue_default_subtitles(db, row)
            system_event(db, "downloads", "download_completed", meta["title"])
            if shortfall := quality_shortfall(row, meta):
                system_event(db, "downloads", "quality_unavailable",
                             f"{meta['title']} · {shortfall[0]}p → {shortfall[1]}p", "warning")
        return True

    def recover_publication(self, db, row):
        try:
            return self.finish_publish(db, row)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
            original_available = False
            if row["state"] == "ready":
                try:
                    original = self.video_bundle(row)
                    original_available = self.playlist_asset(original, json.loads(row["metadata"])["filename"]).is_file()
                except (OSError, ValueError, KeyError, TypeError, RuntimeError):
                    pass
            db.execute("""UPDATE video SET pending_folder=NULL,pending_channel=NULL,state=?,error=?
                          WHERE id=?""", ("ready" if original_available else "failed",
                                          None if original_available else "publish_incomplete", row["id"]))
            system_event(db, "downloads", "publish_incomplete", f"{row['id']} · {exc}", "error")
            return False

    def recover_downloads(self, db):
        for row in db.execute("SELECT * FROM video WHERE state='cancelling'").fetchall():
            self.finish_cancellation(db, row)
        pending = db.execute("SELECT * FROM video WHERE pending_folder IS NOT NULL").fetchall()
        for row in pending:
            self.recover_publication(db, row)
        db.execute("""UPDATE video SET state='queued',percent=0,progress_phase=NULL,progress_estimated=0
                      WHERE state='running'""")
        db.execute("UPDATE track_job SET state='queued' WHERE state='running'")
        return [row["id"] for row in pending]

    def check_capture_cancelled(self):
        if self.capture_cancelled.is_set():
            raise collector.DownloadCancelled()

    def finish_cancellation(self, db, row):
        inputs = self.work / "inputs" / row["id"]
        try:
            if not collector.VIDEO_ID.fullmatch(row["id"]) or inputs.resolve() != inputs:
                raise ValueError("delete_invalid_folder")
            for temporary in [inputs, *self.work.glob(f"{row['id']}-*")]:
                if temporary.resolve() != temporary:
                    raise ValueError("delete_invalid_folder")
                if temporary.exists():
                    shutil.rmtree(temporary)
        except (OSError, ValueError) as exc:
            db.execute("""UPDATE video SET state='failed',error='cancel_cleanup_failed',
                progress_phase=NULL,progress_estimated=0 WHERE id=?""", (row["id"],))
            system_event(db, "downloads", "cancel_cleanup_failed", f"{row['id']} · {exc}", "error")
            return False
        if self.keep_previous_copy(db, row):
            pass
        elif row["folder"]:
            missing = not self.archived_picture_exists(row)
            db.execute("""UPDATE video SET state='removed',error=?,percent=0,
                pending_folder=NULL,pending_channel=NULL,progress_phase=NULL,progress_estimated=0 WHERE id=?""",
                       ("external_media_missing" if missing else None, row["id"]))
        else:
            if row["channel_id"]:
                db.execute("INSERT OR IGNORE INTO seen VALUES (?,?)", (row["channel_id"], row["id"]))
            db.execute("DELETE FROM video WHERE id=?", (row["id"],))
        system_event(db, "downloads", "download_cancelled", row["title"])
        return True

    def cancel_download(self, video_id):
        if not collector.VIDEO_ID.fullmatch(video_id):
            abort(404)
        cleanup_failed = False
        with self.files_lock, self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
            if row is None:
                return False
            if row["state"] == "cancelling":
                return True
            if row["state"] not in {"queued", "running", "failed"}:
                raise ValueError("download_finished")
            if row["pending_folder"]:
                self.recover_publication(db, row)
                row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
                if row["state"] == "ready":
                    return False
            if row["state"] == "running":
                db.execute("UPDATE video SET state='cancelling' WHERE id=?", (video_id,))
                self.capture_cancelled.set()
                return True
            cleanup_failed = not self.finish_cancellation(db, row)
        self.changed.set()
        if cleanup_failed:
            raise ValueError("cancel_cleanup_failed")
        return False

    def capture(self, item):
        video_id = item["id"]
        last_progress, last_write = (None, None, False), float("-inf")

        def check_policy(kind, info):
            with self.db() as db:
                current = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
                prefs = self.effective(db, self.channel(db, current["channel_id"]))
                # Keep what GridTube stored before the download (the resolution rule chosen for a playlist,
                # and the previous copy of a video downloaded again); YouTube's details are added on top.
                meta = {**json.loads(current["metadata"] or "{}"), **collector.video_metadata(info),
                        "kind": kind, "duration": info.get("duration")}
                db.execute("UPDATE video SET kind=?,metadata=?,title=? WHERE id=? AND state IN ('queued','running','failed')",
                           (kind, encode(meta), meta["title"], video_id))
            collector.require_capture_allowed(kind, prefs, info.get("duration"), require_duration=True)

        with self.db() as db:
            current = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
            policy = self.effective(db, self.channel(db, current["channel_id"]))
        if item["kind"] in {"shorts", "streams"}:
            collector.require_content_allowed(item["kind"], policy)
        prefs = {**json.loads(item["prefs"]), **{key: policy[key] for key in ("shorts", "lives", "max_duration")}}

        def progress(phase, percent=None, estimated=False):
            nonlocal last_progress, last_write
            self.check_capture_cancelled()
            current = (phase, percent, estimated)
            if current == last_progress:
                return
            now = time.monotonic()
            if phase != last_progress[0] or percent == 100 or last_progress[1] is None or now - last_write >= 1:
                with self.db() as db:
                    db.execute("UPDATE video SET progress_phase=?,percent=?,progress_estimated=? WHERE id=?",
                               (*current, video_id))
                last_progress, last_write = current, now

        inputs = self.work / "inputs" / video_id
        inputs.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=f"{video_id}-", dir=self.work) as scratch:
            bundle = Path(scratch) / "bundle"
            bundle.mkdir()
            progress("prepare")
            meta = collector.download(item["url"], prefs, inputs, bundle, progress,
                                      on_title=lambda title: self.remember_download_title(video_id, title),
                                      cancel=self.check_capture_cancelled, kind=item["kind"], check_policy=check_policy)
            progress("publish")
            collector.write_manifest(bundle, meta)
            with self.files_lock:
                self.check_capture_cancelled()
                with self.db() as db:
                    channel = self.channel(db, item["channel_id"])
                    parent = Path(channel["folder"] if channel else "Avulsos")
                    title = collector.safe_name(meta["title"])
                    folder = parent / f"{title} [{video_id}]"
                    suffix = 2
                    while (self.library / folder).exists() or (self.library / folder).is_symlink():
                        folder = parent / f"{title} ({suffix}) [{video_id}]"
                        suffix += 1
                    db.execute("UPDATE video SET pending_folder=?,pending_channel=? WHERE id=?",
                               (str(folder), item["channel_id"], video_id))
                target = self.library / folder
                target.parent.mkdir(parents=True, exist_ok=True)
                bundle.rename(target)
                with self.db() as db:
                    self.finish_publish(db, db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone())
                if item["folder"] and item["folder"] != str(folder):
                    for cached in self.playback.glob(f"{video_id}-*"):
                        cached.unlink(missing_ok=True)
                    self.discard_previous_copy(video_id, item["folder"])
                    self.reclaim_folder_name(video_id, folder, item["folder"])
                self.refresh_video_playlists(video_id)
        self.schedule_video_origin(video_id)
        try:
            shutil.rmtree(inputs)
        except OSError:
            logging.warning("Could not clear temporary inputs for %s", video_id)

    def set_resolution_fallback(self, db, video_ids, choice):
        """Remember how each queued video picks a resolution when the requested one is missing.

        Videos whose resolutions were already listed get the picked resolution at once; the others
        keep the rule and apply it when YouTube reports the missing resolution during the download."""
        now = timestamp()
        for video_id in video_ids:
            row = db.execute("SELECT * FROM video WHERE id=? AND state='queued'", (video_id,)).fetchone()
            if row is None:
                continue
            prefs, overrides = json.loads(row["prefs"]), json.loads(row["capture_overrides"])
            metadata = json.loads(row["metadata"] or "{}")
            cached = self.resolution_cache.get(video_id)
            offered = cached[1] if cached and cached[0] > now else None
            requested = str(prefs.get("quality"))
            if choice == "ask":
                # Asking was chosen for this playlist, even if the global preference picks one.
                metadata["quality_fallback"] = choice
            elif offered and requested.isdigit() and int(requested) not in offered:
                prefs["quality"] = overrides["quality"] = picked_resolution(choice, requested, offered)
            elif not offered:
                metadata["quality_fallback"] = choice
            db.execute("UPDATE video SET prefs=?,capture_overrides=?,metadata=? WHERE id=?",
                       (encode(prefs), encode(overrides), encode(metadata) if metadata else None, video_id))

    def apply_resolution_fallback(self, db, row, offered):
        metadata = json.loads(row["metadata"] or "{}")
        # A rule chosen for this download wins; otherwise the global preference decides.
        choice = metadata.pop("quality_fallback", None) or self.defaults(db).get("quality_fallback")
        if choice not in {"below", "above"}:
            return False
        prefs, overrides = json.loads(row["prefs"]), json.loads(row["capture_overrides"])
        previous = prefs.get("quality")
        quality = picked_resolution(choice, previous, offered)
        if quality is None or quality == str(previous):
            return False
        prefs["quality"] = overrides["quality"] = quality
        db.execute("""UPDATE video SET state='queued',error=NULL,percent=0,progress_phase=NULL,progress_estimated=0,
            pending_folder=NULL,pending_channel=NULL,prefs=?,capture_overrides=?,metadata=? WHERE id=?""",
                   (encode(prefs), encode(overrides), encode(metadata) if metadata else None, row["id"]))
        system_event(db, "downloads", "resolution_fallback", f"{row['title']} · {previous}p → {quality}p")
        self.changed.set()
        return True

    def queue_paused(self):
        return (self.data / QUEUE_PAUSED).exists()

    def pause_queue(self, paused):
        """Stop or resume the download queue; the choice survives a restart."""
        marker = self.data / QUEUE_PAUSED
        if paused:
            marker.touch()
            # The video being downloaded goes back to the queue instead of finishing.
            self.capture_cancelled.set()
        else:
            marker.unlink(missing_ok=True)
        with self.db() as db:
            system_event(db, "downloads", "queue_paused" if paused else "queue_resumed")
        self.changed.set()

    def cancel_queue(self):
        """Cancel every download in the queue, including failed ones and those waiting for a resolution."""
        with self.db() as db:
            ids = [row["id"] for row in db.execute(
                "SELECT id FROM video WHERE state IN ('queued','running','failed') ORDER BY created,rowid")]
        cancelled = failed = 0
        for video_id in ids:
            try:
                self.cancel_download(video_id)
                cancelled += 1
            except (ValueError, HTTPException):
                failed += 1
        return {"cancelled": cancelled, "failed": failed}

    def retry_failed(self):
        """Queue every failed download again, except those waiting for a resolution choice."""
        retried = skipped = 0
        with self.files_lock, self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            for row in db.execute("""SELECT * FROM video WHERE state='failed'
                    AND coalesce(error,'')<>'resolution_choice' ORDER BY created,rowid""").fetchall():
                try:
                    self.requeue_video(db, row)
                    retried += 1
                except (ValueError, HTTPException):
                    skipped += 1
        self.changed.set()
        return {"retried": retried, "skipped": skipped}

    def await_resolution_choice(self, db, row, offered):
        metadata = json.loads(row["metadata"] or "{}")
        metadata["offered_resolutions"] = offered
        # YouTube adds renditions while it processes an upload, so the next listing must be a fresh one.
        self.resolution_cache.pop(row["id"], None)
        db.execute("""UPDATE video SET state='failed',error='resolution_choice',metadata=?,percent=0,
                      progress_phase=NULL,progress_estimated=0,pending_folder=NULL,pending_channel=NULL
                      WHERE id=?""", (encode(metadata), row["id"]))
        system_event(db, "downloads", "resolution_choice",
                     f"{row['title']} · {json.loads(row['prefs'])['quality']}p", "warning")

    def offered_resolutions(self, url, video_id):
        cached = self.resolution_cache.get(video_id)
        if cached and cached[0] > timestamp():
            return cached[1]
        resolutions = collector.read_resolutions(url)
        if len(self.resolution_cache) >= 500:
            self.resolution_cache.clear()
        self.resolution_cache[video_id] = (timestamp() + 3600, resolutions)
        return resolutions

    def requeue_rate_limited_track(self, db):
        """Requeue at most one due subtitle, so a limited server is not hit by a burst."""
        now = timestamp()
        if now < self.next_track_retry:
            return False
        failed = db.execute("""SELECT t.rowid AS job_id,t.* FROM track_job t JOIN video v ON v.id=t.video_id
            WHERE t.state='failed' AND t.kind='subtitle' AND t.error='track_rate_limited' AND v.state='ready'
            ORDER BY t.retry_at,t.rowid""").fetchall()
        for job in failed:
            due = automatic_track_retry(job)
            if due is not None and due <= now:
                db.execute("UPDATE track_job SET state='queued',error=NULL,attempts=attempts+1 WHERE rowid=?",
                           (job["job_id"],))
                self.next_track_retry = now + 60
                return True
        return False

    def worker(self):
        recovering = False
        while True:
            try:
                if recovering:
                    with self.files_lock:
                        with self.db() as db:
                            affected = self.recover_downloads(db)
                        for video_id in affected:
                            self.refresh_video_playlists(video_id)
                    recovering = False
                self.download_loop()
            except sqlite3.OperationalError:
                recovering = True
                logging.warning("Download worker interrupted by SQLite; retrying", exc_info=True)
                time.sleep(2)

    def download_loop(self):
        while True:
            self.changed.clear()
            if self.queue_paused():
                self.changed.wait(2)
                continue
            with self.db() as db:
                self.requeue_rate_limited_track(db)
                track = db.execute("""UPDATE track_job SET state='running' WHERE rowid=(
                    SELECT t.rowid FROM track_job t JOIN video v ON v.id=t.video_id
                    WHERE t.state='queued' AND v.state='ready' ORDER BY t.exact DESC,t.rowid LIMIT 1
                ) RETURNING rowid AS job_id,*""").fetchone()
            if track:
                try:
                    self.fetch_queued_track(track)
                except sqlite3.OperationalError:
                    raise
                except Exception as exc:
                    error = str(exc) if str(exc) in {"track_unavailable", "track_invalid", "track_rate_limited"} else "track_failed"
                    logging.warning("Track job failed for %s (%s): %s", track["video_id"], track["code"], error)
                    with self.db() as db:
                        current = db.execute("SELECT state FROM video WHERE id=?", (track["video_id"],)).fetchone()
                        if not current or current["state"] in {"removed", "queued"}:
                            db.execute("UPDATE track_job SET state='queued' WHERE rowid=?", (track["job_id"],))
                            continue
                        retry_at = timestamp() + exc.seconds if isinstance(exc, collector.TrackRateLimited) else 0
                        db.execute("UPDATE track_job SET state='failed',error=?,retry_at=? WHERE rowid=?",
                                   (error, retry_at, track["job_id"]))
                        if retry_at:
                            # While YouTube is limiting, pause every automatic retry.
                            self.next_track_retry = retry_at + TRACK_RETRY_DELAYS[0]
                        # Automatic retries report only the first refusal and the last one.
                        if not retry_at or track["attempts"] in {0, len(TRACK_RETRY_DELAYS)}:
                            # A video without that track is a fact about the video, not a failure.
                            system_event(db, "tracks", error, f"{track['video_id']} · {track['code']}",
                                         "warning" if error == "track_unavailable" else "error")
                continue
            with self.files_lock:
                self.capture_cancelled.clear()
                with self.db() as db:
                    item = db.execute("""UPDATE video SET state='running',progress_phase='prepare',percent=NULL,
                        progress_estimated=0 WHERE id=(
                        SELECT id FROM video WHERE state='queued' ORDER BY created,rowid LIMIT 1
                    ) RETURNING *""").fetchone()
            if item is None:
                self.changed.wait(2)
                continue
            try:
                self.capture(item)
            except sqlite3.OperationalError:
                raise
            except Exception as exc:
                self.capture_failed(item, exc)

    def capture_failed(self, item, exc):
        """Record why a capture stopped, keeping any copy the video already had."""
        with self.files_lock:
            with self.db() as db:
                row = db.execute("SELECT * FROM video WHERE id=?", (item["id"],)).fetchone()
                if row is None:
                    # The video was deleted while it was downloading.
                    return
                if row["state"] == "cancelling":
                    self.finish_cancellation(db, row)
                elif (self.capture_cancelled.is_set() and row["state"] == "running"
                      and not row["pending_folder"] and self.queue_paused()):
                    # Pausing the queue stops the current download; it starts again when the queue resumes.
                    db.execute("""UPDATE video SET state='queued',percent=0,progress_phase=NULL,progress_estimated=0
                        WHERE id=?""", (row["id"],))
                elif isinstance(exc, collector.ResolutionChoiceNeeded) and self.apply_resolution_fallback(db, row, exc.offered):
                    pass
                elif isinstance(exc, collector.ResolutionChoiceNeeded) and not self.keep_previous_copy(db, row):
                    self.await_resolution_choice(db, row, exc.offered)
                elif isinstance(exc, collector.ResolutionChoiceNeeded):
                    system_event(db, "downloads", "resolution_choice", f"{row['title']} · {exc.offered}", "warning")
                elif not row["pending_folder"] and self.keep_previous_copy(db, row):
                    logging.warning("New capture of %s failed; keeping the previous copy: %s", item["id"], exc)
                    system_event(db, "downloads", "download_failed", f"{item['id']} · {exc}", "error")
                elif not row["pending_folder"] or self.recover_publication(db, row) is None:
                    logging.exception("Capture failed for %s", item["id"])
                    db.execute("""UPDATE video SET state='failed',error=?,
                                  pending_folder=NULL,pending_channel=NULL WHERE id=?""",
                               (str(exc)[-450:], item["id"]))
                    system_event(db, "downloads", "download_failed", f"{item['id']} · {exc}", "error")
            self.refresh_video_playlists(item["id"])

    def move_many(self, ids, target_id=None, new_name=None):
        """Move many videos to a channel folder at once, for the bulk selection toolbar."""
        if not valid_selection(ids) or not ids or len(ids) > 2000:
            raise ValueError("invalid_selection")
        if new_name is not None:
            with self.files_lock, self.db() as db:
                target_id = self.create_channel(db, label(new_name))["id"]
        moved = 0
        for video_id in ids:
            try:
                self.move(video_id, target_id)
                moved += 1
            except (ValueError, HTTPException):
                pass
        return moved

    def add_many_to_playlist(self, playlist_id, ids):
        """Add many videos to a playlist at once, for the bulk selection toolbar."""
        if not valid_selection(ids) or not ids or len(ids) > 2000:
            raise ValueError("invalid_selection")
        with self.files_lock:
            with self.db() as db:
                if not db.execute("SELECT 1 FROM playlist WHERE id=?", (playlist_id,)).fetchone():
                    abort(404)
                present = {row["id"] for batch in [ids[i:i + 500] for i in range(0, len(ids), 500)]
                           for row in db.execute(f"SELECT id FROM video WHERE id IN ({','.join('?' for _ in batch)})", batch)}
                db.executemany("INSERT OR IGNORE INTO playlist_item VALUES (?,?)",
                               [(playlist_id, video_id) for video_id in ids if video_id in present])
            self.refresh_playlist_files([playlist_id])
        return len(present)

    def move(self, video_id, target_id, new_name=None):
        with self.files_lock:
            if self.exporting[video_id]:
                raise ValueError("playlist_export_busy")
            if self.preparing_playback[video_id]:
                raise ValueError("playback_busy")
            with self.db() as db:
                row = db.execute("SELECT * FROM video WHERE id=? AND state='ready'", (video_id,)).fetchone()
                if row is None:
                    abort(404)
                channel = (self.create_channel(db, label(new_name)) if new_name is not None
                           else self.channel(db, target_id))
                target_id = channel["id"] if channel else None
                source = self.library / row["folder"]
                destination = Path(channel["folder"] if channel else "Avulsos") / source.name
                target = self.library / destination
                if source == target:
                    return
                if target.exists() or not source.is_dir():
                    abort(409)
                db.execute("UPDATE video SET pending_folder=?,pending_channel=? WHERE id=?",
                           (str(destination), target_id, video_id))
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                source.rename(target)
            except OSError:
                with self.db() as db:
                    db.execute("UPDATE video SET pending_folder=NULL,pending_channel=NULL WHERE id=?", (video_id,))
                    if new_name is not None:
                        db.execute("DELETE FROM channel WHERE id=?", (target_id,))
                raise
            with self.db() as db:
                self.finish_publish(db, db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone())
            self.refresh_video_playlists(video_id)

    def video_bundle(self, row):
        relative = Path(row["folder"] or "")
        target = self.library / relative
        if (len(relative.parts) != 2 or relative.is_absolute() or ".." in relative.parts
                or not relative.name.endswith(f" [{row['id']}]") or target.resolve() != target):
            raise ValueError("delete_invalid_folder")
        return target

    def archived_picture_exists(self, row):
        folder = self.video_bundle(row)
        filename = json.loads(row["metadata"])["filename"]
        picture = self.playlist_asset(folder, filename)
        try:
            return stat.S_ISREG(picture.stat().st_mode)
        except (FileNotFoundError, NotADirectoryError):
            return False

    def find_external_moves(self, channels, missing, occupied):
        matches = {}
        for directory, channel_id in channels.items():
            parent = self.library / directory
            if parent.resolve() != parent:
                continue
            try:
                folders = list(parent.iterdir())
            except (FileNotFoundError, NotADirectoryError):
                continue
            for folder in folders:
                video_id = folder.name[-12:-1]
                if video_id not in missing or not folder.name.endswith(f" [{video_id}]"):
                    continue
                relative = str(folder.relative_to(self.library))
                if relative in occupied:
                    continue
                row = {**dict(missing[video_id]), "folder": relative}
                try:
                    if not self.archived_picture_exists(row):
                        continue
                    manifest = self.playlist_asset(folder, "video.json")
                    with manifest.open(encoding="utf-8") as source:
                        identity = json.loads(source.read(1024 * 1024))
                    if (identity.get("id") == video_id
                            and identity.get("filename") == json.loads(row["metadata"])["filename"]):
                        matches.setdefault(video_id, []).append((relative, channel_id))
                except (FileNotFoundError, NotADirectoryError, ValueError, AttributeError):
                    continue
        return matches

    def reconcile_library(self, repair=False, progress=None):
        counts = {"moved": 0, "missing": 0, "restored": 0, "ambiguous": 0, "incomplete": 0, "repairing": 0}
        playlists = set()
        with self.files_lock:
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            if self.library.resolve() != self.library or not self.library.is_dir():
                raise ValueError("library_check_failed")
            with self.db() as db:
                rows = db.execute("""SELECT id,folder,channel_id,state,error,metadata FROM video
                    WHERE pending_folder IS NULL AND
                    (state='ready' OR (state='removed' AND error='external_media_missing'))""").fetchall()
                missing = {}
                changes = []
                for row in rows:
                    if self.exporting[row["id"]] or self.preparing_playback[row["id"]]:
                        continue
                    if not self.archived_picture_exists(row):
                        missing[row["id"]] = row
                    elif row["state"] == "removed":
                        changes.append((row, row["folder"], row["channel_id"], "restored"))
                if missing:
                    channels = {row["folder"]: row["id"] for row in db.execute("SELECT id,folder FROM channel")}
                    channels["Avulsos"] = None
                    occupied = {str(Path(row["folder"])) for row in db.execute(
                        "SELECT folder FROM video WHERE folder IS NOT NULL")}
                    matches = self.find_external_moves(channels, missing, occupied)
                    for video_id, row in missing.items():
                        destinations = matches.get(video_id, [])
                        if len(destinations) == 1:
                            folder, channel_id = destinations[0]
                            changes.append((row, folder, channel_id, "moved"))
                        else:
                            counts["ambiguous"] += int(len(destinations) > 1)
                            if row["state"] == "ready":
                                changes.append((row, row["folder"], row["channel_id"], "missing"))
                for row, folder, channel_id, action in changes:
                    state, error = ("removed", "external_media_missing") if action == "missing" else ("ready", None)
                    db.execute("UPDATE video SET folder=?,channel_id=?,state=?,error=? WHERE id=?",
                               (folder, channel_id, state, error, row["id"]))
                    playlists.update(item[0] for item in db.execute(
                        "SELECT playlist_id FROM playlist_item WHERE video_id=?", (row["id"],)))
                    counts[action] += 1
                if changes:
                    system_event(db, "library", "library_reconciled", str(len(changes)))
            self.refresh_playlist_files(sorted(playlists))
        if changes:
            self.changed.set()
        def found(video_id, title):
            counts["incomplete"] += 1
            if not repair:
                return False
            # Queued right away, so the queue shows it while the check goes on; the current copy stays until replaced.
            try:
                self.redownload(video_id)
            except (ValueError, HTTPException):
                return False
            counts["repairing"] += 1
            with self.db() as db:
                system_event(db, "library", "media_redownloading", title, "warning")
            return True
        self.check_stream_lengths(found, progress)
        return counts

    def start_library_check(self, repair):
        with self.library_check_lock:
            if self.library_check.get("state") == "running":
                raise ValueError("library_check_running")
            self.library_check = {"state": "running", "done": 0, "total": 0, "started": timestamp()}
        threading.Thread(target=self.run_library_check, args=(repair,), daemon=True, name="library-check").start()
        return self.library_check_status()

    def run_library_check(self, repair):
        def progress(done, total):
            with self.library_check_lock:
                self.library_check.update(done=done, total=total)
        try:
            counts = self.reconcile_library(repair, progress)
            result = {"state": "done", "counts": counts}
        except ValueError as error:
            result = {"state": "failed", "error": str(error) if str(error) == "maintenance_pending" else "library_check_failed"}
        except Exception:
            logging.exception("Could not check the archive files")
            result = {"state": "failed", "error": "library_check_failed"}
        with self.library_check_lock:
            self.library_check = {**self.library_check, **result, "finished": timestamp()}

    def library_check_status(self):
        with self.library_check_lock:
            return dict(self.library_check)

    def check_stream_lengths(self, on_damaged=None, progress=None):
        """Flag ready videos that did not download or join correctly: a file that cannot be read, a missing picture
        or sound, or a stream that ends before the video does. Returns the ids of the damaged videos.
        on_damaged(id, title) is called for each one as it is found and returns True when it was queued again."""
        with self.db() as db:
            rows = db.execute("SELECT id,folder,metadata FROM video WHERE state='ready'").fetchall()
        found = []
        # Without ffprobe nothing can be read; that says nothing about the files.
        probing = shutil.which("ffprobe") is not None
        for number, row in enumerate(rows):
            if progress:
                progress(number, len(rows))
            try:
                metadata = json.loads(row["metadata"])
                path = self.playlist_asset(self.video_bundle(row), metadata["filename"])
            except (OSError, ValueError, KeyError, TypeError, RuntimeError):
                continue
            if not probing or not path.is_file():
                continue
            kinds, durations = collector.probe_streams(path)
            listed = metadata.get("duration")
            expected = max([*durations.values(), *([listed] if isinstance(listed, (int, float)) else [])], default=0)
            # An unreadable file, or one where the picture and sound were not joined, counts as damaged too.
            broken = kinds is None or not {"video", "audio"} <= kinds
            damaged = (broken or bool(collector.short_streams(durations, expected))) and metadata.get("media_incomplete") != "source"
            queued = False
            if damaged:
                found.append(row["id"])
                if on_damaged:
                    queued = on_damaged(row["id"], metadata.get("title") or row["id"])
            if queued or damaged == (metadata.get("media_incomplete") == "download"):
                continue
            with self.db() as db:
                current = db.execute("SELECT metadata FROM video WHERE id=? AND state='ready'", (row["id"],)).fetchone()
                if current is None:
                    continue
                updated = json.loads(current["metadata"])
                if damaged:
                    updated["media_incomplete"] = "download"
                    system_event(db, "library", "media_incomplete", updated.get("title") or row["id"], "warning")
                else:
                    updated.pop("media_incomplete", None)
                db.execute("UPDATE video SET metadata=? WHERE id=?", (encode(updated), row["id"]))
        if progress:
            progress(len(rows), len(rows))
        return found

    def redownload(self, video_id, overrides=None, fallback=None):
        """Capture a ready video again, optionally with other options; the current files stay playable on disk
        until the new copy is published."""
        with self.files_lock, self.db() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM video WHERE id=? AND state='ready'", (video_id,)).fetchone()
            if row is None:
                abort(404)
            if self.exporting[video_id] or self.preparing_playback[video_id]:
                raise ValueError("playback_busy")
            metadata = json.loads(row["metadata"])
            metadata["redownloading"] = True
            if overrides is None:
                overrides = json.loads(row["capture_overrides"])
            prefs = {**self.effective(db, self.channel(db, row["channel_id"])), **overrides}
            db.execute("""UPDATE video SET state='queued',percent=0,error=NULL,progress_phase=NULL,progress_estimated=0,
                metadata=?,prefs=?,capture_overrides=? WHERE id=?""", (encode(metadata), encode(prefs), encode(overrides), video_id))
            if fallback:
                self.set_resolution_fallback(db, [video_id], fallback)
            # Extra tracks live in the old folder, so they are fetched again for the new copy.
            db.execute("""UPDATE track_job SET state='queued',resolved=NULL,error=NULL,retry_at=0,attempts=0
                WHERE video_id=? AND state='ready'""", (video_id,))
        self.changed.set()

    def requeue_video(self, db, row, overrides=None):
        """Queue a failed video, or one whose file is missing, for another capture."""
        if row["state"] == "removed":
            db.execute("""UPDATE track_job SET state='queued',resolved=NULL,error=NULL,retry_at=0,attempts=0
                WHERE video_id=? AND state='ready'""", (row["id"],))
        overrides = json.loads(row["capture_overrides"]) if overrides is None else overrides
        prefs = {**self.effective(db, self.channel(db, row["channel_id"])), **overrides}
        if row["kind"] in {"shorts", "streams"}:
            collector.require_content_allowed(row["kind"], prefs)
        db.execute("""UPDATE video SET state='queued',percent=0,error=NULL,
            progress_phase=NULL,progress_estimated=0,prefs=?,
            capture_overrides=? WHERE id=?""", (encode(prefs), encode(overrides), row["id"]))

    def requeue_missing_media(self, db):
        """Queue every video whose file is missing from the archive; returns how many were queued."""
        queued = 0
        for row in db.execute("SELECT * FROM video WHERE state='removed' AND error='external_media_missing'").fetchall():
            try:
                if self.archived_picture_exists(row):
                    continue
                self.requeue_video(db, row)
            except (ValueError, HTTPException):
                continue
            queued += 1
        if queued:
            self.changed.set()
        return queued

    def full_backup_status(self):
        with self.full_job_lock:
            job = dict(self.full_job)
        try:
            backups = full_backup.list_backups(self.backups)
            # Before the first backup the folder does not exist yet; measure the drive it will be created on.
            existing = next((folder for folder in (self.backups, *self.backups.parents) if folder.is_dir()), None)
            free = shutil.disk_usage(existing).free if existing else None
        except OSError:
            backups, free = [], None
        return {"location": str(self.backups), "backups": backups, "free_bytes": free, "job": job}

    def begin_full_job(self, kind, **fields):
        with self.full_job_lock:
            if self.full_job.get("state") == "running":
                raise ValueError("full_backup_busy")
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            self.full_cancel.clear()
            self.full_job = {"state": "running", "kind": kind, "phase": "preparing", "done": 0, "total": 0, **fields}

    def update_full_job(self, **fields):
        with self.full_job_lock:
            self.full_job.update(fields)

    def full_progress(self, amount):
        with self.full_job_lock:
            self.full_job["done"] += amount

    def run_full_job(self, work):
        try:
            work()
        except full_backup.Cancelled:
            self.update_full_job(state="cancelled", phase=None)
            with self.db() as db:
                system_event(db, "system", "full_backup_cancelled")
        except Exception as exc:
            # Any failure must end the job: a job left running would block backups and restores until a restart.
            logging.exception("Full backup job failed")
            code = str(exc) if isinstance(exc, ValueError) and re.fullmatch(r"[a-z_]+", str(exc)) else "full_backup_failed"
            self.update_full_job(state="failed", phase=None, error=code)
            try:
                with self.db() as db:
                    system_event(db, "system", "full_backup_failed", exc, "error")
            except sqlite3.Error:
                logging.exception("Could not record the failed full backup")

    def start_full_backup(self):
        self.begin_full_job("backup")
        threading.Thread(target=self.run_full_job, args=(self.create_full_backup,), daemon=True, name="full-backup").start()

    def create_full_backup(self):
        name = time.strftime("%Y-%m-%d %H-%M-%S")
        final = self.backups / name
        partial = self.backups / (name + full_backup.PARTIAL)
        if final.exists() or partial.exists():
            raise ValueError("full_backup_busy")
        self.update_full_job(name=name)
        try:
            partial.mkdir(parents=True)
            # The catalog is read first; videos saved later are not part of this backup.
            with self.db() as db, open(partial / full_backup.CATALOG, "w", encoding="utf-8", newline="\n") as output:
                for line in catalog_backup.export_lines(db):
                    output.write(line)
                videos = db.execute("SELECT count(*) FROM video WHERE state='ready'").fetchone()[0]
            files, total = full_backup.pending_files(self.library, partial / full_backup.MEDIA)
            full_backup.require_space(self.backups, total)
            self.update_full_job(phase="copying", total=total)
            (partial / full_backup.MEDIA).mkdir(exist_ok=True)
            copied, _ = full_backup.copy_files(self.library, partial / full_backup.MEDIA, files,
                                               self.full_progress, self.full_cancel.is_set)
            with self.full_job_lock:
                size = self.full_job["done"]
            manifest = {**full_backup.FORMAT, "created": timestamp(), "videos": videos, "files": copied, "bytes": size}
            (partial / full_backup.MANIFEST).write_text(encode(manifest), encoding="utf-8")
            partial.rename(final)
        finally:
            if partial.exists():
                shutil.rmtree(partial, ignore_errors=True)
        with self.db() as db:
            system_event(db, "system", "full_backup_created", name)
        self.update_full_job(state="done", phase=None)

    def start_full_restore(self, name):
        folder = full_backup.backup_folder(self.backups, name)
        self.begin_full_job("restore", name=name)
        threading.Thread(target=self.run_full_job, args=(lambda: self.restore_full_backup(folder),),
                         daemon=True, name="full-restore").start()

    def restore_full_backup(self, folder):
        """Copy the backup's videos into the archive, then validate its catalog for the usual restore."""
        files, total = full_backup.pending_files(folder / full_backup.MEDIA, self.library)
        full_backup.require_space(self.library, total)
        self.update_full_job(phase="copying", total=total)
        full_backup.copy_files(folder / full_backup.MEDIA, self.library, files, self.full_progress, self.full_cancel.is_set)
        self.update_full_job(phase="checking")
        with open(folder / full_backup.CATALOG, "rb") as catalog:
            preview = self.preview_backup(catalog)
        self.update_full_job(state="done", phase=None, preview=preview)

    def cancel_full_job(self):
        self.full_cancel.set()

    def delete_full_backup(self, name):
        folder = full_backup.backup_folder(self.backups, name)
        with self.full_job_lock:
            if self.full_job.get("state") == "running" and self.full_job.get("name") == name:
                raise ValueError("full_backup_busy")
            # Renaming first hides the backup at once; an interrupted removal is finished at startup.
            doomed = folder.with_name(folder.name + full_backup.PARTIAL)
            folder.rename(doomed)
        shutil.rmtree(doomed, ignore_errors=True)
        with self.db() as db:
            system_event(db, "system", "full_backup_deleted", name)

    def keep_previous_copy(self, db, row):
        """Return a video whose new capture did not finish to the copy it already had."""
        if not row["folder"] or not json.loads(row["metadata"] or "{}").get("redownloading"):
            return False
        try:
            available = self.archived_picture_exists(row)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError):
            available = False
        if not available:
            return False
        metadata = json.loads(row["metadata"])
        metadata.pop("redownloading", None)
        db.execute("""UPDATE video SET state='ready',error=NULL,percent=100,metadata=?,pending_folder=NULL,
            pending_channel=NULL,progress_phase=NULL,progress_estimated=0 WHERE id=?""", (encode(metadata), row["id"]))
        return True

    def discard_previous_copy(self, video_id, folder):
        """Delete the folder a re-downloaded video used before; its replacement is already published."""
        try:
            target = self.video_bundle({"folder": folder, "id": video_id})
            staged = self.work / "deleting" / f"{video_id}-previous"
            if staged.resolve() != staged or not target.is_dir():
                return
            staged.parent.mkdir(parents=True, exist_ok=True)
            if staged.exists():
                shutil.rmtree(staged)
            target.rename(staged)
            shutil.rmtree(staged)
        except (OSError, ValueError, RuntimeError):
            logging.exception("Could not delete the previous copy of %s", video_id)
            with self.db() as db:
                system_event(db, "library", "delete_disk_failed", f"{video_id} · {folder}", "error")

    def reclaim_folder_name(self, video_id, current, previous):
        """Give a re-downloaded video back the folder name it had, once the old copy is gone."""
        try:
            source, destination = self.library / current, self.library / previous
            if destination.exists() or destination.is_symlink() or Path(previous).parent != Path(current).parent:
                return
            source.rename(destination)
        except OSError:
            logging.exception("Could not restore the folder name of %s", video_id)
            return
        with self.db() as db:
            db.execute("UPDATE video SET folder=? WHERE id=?", (str(Path(previous)), video_id))

    def remove_video(self, video_id, disk):
        if not collector.VIDEO_ID.fullmatch(video_id):
            abort(404)
        with self.files_lock:
            self.remove_video_locked(video_id, disk)

    def remove_video_locked(self, video_id, disk, refresh=True):
        if disk and self.exporting[video_id]:
            raise ValueError("playlist_export_busy")
        if disk and self.preparing_playback[video_id]:
            raise ValueError("playback_busy")
        with self.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=? AND state IN ('ready','removed')",
                             (video_id,)).fetchone()
            if row is None:
                abort(404)
            db.execute("UPDATE video SET state='removed' WHERE id=?", (video_id,))
        if refresh:
            self.refresh_video_playlists(video_id)
        if not disk:
            return

        try:
            target = self.video_bundle(row)
            staged = self.work / "deleting" / video_id
            if staged.resolve() != staged:
                raise ValueError("delete_invalid_folder")
            if target.exists():
                if staged.exists() or not target.is_dir():
                    raise ValueError("delete_invalid_folder")
                staged.parent.mkdir(parents=True, exist_ok=True)
                target.rename(staged)
            self.clear_video_cache(row, staged)
            if staged.exists():
                shutil.rmtree(staged)
        except (OSError, ValueError) as exc:
            logging.exception("Disk removal failed for %s", video_id)
            with self.db() as db:
                system_event(db, "library", "delete_disk_failed", exc, "error")
            raise ValueError("delete_disk_failed") from exc

        with self.db() as db:
            if row["channel_id"]:
                db.execute("INSERT OR IGNORE INTO seen VALUES (?,?)", (row["channel_id"], video_id))
            db.execute("DELETE FROM video WHERE id=?", (video_id,))

    def collection_videos(self, db, kind, collection_id):
        if kind not in {"channel", "playlist"} or not re.fullmatch(r"[a-f0-9]{10}", collection_id):
            abort(404)
        collection = db.execute(f"SELECT * FROM {kind} WHERE id=?", (collection_id,)).fetchone()
        if collection is None:
            abort(404)
        if kind == "channel":
            rows = db.execute("SELECT * FROM video WHERE channel_id=? ORDER BY id", (collection_id,)).fetchall()
        else:
            rows = db.execute("""SELECT v.* FROM video v JOIN playlist_item p ON p.video_id=v.id
                WHERE p.playlist_id=? ORDER BY v.id""", (collection_id,)).fetchall()
        return collection, rows

    def deletion_preview(self, kind, collection_id):
        with self.files_lock, self.db() as db:
            collection, rows = self.collection_videos(db, kind, collection_id)
            shared = sum(bool(db.execute("SELECT 1 FROM playlist_item WHERE video_id=? AND playlist_id<>? LIMIT 1",
                                        (row["id"], collection_id if kind == "playlist" else "")).fetchone())
                         for row in rows)
            return {"name": collection["name"], "ids": [row["id"] for row in rows], "shared": shared}

    def remove_videos(self, ids, disk, collection=None):
        if type(disk) is not bool:
            raise ValueError("invalid_delete_option")
        if not valid_selection(ids) or len(ids) > 20000:
            raise ValueError("invalid_selection")
        ids = set(ids)
        with self.files_lock:
            if self.pending_maintenance.exists():
                raise ValueError("maintenance_pending")
            with self.db() as db:
                if collection:
                    kind, collection_id = collection
                    info, rows = self.collection_videos(db, kind, collection_id)
                    if any(row["id"] not in ids for row in rows):
                        raise ValueError("collection_changed")
                    if kind == "channel" and db.execute(
                            "SELECT 1 FROM video WHERE pending_channel=? LIMIT 1", (collection_id,)).fetchone():
                        raise ValueError("collection_busy")
                else:
                    rows = []
                    selected = sorted(ids)
                    for offset in range(0, len(selected), 500):
                        batch = selected[offset:offset + 500]
                        rows.extend(db.execute(f"SELECT * FROM video WHERE id IN ({','.join('?' for _ in batch)})", batch))
                if disk and any(self.exporting[row["id"]] for row in rows):
                    raise ValueError("playlist_export_busy")
                if disk and any(self.preparing_playback[row["id"]] for row in rows):
                    raise ValueError("playback_busy")
                active = [row for row in rows if row["state"] in {"running", "cancelling"}]
                if active:
                    for row in rows:
                        if row["state"] in {"queued", "failed"}:
                            self.finish_cancellation(db, row)
                    for row in active:
                        db.execute("UPDATE video SET state='cancelling' WHERE id=?", (row["id"],))
                    self.capture_cancelled.set()
                    return {"pending": True, "removed": 0}
                if any(row["pending_folder"] for row in rows):
                    raise ValueError("collection_busy")
            # Refresh playlist projections once, including after a partial disk failure.
            try:
                for row in rows:
                    if row["state"] not in {"ready", "removed"}:
                        with self.db() as db:
                            cancelled = self.finish_cancellation(db, row)
                        if not cancelled:
                            raise ValueError("cancel_cleanup_failed")
                        if not row["folder"]:
                            continue
                    self.remove_video_locked(row["id"], disk, refresh=False)
                if collection:
                    kind, collection_id = collection
                    if kind == "playlist":
                        folder = self.playlist_directory / f"{collector.safe_name(info['name'])} [{collection_id}]"
                        if folder.resolve() != folder:
                            raise ValueError("delete_invalid_folder")
                        (folder / "playlist.m3u8").unlink(missing_ok=True)
                        if folder.is_dir() and not any(folder.iterdir()):
                            folder.rmdir()
                    elif disk:
                        folder = self.library / info["folder"]
                        if folder.resolve() == folder and folder.is_dir() and not any(folder.iterdir()):
                            folder.rmdir()
                    with self.db() as db:
                        if kind == "channel":
                            db.execute("UPDATE video SET channel_id=NULL WHERE channel_id=?", (collection_id,))
                        db.execute(f"DELETE FROM {kind} WHERE id=?", (collection_id,))
            except OSError as exc:
                with self.db() as db:
                    system_event(db, "library", "delete_disk_failed", exc, "error")
                raise ValueError("delete_disk_failed") from exc
            finally:
                self.refresh_playlist_files()
                self.changed.set()
        return {"pending": False, "removed": len(rows)}

    def clear_video_cache(self, row, staged):
        if self.playback.resolve() != self.playback:
            raise ValueError("delete_invalid_folder")
        for cached in self.playback.glob(f"{row['id']}-*"):
            cached.unlink(missing_ok=True)
        metadata = json.loads(row["metadata"])
        picture = staged / metadata["filename"]
        if picture.is_file():
            for code, name in metadata.get("audio_tracks", {}).items():
                audio = staged / name
                if audio.is_file():
                    legacy = self.playback / self.playback_cache_name(row["id"], code, picture, audio)
                    legacy.unlink(missing_ok=True)

    def restore_video(self, video_id):
        with self.files_lock:
            with self.db() as db:
                row = db.execute("SELECT * FROM video WHERE id=? AND state='removed'", (video_id,)).fetchone()
                if row is None:
                    abort(404)
                if not (self.video_bundle(row) / json.loads(row["metadata"])["filename"]).is_file():
                    raise ValueError("restore_media_missing")
                db.execute("UPDATE video SET state='ready',error=NULL WHERE id=?", (video_id,))
            self.refresh_video_playlists(video_id)
        self.changed.set()


def positive_int(value):
    return value if type(value) is int and value > 0 else None


def quality_shortfall(row, meta):
    """Return (requested, saved) when YouTube had no rendition at the requested resolution limit."""
    requested = meta.get("quality_requested")
    if requested is None:
        # Videos saved before 0.7.39 keep the preferences they were queued with.
        try:
            requested = json.loads(row["prefs"] or "{}").get("quality")
        except (TypeError, ValueError, AttributeError):
            return None
    height = positive_int(meta.get("height"))
    if not isinstance(requested, str) or not requested.isdigit() or not height:
        return None
    width = positive_int(meta.get("width")) or height
    short, long = min(width, height), max(width, height)
    # Wide renditions such as 1920x800 are still YouTube's 1080p tier.
    tier = max(short, round(long * 9 / 16))
    return (int(requested), short) if tier < int(requested) else None


def picked_resolution(choice, requested, offered):
    """Resolve a bulk choice for one queued video, or None when it does not apply to that video."""
    if choice in {"below", "above"}:
        if not offered or not str(requested).isdigit():
            return None
        lower = [value for value in offered if value < int(requested)]
        higher = [value for value in offered if value > int(requested)]
        if choice == "below":
            return str(max(lower) if lower else min(offered))
        return str(min(higher) if higher else max(offered))
    if choice.isdigit() and offered and int(choice) not in offered:
        return None
    return choice


def library_video(row, db, profiles=None, summary=False, new_badge_days=None):
    meta = json.loads(row["metadata"]) if row["metadata"] else {}
    shortfall = quality_shortfall(row, meta) if row["state"] == "ready" else None
    if new_badge_days is None:
        new_badge_days = json.loads(db.execute("SELECT prefs FROM settings WHERE id=1").fetchone()[0]).get("new_badge_days", 0)
    is_new = (row["state"] == "ready" and bool(row["unopened_auto"])
              and (not new_badge_days or Archive.downloaded_at(row, meta) > timestamp() - new_badge_days * 86400))
    source = meta.get("source_channel_url")
    if summary:
        meta = {key: meta[key] for key in ("duration", "thumbnail", "upload_date", "source_channel",
                                           "offered_resolutions") if key in meta}
    if shortfall:
        meta["quality_unavailable"], meta["quality_saved"] = shortfall
    if source:
        if profiles is None:
            profiles = {}
        if source not in profiles:
            result = db.execute("SELECT profile FROM channel_profile WHERE source=?", (source,)).fetchone()
            profiles[source] = localized_profile(json.loads(result["profile"]), requested_profile_locale()) if result else None
        profile = profiles[source]
        if profile:
            meta["source_profile"] = {"name": profile.get("name")} if summary else profile
    meta["capture_overrides"] = json.loads(row["capture_overrides"])
    if row["state"] != "ready":
        meta["requested_quality"] = json.loads(row["prefs"]).get("quality")
        if row["state"] in {"queued", "running", "failed", "cancelling"}:
            meta["preview_thumbnail"] = f"https://i.ytimg.com/vi/{row['id']}/hqdefault.jpg"
    return {**meta, "is_new": is_new, "watched": bool(row["watched"]), "ignored": bool(row["ignored"]), **{key: row[key] for key in
                      ("id", "title", "url", "channel_id", "kind", "state", "position",
                       "percent", "progress_phase", "progress_estimated", "error", "watched_at", "created")}}


def create_app(data=None, root=None, workers=True):
    app = Flask(__name__, static_folder="static")
    app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024
    archive = Archive(data or os.environ.get("DATA_DIR", "./data"),
                      root or os.environ.get("ARCHIVE_DIR", "./archive"))
    api_key = os.environ.get("GRIDTUBE_API_KEY", "").strip()
    extra_hosts = configured_hosts(os.environ.get("GRIDTUBE_ALLOWED_HOSTS"))
    if not api_key:
        # Without credentials, a rebound public name could reach a local instance from any page.
        @app.before_request
        def require_known_host():
            if request.path != "/healthz" and not host_allowed(request.host, extra_hosts):
                return Response("Unknown host. Add it to GRIDTUBE_ALLOWED_HOSTS.", 400,
                                {"Cache-Control": "no-store"}, mimetype="text/plain")

    @app.after_request
    def security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Content-Security-Policy", CONTENT_SECURITY_POLICY)
        response.headers.setdefault("Referrer-Policy", "same-origin")
        return response

    @app.after_request
    def stream_ranges_asynchronously(response):
        # Werkzeug serves a byte range through an iterator, which Waitress drains on a worker
        # thread that blocks once a client stops reading. Browsers request media by range, so
        # a few paused players could hold every thread. Hand Waitress the file positioned at
        # the range start instead: its event loop then sends exactly Content-Length bytes.
        body = response.response
        wrap = request.environ.get("wsgi.file_wrapper")
        if response.status_code != 206 or not wrap or not isinstance(body, _RangeWrapper):
            return response
        source = getattr(getattr(body, "iterable", None), "file", None)
        if source is None or not source.seekable():
            return response
        source.seek(body.start_byte)
        response.response = wrap(source, 256 * 1024)
        return response

    if api_key:
        @app.before_request
        def require_api_key():
            if request.path == "/healthz":
                return None
            header = request.headers.get("Authorization", "")
            try:
                scheme, token = header.split(" ", 1)
                if scheme.lower() != "basic":
                    raise ValueError("invalid_auth_scheme")
                supplied = base64.b64decode(token, validate=True).decode("utf-8")
                username, password = supplied.split(":", 1)
            except (ValueError, UnicodeError, IndexError):
                username, password = "", ""
            if (not hmac.compare_digest(username.encode(), b"gridtube")
                    or not hmac.compare_digest(password.encode(), api_key.encode())):
                return Response("Authentication required", 401,
                                {"WWW-Authenticate": 'Basic realm="GridTube", charset="UTF-8"',
                                 "Cache-Control": "no-store"})
    app.extensions["archive"] = archive
    archive.adopt_listed_loose_playlists()
    if workers:
        threading.Thread(target=archive.worker, daemon=True, name="download").start()
        threading.Thread(target=archive.sync_loop, daemon=True, name="subscription").start()
        archive.backfill_profiles()
        archive.backfill_video_origins()
        archive.backfill_download_titles()

    def body():
        value = request.get_json()
        if not isinstance(value, dict):
            raise BadRequest()
        return value

    def check_origin():
        origin = request.headers.get("Origin")
        if origin:
            proto = request.headers.get("X-Forwarded-Proto", "").split(",", 1)[0].strip()
            host = request.headers.get("X-Forwarded-Host", "").split(",", 1)[0].strip()
            expected = f"{proto or request.scheme}://{host or request.host}"
            if origin != expected:
                abort(403)

    def local_change():
        check_origin()
        return body()

    @app.before_request
    def require_same_origin_for_changes():
        if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
            check_origin()

    def restart_process():
        timer = threading.Timer(1.5, os._exit, args=(0,))
        timer.daemon = True
        timer.start()

    def prepare_system_change(operation):
        if not archive.dependency_lock.acquire(blocking=False):
            return jsonify(error="dependency_busy"), 409
        try:
            archive.stage_maintenance(operation)
        finally:
            archive.dependency_lock.release()
        restarting = workers and os.environ.get("GRIDTUBE_RESTART_IN_DOCKER") == "1"
        if restarting:
            restart_process()
        return jsonify(ok=True, restarting=restarting), 202

    @app.errorhandler(ValueError)
    def invalid(exc):
        return jsonify(error=str(exc)), 400

    @app.errorhandler(sqlite3.IntegrityError)
    def conflict(_):
        return jsonify(error="already_exists"), 409

    @app.get("/")
    @app.get("/watch/<video_id>")
    def index(video_id=None):
        if video_id is not None and not collector.VIDEO_ID.fullmatch(video_id):
            abort(404)
        return app.send_static_file("index.html")

    @app.get("/favicon.ico")
    def favicon():
        return app.send_static_file("favicon.ico")

    @app.get("/healthz")
    def health():
        return "", 204

    @app.get("/api/state")
    def state():
        with archive.db() as db:
            channels = []
            for row in db.execute("""SELECT c.*,p.profile,d.description AS custom_description,s.icon,s.color FROM channel c
                     LEFT JOIN channel_profile p ON c.source=p.source
                     LEFT JOIN channel_description d ON c.id=d.channel_id
                     LEFT JOIN channel_style s ON c.id=s.id ORDER BY c.ordinal,c.name COLLATE NOCASE"""):
                channel = dict(row)
                channel["overrides"] = json.loads(row["overrides"])
                channel["tags"] = json.loads(row["tags"] or "[]")
                channel["profile"] = localized_profile(json.loads(row["profile"]), requested_profile_locale()) if row["profile"] else {}
                style = {"icon": channel.pop("icon") or "folder", "color": channel.pop("color") or "#bebebe"}
                channel["appearance"] = None if channel["source"] else style
                channels.append(channel)
            playlists = [{"id": row["id"], "name": row["name"],
                          "description": row["description"], "tags": json.loads(row["tags"] or "[]"),
                          "appearance": {"icon": row["icon"] or "list", "color": row["color"] or "#bebebe"},
                          "youtube": {"channel": row["channel_id"], "id": row["youtube_id"]} if row["youtube_id"] else None}
                         for row in db.execute("""SELECT p.*,s.icon,s.color,l.youtube_id,
                             (SELECT c.id FROM channel c WHERE c.source=l.source) AS channel_id FROM playlist p
                             LEFT JOIN playlist_style s ON p.id=s.id LEFT JOIN playlist_link l ON l.playlist_id=p.id
                             ORDER BY p.ordinal,p.name COLLATE NOCASE""")]
            counts = dict(db.execute("SELECT state,count(*) FROM video GROUP BY state"))
            # Pages arranged by hand open in that order on every device.
            ordered = [row[0] for row in db.execute("SELECT DISTINCT scope FROM video_order")]
            # The banner opens on the video left off, so a visit continues where it stopped.
            resumed = db.execute("""SELECT * FROM video WHERE state='ready' AND position>0
                ORDER BY watched_at DESC LIMIT 1""").fetchone()
            resume_video = library_video(resumed, db, summary=True) if resumed else None
            return jsonify(settings=archive.defaults(db), channels=channels, playlists=playlists, counts=counts,
                           manual_order=ordered, resume_video=resume_video)

    @app.get("/api/statistics")
    def statistics():
        dates = [request.args.get(key, "") for key in ("today", "week", "month")]
        for value in dates:
            try:
                parsed = datetime.strptime(value, "%Y-%m-%d")
            except (TypeError, ValueError):
                raise ValueError("invalid_statistics_period")
            if parsed.strftime("%Y-%m-%d") != value:
                raise ValueError("invalid_statistics_period")
        today, week, month = dates
        if not (week <= today and month <= today):
            raise ValueError("invalid_statistics_period")
        with archive.db() as db:
            row = db.execute("""SELECT
                COALESCE(SUM(CASE WHEN day=? THEN seconds ELSE 0 END),0) AS today,
                COALESCE(SUM(CASE WHEN day>=? THEN seconds ELSE 0 END),0) AS week,
                COALESCE(SUM(CASE WHEN day>=? THEN seconds ELSE 0 END),0) AS month,
                COALESCE(SUM(seconds),0) AS all_time,
                COALESCE(SUM(CASE WHEN day=? THEN normal_seconds ELSE 0 END),0) AS normal_today,
                COALESCE(SUM(CASE WHEN day>=? THEN normal_seconds ELSE 0 END),0) AS normal_week,
                COALESCE(SUM(CASE WHEN day>=? THEN normal_seconds ELSE 0 END),0) AS normal_month,
                COALESCE(SUM(normal_seconds),0) AS normal_all_time FROM watch_time""", dates * 2).fetchone()
            videos = db.execute("""SELECT
                COUNT(DISTINCT CASE WHEN day=? THEN video_id END) AS videos_today,
                COUNT(DISTINCT CASE WHEN day>=? THEN video_id END) AS videos_week,
                COUNT(DISTINCT CASE WHEN day>=? THEN video_id END) AS videos_month,
                COUNT(DISTINCT video_id) AS videos_all_time,
                COUNT(DISTINCT CASE WHEN day=? AND completed=1 THEN video_id END) AS completed_today,
                COUNT(DISTINCT CASE WHEN day>=? AND completed=1 THEN video_id END) AS completed_week,
                COUNT(DISTINCT CASE WHEN day>=? AND completed=1 THEN video_id END) AS completed_month,
                COUNT(DISTINCT CASE WHEN completed=1 THEN video_id END) AS completed_all_time
                FROM watch_video_day""", dates * 2).fetchone()
            return jsonify(**dict(row), **dict(videos))

    @app.post("/api/watch-time")
    def record_watch_time():
        data = local_change()
        day, seconds = data.get("day"), data.get("seconds")
        normal_seconds = data.get("normal_seconds", seconds)
        try:
            parsed = datetime.strptime(day, "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("invalid_watch_time")
        fields = session_fields(data)
        if (parsed.strftime("%Y-%m-%d") != day or type(seconds) is not int or not 0 <= seconds <= 60
                or type(normal_seconds) is not int or not 0 <= normal_seconds <= 120
                or (seconds == 0 and normal_seconds == 0)):
            raise ValueError("invalid_watch_time")
        with archive.db() as db:
            db.execute("""INSERT INTO watch_time(day,seconds,normal_seconds) VALUES (?,?,?)
                ON CONFLICT(day) DO UPDATE SET seconds=MIN(86400,watch_time.seconds+excluded.seconds),
                    normal_seconds=MIN(172800,watch_time.normal_seconds+excluded.normal_seconds)""",
                (day, seconds, normal_seconds))
            record_session(db, fields, day, seconds, normal_seconds, False)
        return jsonify(ok=True)

    @app.post("/api/watch-video")
    def record_watched_video():
        data = local_change()
        day, video_id, completed = data.get("day"), data.get("video_id"), data.get("completed", False)
        try:
            parsed = datetime.strptime(day, "%Y-%m-%d")
        except (TypeError, ValueError):
            raise ValueError("invalid_watch_time")
        if (parsed.strftime("%Y-%m-%d") != day or not isinstance(video_id, str) or type(completed) is not bool
                or not collector.VIDEO_ID.fullmatch(video_id)):
            raise ValueError("invalid_watch_time")
        fields = session_fields(data)
        if fields is not None and fields["video_id"] != video_id:
            raise ValueError("invalid_watch_time")
        with archive.db() as db:
            archive.ready_video(db, video_id)
            db.execute("""INSERT INTO watch_video_day(day,video_id,completed) VALUES (?,?,?)
                ON CONFLICT(day,video_id) DO UPDATE SET completed=MAX(watch_video_day.completed,excluded.completed)""",
                (day, video_id, int(completed)))
            record_session(db, fields, day, 0, 0, completed)
        return jsonify(ok=True)

    @app.get("/api/history")
    def watch_history():
        try:
            page = int(request.args.get("page", "0"))
        except ValueError:
            raise ValueError("invalid_history")
        if not 0 <= page <= 100000:
            raise ValueError("invalid_history")
        with archive.db() as db:
            rows = db.execute("""SELECT s.day, s.video_id, s.title, s.channel_id, s.channel_name, s.duration, s.end_position,
                    MAX(s.ended_at) AS last, SUM(s.seconds) AS seconds, MAX(s.completed) AS completed, COUNT(*) AS sessions,
                    v.state IS 'ready' AS available, json_extract(v.metadata,'$.thumbnail') AS thumbnail
                FROM watch_session s LEFT JOIN video v ON v.id=s.video_id
                GROUP BY s.day, s.video_id ORDER BY s.day DESC, last DESC LIMIT ? OFFSET ?""",
                (HISTORY_PAGE + 1, page * HISTORY_PAGE)).fetchall()
            items = [dict(row) for row in rows[:HISTORY_PAGE]]
            for item in items:
                item["available"] = bool(item["available"])
                if not item["available"] or not isinstance(item["thumbnail"], str):
                    item["thumbnail"] = None
            return jsonify(items=items, more=len(rows) > HISTORY_PAGE, enabled=history_enabled(db))

    @app.post("/api/history/remove")
    def remove_history_entry():
        data = local_change()
        day, video_id = data.get("day"), data.get("video_id")
        if not valid_day(day) or not isinstance(video_id, str) or not collector.VIDEO_ID.fullmatch(video_id):
            raise ValueError("invalid_history")
        with archive.db() as db:
            db.execute("DELETE FROM watch_session WHERE day=? AND video_id=?", (day, video_id))
        return jsonify(ok=True)

    @app.post("/api/history/clear")
    def clear_history():
        data = local_change()
        since = data.get("since")
        with archive.db() as db:
            if since is None:
                db.execute("DELETE FROM watch_session")
            else:
                if not valid_day(since):
                    raise ValueError("invalid_history")
                db.execute("DELETE FROM watch_session WHERE day>=?", (since,))
        return jsonify(ok=True)

    @app.put("/api/history/setting")
    def history_setting():
        enabled = local_change().get("enabled")
        if type(enabled) is not bool:
            raise ValueError("invalid_history")
        with archive.db() as db:
            db.execute("INSERT INTO app_option(key,value) VALUES('watch_history',?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                       ("on" if enabled else "off",))
        return jsonify(enabled=enabled)

    @app.get("/api/statistics/library")
    def library_statistics():
        return jsonify(archive.library_summary())

    @app.get("/api/statistics/insights")
    def statistics_insights():
        with archive.db() as db:
            days = [row["day"] for row in db.execute("SELECT day FROM watch_time WHERE seconds>0 ORDER BY day")]
            hours = [0] * 24
            weekdays = [0] * 7
            for row in db.execute("SELECT hour, SUM(seconds) AS seconds FROM watch_session GROUP BY hour"):
                hours[row["hour"]] = row["seconds"]
            for row in db.execute("SELECT weekday, SUM(seconds) AS seconds FROM watch_session GROUP BY weekday"):
                weekdays[row["weekday"]] = row["seconds"]
            # Names come from the channel as it is now, or from the newest copy when it was deleted.
            channels = [dict(row) for row in db.execute("""SELECT COALESCE(s.channel_id,'') AS channel_id,
                    COALESCE(c.name,(SELECT x.channel_name FROM watch_session x WHERE x.channel_id IS s.channel_id
                        ORDER BY x.ended_at DESC, x.rowid DESC LIMIT 1)) AS name,
                    SUM(s.seconds) AS seconds, COUNT(DISTINCT s.video_id) AS videos
                FROM watch_session s LEFT JOIN channel c ON c.id=s.channel_id
                GROUP BY COALESCE(s.channel_id,'') HAVING SUM(s.seconds)>0 ORDER BY seconds DESC LIMIT 5""")]
            rewatched = [dict(row) for row in db.execute("""SELECT s.video_id, (SELECT x.title FROM watch_session x
                    WHERE x.video_id=s.video_id ORDER BY x.ended_at DESC, x.rowid DESC LIMIT 1) AS title, COUNT(DISTINCT s.day) AS days
                FROM watch_session s GROUP BY s.video_id HAVING COUNT(DISTINCT s.day)>1
                ORDER BY days DESC, MAX(s.ended_at) DESC LIMIT 5""")]
            totals = db.execute("""SELECT COUNT(*) AS sessions, COALESCE(SUM(seconds),0) AS seconds FROM watch_session""").fetchone()
            completion = db.execute("""SELECT AVG(MIN(1.0, final / duration)) FROM (
                    SELECT video_id, duration, MAX(CASE WHEN completed=1 THEN duration ELSE end_position END) AS final
                    FROM watch_session WHERE duration>0 GROUP BY video_id)""").fetchone()[0]
            enabled = history_enabled(db)
        parsed = [datetime.strptime(day, "%Y-%m-%d").date() for day in days]
        longest = run = 0
        for index, day in enumerate(parsed):
            run = run + 1 if index and (day - parsed[index - 1]).days == 1 else 1
            longest = max(longest, run)
        return jsonify(longest_streak=longest, days_watched=len(parsed), by_hour=hours, by_weekday=weekdays,
                       top_channels=channels, rewatched=rewatched, sessions=totals["sessions"],
                       average_completion=None if completion is None else round(completion, 3), history_enabled=enabled,
                       streak_days=days)

    @app.put("/api/settings")
    def save_settings():
        prefs = preferences(body())
        with archive.db() as db:
            db.execute("UPDATE settings SET prefs=? WHERE id=1", (encode(prefs),))
        archive.next_retention_check = 0
        archive.expire_badges()
        return jsonify(prefs)

    @app.get("/api/system")
    def system_status():
        with archive.db() as db:
            events = [dict(row) for row in db.execute("SELECT * FROM system_event ORDER BY id DESC LIMIT 50")]
        return jsonify(yt_dlp=archive.dependency_status(), events=events,
                       maintenance_pending=archive.pending_maintenance.exists())

    @app.post("/api/system/library/check")
    def check_library():
        repair = local_change().get("repair", False)
        if type(repair) is not bool:
            raise ValueError("invalid_preferences")
        return jsonify(archive.start_library_check(repair)), 202

    @app.get("/api/system/library/check")
    def library_check_status():
        return jsonify(archive.library_check_status())

    @app.get("/api/system/backup")
    def backup_catalog():
        def download():
            with archive.db() as db:
                yield from catalog_backup.export_lines(db)

        return Response(download(), mimetype="application/x-ndjson",
                        headers={"Content-Disposition": "attachment; filename=gridtube-backup.jsonl",
                                 "Cache-Control": "no-store"})

    @app.post("/api/system/backup/preview")
    def preview_backup():
        check_origin()
        request.max_content_length = 512 * 1024 ** 2
        upload = request.files.get("backup")
        if upload is None:
            raise ValueError("backup_invalid")
        return jsonify(archive.preview_backup(upload.stream))

    @app.post("/api/system/backup/restore")
    def restore_backup():
        data = local_change()
        redownload = data.get("redownload_missing", False)
        if type(redownload) is not bool:
            raise ValueError("backup_invalid")
        return prepare_system_change({"action": "restore", "token": data.get("token"), "redownload_missing": redownload})

    @app.get("/api/system/full-backups")
    def full_backups():
        return jsonify(archive.full_backup_status())

    @app.post("/api/system/full-backups")
    def create_full_backup():
        local_change()
        archive.start_full_backup()
        return jsonify(ok=True), 202

    @app.post("/api/system/full-backups/cancel")
    def cancel_full_backup():
        local_change()
        archive.cancel_full_job()
        return jsonify(ok=True)

    @app.post("/api/system/full-backups/<name>/restore")
    def restore_full_backup(name):
        local_change()
        archive.start_full_restore(name)
        return jsonify(ok=True), 202

    @app.post("/api/takeout/preview")
    def preview_takeout():
        check_origin()
        request.max_content_length = 1024 ** 3
        uploads = request.files.getlist("files")
        if not uploads or len(uploads) > 500:
            raise ValueError("takeout_empty")
        return jsonify(archive.preview_takeout((upload.filename or "", upload.stream) for upload in uploads))

    @app.post("/api/takeout/import")
    def import_takeout():
        data = local_change()
        options = {key: data.get(key, False) for key in ("channels", "auto", "history_watched", "history_download")}
        playlists = data.get("playlists", [])
        if (any(type(value) is not bool for value in options.values()) or not isinstance(playlists, list)
                or len(playlists) > 2000 or not all(isinstance(key, str) for key in playlists)):
            raise ValueError("takeout_invalid")
        result = archive.import_takeout(data.get("token"), {**options, "playlists": playlists})
        queued = result.pop("queued_ids", [])
        if workers:
            for video_id in queued:
                archive.titles.submit(archive.lookup_download_title, video_id)
        return jsonify(result)

    @app.delete("/api/system/full-backups/<name>")
    def delete_full_backup(name):
        local_change()
        archive.delete_full_backup(name)
        return jsonify(ok=True)

    @app.get("/api/system/backup/status/<token>")
    def backup_restore_status(token):
        archive.backup_candidate(token)
        with archive.db() as db:
            result = db.execute("""SELECT code FROM system_event WHERE area='system' AND detail=?
                AND code IN ('backup_restored','backup_restore_failed') ORDER BY id DESC LIMIT 1""", (token,)).fetchone()
        if result:
            return jsonify(status="verified" if result["code"] == "backup_restored" else "failed")
        return jsonify(status="pending" if archive.pending_maintenance.exists() else "unknown")

    @app.post("/api/system/reset")
    def reset_data():
        data = local_change()
        disk = data.get("disk")
        if type(disk) is not bool or data.get("confirmation") != ("RESET MEDIA" if disk else "RESET"):
            raise ValueError("reset_confirmation_invalid")
        return prepare_system_change({"action": "reset", "disk": disk})

    @app.post("/api/system/yt-dlp")
    def update_yt_dlp():
        local_change()
        if not archive.dependency_lock.acquire(blocking=False):
            return jsonify(error="dependency_busy"), 409
        if archive.pending_maintenance.exists():
            archive.dependency_lock.release()
            return jsonify(error="maintenance_pending"), 409
        threading.Thread(target=archive.update_dependency, daemon=True, name="yt-dlp-update").start()
        return jsonify(ok=True), 202

    @app.post("/api/system/yt-dlp/restart")
    def restart_yt_dlp():
        local_change()
        status = archive.dependency_status()
        if not status["can_restart"] or not status["pending"] or not archive.dependency_lock.acquire(blocking=False):
            return jsonify(error="restart_unavailable"), 409
        if archive.pending_maintenance.exists():
            archive.dependency_lock.release()
            return jsonify(error="maintenance_pending"), 409
        restart_process()
        return jsonify(ok=True), 202

    @app.post("/api/scans")
    def start_scan():
        source, _ = collector.youtube_url(body().get("url"), "channel")
        with archive.db() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT state FROM scan WHERE source=?", (source,)).fetchone()
            if row and row["state"] == "loading":
                return jsonify(source=source)
            db.execute("""INSERT INTO scan (source,state) VALUES (?,'loading')
                          ON CONFLICT(source) DO UPDATE SET state='loading',error=NULL""", (source,))
        archive.catalog.submit(archive.scan_source, source)
        return jsonify(source=source)

    @app.post("/api/scans/playlists")
    def start_playlist_scan():
        data = body()
        source, _ = collector.youtube_url(data.get("source"), "channel")
        key = data.get("playlist")
        with archive.db() as db:
            db.execute("BEGIN IMMEDIATE")
            scan = db.execute("SELECT playlists_state FROM scan WHERE source=?", (source,)).fetchone()
            if not scan:
                abort(404)
            force = data.get("force") is True
            if key:
                if not isinstance(key, str) or not collector.PLAYLIST_ID.fullmatch(key):
                    raise ValueError("invalid_selection")
                row = db.execute("SELECT state FROM source_playlist WHERE source=? AND id=?", (source,key)).fetchone()
                if not row:
                    abort(404)
                if row["state"] == "loading" or (row["state"] == "ready" and not force):
                    return jsonify(ok=True)
                db.execute("UPDATE source_playlist SET state='loading',error=NULL WHERE source=? AND id=?", (source,key))
            else:
                if scan["playlists_state"] == "loading" or (scan["playlists_state"] == "ready" and not force):
                    return jsonify(ok=True)
                db.execute("UPDATE scan SET playlists_state='loading' WHERE source=?", (source,))
        if key:
            archive.playlist_worker.submit(archive.scan_playlist, source,key)
        else:
            archive.playlist_worker.submit(archive.discover_playlists, source)
        return jsonify(ok=True)

    @app.get("/api/channels/<channel_id>/youtube-playlists")
    def channel_youtube_playlists(channel_id):
        return jsonify(archive.youtube_playlists(channel_id))

    @app.post("/api/channels/<channel_id>/youtube-playlists/refresh")
    def refresh_youtube_playlists(channel_id):
        local_change()
        with archive.db() as db:
            channel = archive.channel(db, channel_id)
            if not channel["source"]:
                raise ValueError("channel_without_source")
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT OR IGNORE INTO scan (source,name,state) VALUES (?,?,'stale')", (channel["source"], channel["name"]))
            if db.execute("SELECT playlists_state FROM scan WHERE source=?", (channel["source"],)).fetchone()[0] == "loading":
                return jsonify(ok=True)
            db.execute("UPDATE scan SET playlists_state='loading' WHERE source=?", (channel["source"],))
        archive.playlist_worker.submit(archive.discover_playlists, channel["source"], True)
        return jsonify(ok=True), 202

    @app.post("/api/channels/<channel_id>/youtube-playlists/<youtube_id>/pin")
    def pin_youtube_playlist(channel_id, youtube_id):
        local_change()
        return jsonify(id=archive.pin_youtube_playlist(channel_id, youtube_id))

    @app.delete("/api/channels/<channel_id>/youtube-playlists/<youtube_id>/pin")
    def unpin_youtube_playlist(channel_id, youtube_id):
        local_change()
        archive.unpin_youtube_playlist(channel_id, youtube_id)
        return jsonify(ok=True)

    @app.get("/api/scans")
    def scan_results():
        source = request.args.get("source", "")
        query = request.args.get("q", "").strip()
        rule = checked_rule(request.args.get("rule", ""))
        kind = request.args.get("kind", "all")
        key = request.args.get("playlist")
        page = max(1, min(1000000, request.args.get("page", 1, type=int)))
        limit = min(50000, max(1, request.args.get("limit", 40, type=int)))
        with archive.db() as db:
            scan = db.execute("SELECT * FROM scan WHERE source=?", (source,)).fetchone()
            if not scan:
                abort(404)
            channel = archive.channel(db, request.args.get("channel"))
            if channel and channel["source"] != source:
                raise ValueError("invalid_channel")
            policies = archive.effective(db, channel)
            for name in ("shorts", "lives", "max_duration"):
                if name in request.args:
                    value = request.args[name]
                    if name == "max_duration":
                        try:
                            value = int(value)
                        except ValueError:
                            raise ValueError("invalid_preferences") from None
                    policies.update(preferences({name: value}, partial=True))
            playlist = (db.execute("SELECT * FROM source_playlist WHERE source=? AND id=?", (source,key)).fetchone()
                        if key else None)
            if key and not playlist:
                abort(404)
            clause = "e.source=?"
            args = [source]
            kinds = [kind for kind in ("videos", "shorts", "streams") if collector.content_allowed(kind, policies)]
            clause += f" AND e.kind IN ({','.join('?' for _ in kinds)})"
            args.extend(kinds)
            if policies["max_duration"]:
                clause += " AND e.duration IS NOT NULL AND e.duration<=?"
                args.append(policies["max_duration"] * 60)
            for term in dict.fromkeys(map(collector.title_key, (query, rule))):
                if term:
                    clause += " AND instr(title_key(e.title),?)>0"
                    args.append(term)
            if kind != "all":
                clause += " AND e.kind=?"
                args.append(kind)
            source_join = "entry e"
            order = "e.ordinal,e.id"
            if playlist:
                source_join += " JOIN playlist_entry p ON p.source=e.source AND p.video_id=e.id"
                clause += " AND p.playlist_id=?"
                args.append(key)
                order = "p.ordinal,e.id"
            join = source_join + " LEFT JOIN video v ON v.id=e.id"
            if request.args.get("ids") == "1":
                ids = [row["id"] for row in db.execute(f"SELECT e.id FROM {join} WHERE {clause} AND v.id IS NULL ORDER BY {order}", args)]
                return jsonify(ids=ids)
            count = db.execute(f"SELECT count(*),sum(v.id IS NULL) FROM {join} WHERE {clause}", args).fetchone()
            rows = db.execute(f"""SELECT e.*,v.state AS saved FROM {join} WHERE {clause}
                                 ORDER BY {order} LIMIT ? OFFSET ?""", (*args,limit,limit*(page-1)))
            playlists = [dict(row) for row in db.execute(
                "SELECT id,title,state FROM source_playlist WHERE source=? ORDER BY ordinal,id", (source,))]
            return jsonify(**dict(scan), total=count[0], selectable=count[1] or 0, entries=[dict(row) for row in rows],
                           playlists=playlists, playlist=dict(playlist) if playlist else None)


    @app.post("/api/channels")
    def add_channel():
        data = body()
        source = collector.youtube_url(data["source"], "channel")[0] if data.get("source") else None
        selected = data.get("selected", [])
        if not valid_selection(selected):
            raise ValueError("invalid_selection")
        captured = capture_preferences(data.get("capture_overrides", {}))
        fallback = fallback_choice(data)
        with archive.files_lock, archive.db() as db:
            scan = db.execute("SELECT * FROM scan WHERE source=?", (source,)).fetchone() if source else None
            name = label(data.get("name") or (scan["name"] if scan else None))
            hidden = db.execute("SELECT id FROM channel WHERE source=? AND listed=0", (source,)).fetchone() if source else None
            if hidden:
                # A channel opened from a loose video joins the sidebar when it is added for real.
                db.execute("""UPDATE channel SET name=?,overrides=?,auto=?,title_filter=?,listed=1,next_sync=0,baseline=0
                    WHERE id=?""", (name, encode(preferences(data.get("overrides", {}), partial=True)),
                                    int(data.get("auto") is True), checked_rule(data.get("title_filter", "")), hidden["id"]))
                channel = archive.channel(db, hidden["id"])
            else:
                channel = archive.create_channel(db, name, source,
                                                 preferences(data.get("overrides", {}), partial=True),
                                                 bool(source and data.get("auto") is True),
                                                 checked_rule(data.get("title_filter", "")))
            db.execute("UPDATE channel SET tags=? WHERE id=?", (encode(checked_tags(data.get("tags", []))), channel["id"]))
            if data.get("listed", True) is not True:
                if data["listed"] is not False:
                    raise ValueError("invalid_preferences")
                db.execute("UPDATE channel SET listed=0 WHERE id=?", (channel["id"],))
            if not source and "appearance" in data:
                save_collection_appearance(db, "channel_style", channel["id"], data["appearance"])
            if data.get("description"):
                db.execute("INSERT INTO channel_description VALUES (?,?)",
                           (channel["id"], checked_description(data["description"])))
            prefs = archive.effective(db, channel)
            queued = blocked = 0
            added = []
            for item in dict.fromkeys(selected):
                entry = db.execute("SELECT * FROM entry WHERE source=? AND id=?", (source, item)).fetchone()
                if entry is None:
                    raise ValueError("invalid_selection")
                if not collector.capture_allowed(entry["kind"], prefs, entry["duration"]):
                    blocked += 1
                    continue
                if archive.enqueue(db, entry, channel, {**prefs, **captured}, captured):
                    queued += 1
                    added.append(item)
            if fallback:
                archive.set_resolution_fallback(db, added, fallback)
        archive.changed.set()
        return jsonify(id=channel["id"], queued=queued, blocked=blocked), 201

    @app.post("/api/videos/<video_id>/source-channel")
    def open_source_channel(video_id):
        """The channel page of a loose video's YouTube channel; it is created hidden from the sidebar if needed."""
        local_change()
        with archive.files_lock, archive.db() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
            if row is None:
                abort(404)
            metadata = json.loads(row["metadata"] or "{}")
            source = metadata.get("source_channel_url")
            if not source or collector.youtube_url(source, "channel")[0] != source:
                raise ValueError("source_channel_unknown")
            existing = db.execute("SELECT id FROM channel WHERE source=?", (source,)).fetchone()
            if existing:
                return jsonify(id=existing["id"], created=False)
            profile = db.execute("SELECT profile FROM channel_profile WHERE source=?", (source,)).fetchone()
            name = (json.loads(profile["profile"]).get("name") if profile else None) or metadata.get("source_channel") or source
            channel = archive.create_channel(db, label(str(name)[:100]), source, {}, False)
            db.execute("UPDATE channel SET listed=0 WHERE id=?", (channel["id"],))
        return jsonify(id=channel["id"], created=True), 201

    @app.post("/api/channels/order")
    def reorder_channels():
        data = local_change()
        with archive.db() as db:
            archive.reorder_sidebar(db, "channel", data.get("id"), data.get("before"), data.get("after"))
        return jsonify(ok=True)

    @app.post("/api/playlists/order")
    def reorder_playlists():
        data = local_change()
        with archive.db() as db:
            archive.reorder_sidebar(db, "playlist", data.get("id"), data.get("before"), data.get("after"))
        return jsonify(ok=True)

    @app.put("/api/channels/<channel_id>")
    def update_channel(channel_id):
        data = body()
        with archive.files_lock, archive.db() as db:
            channel = archive.channel(db, channel_id)
            if "tags" in data:
                db.execute("UPDATE channel SET tags=? WHERE id=?", (encode(checked_tags(data["tags"])), channel_id))
            auto = int(bool(channel["source"]) and data.get("auto") is True)
            db.execute("""UPDATE channel SET name=?,overrides=?,auto=?,
                          next_sync=CASE WHEN auto<>? THEN 0 ELSE next_sync END,
                          baseline=CASE WHEN auto<>? THEN 0 ELSE baseline END WHERE id=?""",
                       (label(data.get("name")), encode(preferences(data.get("overrides", {}), partial=True)),
                        auto, auto, auto, channel_id))
            if "title_filter" in data:
                db.execute("UPDATE channel SET title_filter=? WHERE id=?",
                           (checked_rule(data["title_filter"]), channel_id))
            if "listed" in data:
                if type(data["listed"]) is not bool:
                    raise ValueError("invalid_preferences")
                db.execute("UPDATE channel SET listed=? WHERE id=?", (int(data["listed"]), channel_id))
            if "description" in data:
                db.execute("""INSERT INTO channel_description VALUES (?,?) ON CONFLICT(channel_id)
                    DO UPDATE SET description=excluded.description""", (channel_id, checked_description(data["description"])))
            if "source" in data:
                source = collector.youtube_url(data["source"], "channel")[0] if data["source"] else None
                if source != channel["source"]:
                    db.execute("UPDATE channel SET source=?,next_sync=0,baseline=0,auto=? WHERE id=?",
                               (source, int(bool(source) and data.get("auto") is True), channel_id))
                    db.execute("DELETE FROM seen WHERE channel_id=?", (channel_id,))
                    if source:
                        archive.catalog.submit(archive.refresh_profile, source)
            current = archive.channel(db, channel_id)
            if current["source"]:
                db.execute("DELETE FROM channel_style WHERE id=?", (channel_id,))
            elif "appearance" in data:
                save_collection_appearance(db, "channel_style", channel_id, data["appearance"])
        return jsonify(ok=True)

    @app.post("/api/channels/<channel_id>/profile")
    def refresh_channel_profile(channel_id):
        check_origin()
        with archive.db() as db:
            row = archive.channel(db, channel_id)
        if not row["source"]:
            abort(404)
        data = body() if request.is_json else {}
        queued = archive.schedule_profile(row["source"], requested_profile_locale(), data.get("force") is True)
        return jsonify(ok=True, queued=queued), 202

    @app.get("/source-branding/<video_id>/<asset>")
    def source_image(video_id, asset):
        with archive.db() as db:
            video = archive.ready_video(db, video_id)
            metadata = json.loads(video["metadata"])
            row = db.execute("SELECT * FROM channel_profile WHERE source=?",
                             (metadata.get("source_channel_url"),)).fetchone()
        if not row:
            abort(404)
        profile = json.loads(row["profile"])
        if asset != profile.get("avatar"):
            abort(404)
        return send_from_directory(archive.branding / row["asset_key"], asset, conditional=True)

    @app.get("/branding/<channel_id>/<asset>")
    def channel_image(channel_id, asset):
        with archive.db() as db:
            channel = archive.channel(db, channel_id)
            row = db.execute("SELECT * FROM channel_profile WHERE source=?", (channel["source"],)).fetchone()
        if not row:
            abort(404)
        profile = json.loads(row["profile"])
        if asset not in (profile.get("avatar"), profile.get("banner")):
            abort(404)
        return send_from_directory(archive.branding / row["asset_key"], asset, conditional=True)

    @app.post("/api/channels/<channel_id>/queue")
    def queue_selection(channel_id):
        data = body()
        selected = data.get("selected")
        if not valid_selection(selected):
            raise ValueError("invalid_selection")
        captured = capture_preferences(data.get("capture_overrides", {}))
        fallback = fallback_choice(data)
        with archive.files_lock, archive.db() as db:
            channel = archive.channel(db, channel_id)
            prefs = archive.effective(db, channel)
            count = blocked = 0
            added = []
            for item in dict.fromkeys(selected):
                entry = db.execute("SELECT * FROM entry WHERE source=? AND id=?", (channel["source"], item)).fetchone()
                if not entry:
                    raise ValueError("invalid_selection")
                if not collector.capture_allowed(entry["kind"], prefs, entry["duration"]):
                    blocked += 1
                    continue
                if archive.enqueue(db, entry, channel, {**prefs, **captured}, captured):
                    count += 1
                    added.append(item)
            if fallback:
                archive.set_resolution_fallback(db, added, fallback)
        archive.changed.set()
        return jsonify(queued=count, blocked=blocked)

    @app.post("/api/videos/resolution")
    def choose_resolution():
        data = local_change()
        choice, ids, everything = data.get("quality"), data.get("ids"), data.get("all") is True
        if (not isinstance(choice, str) or choice not in CHOICES["quality"] | {"below", "above"}
                or not everything and (not ids or not valid_selection(ids))):
            raise ValueError("invalid_resolution_choice")
        changed = skipped = 0
        with archive.files_lock, archive.db() as db:
            db.execute("BEGIN IMMEDIATE")
            if everything:
                rows = db.execute("SELECT * FROM video WHERE state='failed' AND error='resolution_choice'").fetchall()
            else:
                rows = db.execute("""SELECT * FROM video WHERE state IN ('queued','failed')
                    AND id IN (SELECT value FROM json_each(?))""", (encode(ids),)).fetchall()
            for row in rows:
                prefs, overrides = json.loads(row["prefs"]), json.loads(row["capture_overrides"])
                offered = None
                if row["error"] == "resolution_choice":
                    # A listing made after the attempt is newer than the one the attempt stored.
                    cached = archive.resolution_cache.get(row["id"])
                    offered = (cached[1] if cached and cached[0] > timestamp()
                               else json.loads(row["metadata"] or "{}").get("offered_resolutions"))
                quality = picked_resolution(choice, prefs.get("quality"), offered)
                if quality is None:
                    skipped += 1
                    continue
                prefs["quality"] = overrides["quality"] = quality
                db.execute("""UPDATE video SET state='queued',error=NULL,percent=0,progress_phase=NULL,
                    progress_estimated=0,prefs=?,capture_overrides=? WHERE id=?""",
                           (encode(prefs), encode(overrides), row["id"]))
                changed += 1
        archive.changed.set()
        return jsonify(changed=changed, skipped=skipped)

    @app.post("/api/resolutions")
    def video_resolutions():
        url, video_id = collector.youtube_url(body().get("url"), "video")
        try:
            resolutions = archive.offered_resolutions(url, video_id)
        except Exception as exc:
            logging.warning("Could not list the resolutions of %s: %s", video_id, exc)
            return jsonify(error="resolutions_unavailable"), 502
        return jsonify(id=video_id, resolutions=resolutions)

    @app.post("/api/downloads")
    def queue_url():
        data = body()
        url, video_id = collector.youtube_url(data.get("url"), "video")
        overrides = capture_preferences(data.get("overrides", {}))
        fallback = fallback_choice(data)
        kind = "shorts" if "/shorts/" in url else "streams" if "/live/" in data.get("url", "") else "videos"
        with archive.files_lock, archive.db() as db:
            channel = archive.channel(db, data.get("channel"))
            prefs = {**archive.effective(db, channel), **overrides}
            existing = db.execute("SELECT * FROM video WHERE id=?", (video_id,)).fetchone()
            if existing and existing["state"] in {"ready", "queued", "running", "cancelling"}:
                return jsonify(id=video_id, queued=0)
            if existing and existing["kind"] in {"shorts", "streams"}:
                kind = existing["kind"]
            if kind in {"shorts", "streams"}:
                collector.require_content_allowed(kind, prefs)
            queued = archive.enqueue(db, {"id": video_id, "url": url, "title": video_id, "kind": kind},
                                     channel, prefs, overrides, defer_kind=kind == "videos")
            if not queued:
                queued = db.execute("""UPDATE video SET state='queued',percent=0,error=NULL,
                    progress_phase=NULL,progress_estimated=0,title=CASE WHEN title=url THEN id ELSE title END,url=?,kind=?,
                    channel_id=?,prefs=?,capture_overrides=? WHERE id=? AND state='failed'""",
                                    (url, kind, channel["id"] if channel else None, encode(prefs),
                                     encode(overrides), video_id)).rowcount
                if not queued and db.execute("SELECT 1 FROM video WHERE id=? AND state='removed'", (video_id,)).fetchone():
                    return jsonify(error="restore_removed_first"), 409
            if queued and fallback:
                archive.set_resolution_fallback(db, [video_id], fallback)
        archive.changed.set()
        if workers and queued:
            archive.titles.submit(archive.lookup_download_title, video_id)
        return jsonify(id=video_id, queued=queued)

    @app.post("/api/playlist-downloads/preview")
    def preview_loose_playlist():
        playlist_id = collector.playlist_link(body().get("url"))
        listing = archive.read_loose_playlist(playlist_id, fresh=True)
        with archive.db() as db:
            states = archive.loose_playlist_states(db, listing["videos"])
            linked = db.execute("""SELECT p.id,p.name FROM playlist_link l JOIN playlist p ON p.id=l.playlist_id
                WHERE l.source=? AND l.youtube_id=?""", (LOOSE_PLAYLIST_SOURCE + playlist_id, playlist_id)).fetchone()
        entries = [{"id": video["id"], "title": video["title"], "duration": video["duration"], "kind": video["kind"],
                    "state": states[video["id"]]} for video in listing["videos"]]
        totals = {state: sum(entry["state"] == state for entry in entries) for state in ("ready", "queued", "removed", "missing")}
        return jsonify(id=playlist_id, title=listing["title"], entries=entries, total=len(entries), **totals,
                       playlist=dict(linked) if linked else None)

    @app.post("/api/playlist-downloads")
    def queue_loose_playlist():
        data = body()
        playlist_id = collector.playlist_link(data.get("url"))
        overrides = capture_preferences(data.get("overrides", {}))
        return jsonify(archive.download_loose_playlist(playlist_id, data.get("channel"), overrides, fallback_choice(data)))

    @app.post("/api/queue/pause")
    def pause_queue():
        paused = local_change().get("paused")
        if type(paused) is not bool:
            raise ValueError("invalid_preferences")
        archive.pause_queue(paused)
        return jsonify(paused=paused)

    @app.post("/api/queue/cancel")
    def cancel_queue():
        local_change()
        return jsonify(archive.cancel_queue())

    @app.post("/api/queue/retry")
    def retry_queue():
        local_change()
        return jsonify(archive.retry_failed())

    @app.delete("/api/downloads/<video_id>")
    def cancel_download(video_id):
        local_change()
        return jsonify(cancelling=archive.cancel_download(video_id))

    @app.post("/api/order")
    def move_in_order():
        data = local_change()
        return jsonify(position=archive.move_in_order(data.get("scope"), data.get("video_id"), data.get("before"),
                                                      data.get("after"), data.get("to"), data.get("base", "manual")))

    @app.get("/api/videos")
    def videos():
        state = request.args.get("state", "ready")
        scope = request.args.get("scope", "")
        term = request.args.get("q", "").strip()
        summary = request.args.get("summary") == "1"
        kind = request.args.get("kind", "all")
        if kind not in {"all", "videos", "shorts", "streams"}:
            raise ValueError("invalid_content_kind")
        excluded = set(request.args.getlist("exclude_kind"))
        if not excluded <= {"shorts", "streams"}:
            raise ValueError("invalid_content_kind")
        filters = set(request.args.getlist("filter"))
        if not filters <= {"new", "today", "week", "unwatched", "progress"}:
            raise ValueError("invalid_filter")
        states = {"jobs": ("queued", "running", "failed", "cancelling"), "removed": ("removed",),
                  "library": ("ready", "queued", "running", "failed", "cancelling")}.get(state, ("ready",))
        params = list(states)
        where = f"state IN ({','.join('?' for _ in states)})"
        if scope == "ignored":
            where += " AND ignored=1"
        elif state not in {"jobs", "removed"}:
            where += " AND ignored=0"
        if term:
            where += " AND instr(fold(title),?)>0"
            params.append(term.casefold())
        if kind != "all":
            where += " AND kind=?"
            params.append(kind)
        for excluded_kind in sorted(excluded):
            where += " AND kind<>?"
            params.append(excluded_kind)
        sort = request.args.get("sort", "newest")
        order_params = []
        if sort == "manual" and ORDER_SCOPE.fullmatch(scope) and state != "jobs":
            order, order_params = MANUAL_ORDER, [scope, scope]
        else:
            # Manual order belongs to a playlist or channel page; elsewhere the newest come first.
            order = publication_order("newest" if sort == "manual" else sort)
        if state == "jobs":
            order = "created DESC,rowid DESC"
        if "unwatched" in filters:
            where += " AND watched=0"
        if "progress" in filters:
            where += " AND (state IN ('queued','running','cancelling') OR (state='ready' AND position>0 AND watched=0))"
        if filters & {"today", "week"}:
            try:
                today = datetime.strptime(request.args.get("today", time.strftime("%Y%m%d")), "%Y%m%d").date()
            except ValueError:
                raise ValueError("invalid_filter") from None
            start = today if "today" in filters else today - timedelta(days=today.weekday())
            where += f" AND {PUBLICATION_DATE} BETWEEN ? AND ?"
            params.extend((start.strftime("%Y%m%d"), today.strftime("%Y%m%d")))
        if scope == "inbox":
            # Unfiled holds videos whose channel is not in the sidebar; loose videos of a listed channel show on its page.
            where += """ AND channel_id IS NULL AND (json_extract(metadata,'$.source_channel_url') IS NULL
                OR json_extract(metadata,'$.source_channel_url') NOT IN
                    (SELECT source FROM channel WHERE listed=1 AND source IS NOT NULL))"""
        elif scope == "continue":
            where += " AND position>0"
        elif scope == "watched":
            where += " AND watched=1"
        elif scope.startswith("channel:"):
            # Loose videos from this YouTube channel appear on its page too; they stay in Unfiled.
            where += """ AND (channel_id=? OR (channel_id IS NULL AND json_extract(metadata,'$.source_channel_url')
                IN (SELECT source FROM channel WHERE id=? AND source IS NOT NULL)))"""
            params.extend((scope.split(":", 1)[1], scope.split(":", 1)[1]))
            youtube_playlist = request.args.get("youtube_playlist", "")
            if youtube_playlist:
                if not collector.PLAYLIST_ID.fullmatch(youtube_playlist):
                    raise ValueError("invalid_selection")
                where += """ AND id IN (SELECT e.video_id FROM playlist_entry e JOIN channel c ON c.source=e.source
                    WHERE c.id=? AND e.playlist_id=?)"""
                params.extend((scope.split(":", 1)[1], youtube_playlist))
        elif scope.startswith("playlist:"):
            where += " AND id IN (SELECT video_id FROM playlist_item WHERE playlist_id=?)"
            params.append(scope.split(":", 1)[1])
        tag = request.args.get("channel_tag", "").strip()
        if tag:
            if len(tag) > 32:
                raise ValueError("invalid_tags")
            where += " AND channel_id IN (SELECT c.id FROM channel c,json_each(c.tags) t WHERE t.value=?)"
            params.append(tag)
        playlist_tag = request.args.get("playlist_tag", "").strip()
        if playlist_tag:
            if len(playlist_tag) > 32:
                raise ValueError("invalid_tags")
            where += " AND id IN (SELECT pi.video_id FROM playlist_item pi JOIN playlist p ON p.id=pi.playlist_id, json_each(p.tags) t WHERE t.value=?)"
            params.append(playlist_tag)
        if request.args.get("hide_watched") == "1" and scope != "watched":
            where += " AND watched=0"
        page = min(1000000, max(1, request.args.get("page", 1, type=int)))
        with archive.db() as db:
            db.execute("BEGIN")
            badge_days = archive.defaults(db)["new_badge_days"]
            if "new" in filters:
                where += " AND state='ready' AND unopened_auto=1"
                if badge_days:
                    where += f" AND {DOWNLOAD_DATE}>?"
                    params.append(timestamp() - badge_days * 86400)
            total = db.execute(f"SELECT count(*) FROM video WHERE {where}", params).fetchone()[0]
            rows = db.execute(f"SELECT * FROM video WHERE {where} ORDER BY {order} LIMIT 60 OFFSET ?",
                              (*params, *order_params, 60 * (page - 1)))
            profiles = {}
            videos = [library_video(row, db, profiles, summary, badge_days) for row in rows]
            if state == "jobs":
                failed = db.execute("""SELECT count(*) FROM video WHERE state='failed'
                    AND coalesce(error,'')<>'resolution_choice'""").fetchone()[0]
                return jsonify(total=total, videos=videos, queue={"paused": archive.queue_paused(), "failed": failed})
            return jsonify(total=total, videos=videos)

    @app.delete("/api/videos/<video_id>")
    def remove_video(video_id):
        disk = local_change().get("disk")
        if type(disk) is not bool:
            raise ValueError("invalid_delete_option")
        archive.remove_video(video_id, disk)
        return jsonify(ok=True)

    @app.post("/api/videos/delete")
    def remove_selected_videos():
        data = local_change()
        result = archive.remove_videos(data.get("ids"), data.get("disk"))
        return jsonify(result), 202 if result["pending"] else 200

    @app.get("/api/channels/<collection_id>/delete-preview")
    @app.get("/api/playlists/<collection_id>/delete-preview")
    def collection_delete_preview(collection_id):
        kind = "channel" if request.path.startswith("/api/channels/") else "playlist"
        return jsonify(archive.deletion_preview(kind, collection_id))

    @app.delete("/api/channels/<collection_id>")
    @app.delete("/api/playlists/<collection_id>")
    def remove_collection(collection_id):
        data = local_change()
        kind = "channel" if request.path.startswith("/api/channels/") else "playlist"
        if kind == "playlist" and data.get("playlist_only") is True:
            archive.delete_playlist_only(collection_id)
            return jsonify(pending=False, playlist_only=True)
        result = archive.remove_videos(data.get("ids"), data.get("disk"), (kind, collection_id))
        return jsonify(result), 202 if result["pending"] else 200

    @app.post("/api/videos/<video_id>/restore")
    def restore_video(video_id):
        local_change()
        archive.restore_video(video_id)
        return jsonify(ok=True)

    @app.get("/api/videos/<video_id>/tracks")
    def saved_tracks(video_id):
        with archive.db() as db:
            row = archive.ready_video(db, video_id)
            jobs = [dict(job) for job in db.execute(
                "SELECT kind,code,state,resolved,error,retry_at,attempts FROM track_job WHERE video_id=? ORDER BY rowid",
                (video_id,))]
            for job in jobs:
                job["auto_retry_at"] = automatic_track_retry(job)
                del job["attempts"]
            video = library_video(row, db)
        if workers and (video.get("thumbnail_source") != "youtube"
                        or not video.get("audio_label_source") or not video.get("source_profile")):
            archive.schedule_video_origin(video_id)
        return jsonify(video=video, jobs=jobs)

    @app.post("/api/videos/<video_id>/tracks/discover")
    def discover_tracks(video_id):
        with archive.db() as db:
            row = archive.ready_video(db, video_id)
        try:
            info = collector.read_tracks(row["url"])
        except Exception as exc:
            return jsonify(error="track_rate_limited" if "429" in str(exc) else "track_failed"), 502
        with archive.files_lock, archive.db() as db:
            current = archive.ready_video(db, video_id)
            metadata = json.loads(current["metadata"])
            for field, value in collector.video_metadata(info).items():
                if value:
                    metadata[field] = value
            archive.save_video_metadata(db, current, metadata)
        return jsonify(collector.available_tracks(info))

    @app.post("/api/videos/<video_id>/tracks")
    def download_track(video_id):
        data = body()
        kind, code = data.get("kind"), data.get("code")
        if kind not in ("audio", "subtitle") or not isinstance(code, str) or not collector.LANGUAGE_TAG.fullmatch(code):
            raise ValueError("invalid_track")
        with archive.db() as db:
            row = archive.ready_video(db, video_id)
            metadata = json.loads(row["metadata"])
            saved = metadata.get("audio_tracks", {}) if kind == "audio" else metadata.get("subtitles", {})
            if code in saved or (kind == "audio" and code.casefold() == (metadata.get("audio") or "").casefold()):
                return jsonify(queued=False)
            retry = db.execute("SELECT retry_at FROM track_job WHERE video_id=? AND kind=? AND code=?",
                               (video_id, kind, code)).fetchone()
            if retry and retry["retry_at"] > timestamp():
                return jsonify(error="track_rate_limited"), 429
            if data.get("retry") is True:
                cursor = db.execute("""UPDATE track_job SET state='queued',error=NULL,retry_at=0,attempts=0
                    WHERE video_id=? AND kind=? AND code=? AND state='failed'""", (video_id, kind, code))
            else:
                cursor = db.execute("""INSERT INTO track_job (video_id,kind,code,allow_auto,exact,state)
               VALUES (?,?,?,1,1,'queued') ON CONFLICT(video_id,kind,code) DO UPDATE
               SET state='queued',allow_auto=1,exact=1,resolved=NULL,error=NULL,retry_at=0,attempts=0 WHERE track_job.state='failed'""",
                          (video_id, kind, code))
        archive.changed.set()
        return jsonify(queued=bool(cursor.rowcount))

    @app.delete("/api/videos/<video_id>/tracks/<kind>/<code>")
    def remove_track(video_id, kind, code):
        saved = local_change().get("saved")
        if (kind not in {"audio", "subtitle"} or not collector.LANGUAGE_TAG.fullmatch(code)
                or not collector.VIDEO_ID.fullmatch(video_id) or type(saved) is not bool):
            raise ValueError("invalid_track")
        try:
            return jsonify(removed=archive.remove_track(video_id, kind, code, saved))
        except (OSError, sqlite3.Error):
            logging.exception("Could not delete an audio or subtitle track")
            return jsonify(error="track_delete_failed"), 409

    @app.get("/playback/<video_id>/<code>")
    def alternate_playback(video_id, code):
        return archive.playback_variant(video_id, code)

    @app.post("/api/videos/<video_id>/retry")
    def retry(video_id):
        check_origin()
        data = body() if request.is_json else {}
        with archive.files_lock, archive.db() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("""SELECT * FROM video WHERE id=? AND
                (state='failed' OR (state='removed' AND error='external_media_missing'))""", (video_id,)).fetchone()
            if not row:
                abort(404)
            if row["state"] == "removed" and archive.archived_picture_exists(row):
                raise ValueError("external_media_returned")
            archive.requeue_video(db, row, capture_preferences(data["overrides"]) if "overrides" in data else None)
            fallback = fallback_choice(data)
            if fallback:
                archive.set_resolution_fallback(db, [video_id], fallback)
        archive.changed.set()
        if workers and row["title"] in {row["url"], row["id"]}:
            archive.titles.submit(archive.lookup_download_title, video_id)
        return jsonify(ok=True)

    @app.post("/api/videos/<video_id>/redownload")
    def redownload(video_id):
        data = local_change()
        if not collector.VIDEO_ID.fullmatch(video_id):
            abort(404)
        overrides = capture_preferences(data["overrides"]) if "overrides" in data else None
        archive.redownload(video_id, overrides, fallback_choice(data))
        return jsonify(ok=True)

    @app.post("/api/videos/<video_id>/ignored")
    def set_ignored(video_id):
        ignored = local_change().get("ignored")
        if type(ignored) is not bool:
            raise ValueError("invalid_ignored")
        with archive.db() as db:
            archive.ready_video(db, video_id)
            db.execute("UPDATE video SET ignored=? WHERE id=?", (int(ignored), video_id))
        return jsonify(ok=True, ignored=ignored)

    @app.post("/api/videos/<video_id>/watched")
    def set_watched(video_id):
        watched = local_change().get("watched")
        if type(watched) is not bool:
            raise ValueError("invalid_watched")
        with archive.db() as db:
            archive.ready_video(db, video_id)
            db.execute("UPDATE video SET watched=?,unopened_auto=CASE WHEN ? THEN 0 ELSE unopened_auto END WHERE id=?",
                       (int(watched), int(watched), video_id))
        return jsonify(ok=True, watched=watched)

    @app.post("/api/videos/<video_id>/opened")
    def opened(video_id):
        local_change()
        with archive.db() as db:
            archive.ready_video(db, video_id)
            db.execute("UPDATE video SET unopened_auto=0 WHERE id=?", (video_id,))
        return jsonify(ok=True)

    @app.post("/api/videos/<video_id>/progress")
    def progress(video_id):
        position = body().get("position")
        if type(position) not in (int, float) or not math.isfinite(position) or position < 0:
            raise ValueError("invalid_position")
        with archive.db() as db:
            db.execute("UPDATE video SET position=?,watched_at=? WHERE id=? AND state='ready'",
                       (position, timestamp(), video_id))
        return jsonify(ok=True)

    @app.post("/api/videos/<video_id>/move")
    def move(video_id):
        data = body()
        archive.move(video_id, data.get("channel"), data.get("name"))
        return jsonify(ok=True)

    @app.post("/api/videos/move")
    def move_selected():
        data = local_change()
        moved = archive.move_many(data.get("ids"), data.get("channel"), data.get("name"))
        return jsonify(ok=True, moved=moved)

    @app.put("/api/playlists/<playlist_id>/videos")
    def add_selected_to_playlist(playlist_id):
        data = local_change()
        added = archive.add_many_to_playlist(playlist_id, data.get("ids"))
        return jsonify(ok=True, added=added)

    @app.post("/api/playlists")
    def add_playlist():
        data = body()
        video_id = data.get("video")
        if video_id is not None and video_id != "" and (not isinstance(video_id, str) or not collector.VIDEO_ID.fullmatch(video_id)):
            raise ValueError("invalid_selection")
        playlist_id = uuid.uuid4().hex[:10]
        with archive.files_lock:
            with archive.db() as db:
                db.execute("INSERT INTO playlist(id,name,description,tags,ordinal) VALUES (?,?,?,?,?)",
                           (playlist_id, label(data.get("name")),
                            checked_description(data.get("description", "")), encode(checked_tags(data.get("tags", []))),
                            archive.next_ordinal(db, "playlist")))
                if "appearance" in data:
                    save_collection_appearance(db, "playlist_style", playlist_id, data["appearance"], "list")
                if video_id:
                    db.execute("INSERT INTO playlist_item VALUES (?,?)", (playlist_id, video_id))
            archive.refresh_playlist_files([playlist_id])
        return jsonify(id=playlist_id), 201

    @app.put("/api/playlists/<playlist_id>/appearance")
    def update_playlist_appearance(playlist_id):
        data = local_change()
        with archive.db() as db:
            if not db.execute("SELECT 1 FROM playlist WHERE id=?", (playlist_id,)).fetchone():
                abort(404)
            save_collection_appearance(db, "playlist_style", playlist_id, data.get("appearance"), "list")
        return jsonify(ok=True)

    @app.put("/api/playlists/<playlist_id>")
    def update_playlist(playlist_id):
        data = local_change()
        name = label(data.get("name"))
        with archive.files_lock:
            with archive.db() as db:
                row = db.execute("SELECT name,description,tags FROM playlist WHERE id=?", (playlist_id,)).fetchone()
                if not row:
                    abort(404)
                previous_name = row["name"]
                description = checked_description(data.get("description", row["description"]))
                tags = encode(checked_tags(data.get("tags", json.loads(row["tags"] or "[]"))))
                db.execute("UPDATE playlist SET name=?,description=?,tags=? WHERE id=?",
                           (name, description, tags, playlist_id))
                if "appearance" in data:
                    save_collection_appearance(db, "playlist_style", playlist_id, data["appearance"], "list")
            archive.refresh_playlist_files([playlist_id])
            if previous_name != name:
                previous_folder = archive.playlist_directory / f"{collector.safe_name(previous_name)} [{playlist_id}]"
                current_folder = archive.playlist_directory / f"{collector.safe_name(name)} [{playlist_id}]"
                current_manifest = current_folder / "playlist.m3u8"
                if (previous_folder.resolve() == previous_folder and previous_folder.is_dir()
                        and current_manifest.is_file()):
                    (previous_folder / "playlist.m3u8").unlink(missing_ok=True)
                    if not any(previous_folder.iterdir()):
                        previous_folder.rmdir()
        return jsonify(ok=True)

    @app.put("/api/playlists/<playlist_id>/videos/<video_id>")
    def add_to_playlist(playlist_id, video_id):
        with archive.files_lock:
            with archive.db() as db:
                if (not db.execute("SELECT 1 FROM playlist WHERE id=?", (playlist_id,)).fetchone()
                        or not db.execute("SELECT 1 FROM video WHERE id=?", (video_id,)).fetchone()):
                    abort(404)
                db.execute("INSERT OR IGNORE INTO playlist_item VALUES (?,?)", (playlist_id, video_id))
            archive.refresh_playlist_files([playlist_id])
        return jsonify(ok=True)

    @app.delete("/api/playlists/<playlist_id>/videos/<video_id>")
    def remove_from_playlist(playlist_id, video_id):
        with archive.files_lock:
            with archive.db() as db:
                db.execute("DELETE FROM playlist_item WHERE playlist_id=? AND video_id=?", (playlist_id, video_id))
            archive.refresh_playlist_files([playlist_id])
        return jsonify(ok=True)

    @app.get("/api/playlists/<playlist_id>/export")
    def export_playlist(playlist_id):
        return archive.export_playlist(playlist_id, request.args.get("sort", "newest"))

    @app.get("/media/<video_id>/<asset>")
    def media(video_id, asset):
        with archive.files_lock, archive.db() as db:
            row = db.execute("SELECT * FROM video WHERE id=? AND state='ready'", (video_id,)).fetchone()
            if not row:
                abort(404)
            meta = json.loads(row["metadata"])
            if asset not in {meta["filename"], meta.get("thumbnail"), *meta.get("subtitles", {}).values()}:
                abort(404)
            folder = archive.video_bundle(row)
            archive.playlist_asset(folder, asset)
            return send_from_directory(folder, asset, conditional=True)

    return app


# Scripts run only from GridTube's own files, so injected markup cannot execute. Style attributes
# stay allowed for collection colors; i.ytimg.com serves previews of videos not yet downloaded.
CONTENT_SECURITY_POLICY = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
                           "img-src 'self' https://i.ytimg.com; media-src 'self'; connect-src 'self'; "
                           "object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'")


# Standalone YouTube playlists are linked under this source, apart from any channel.
LOOSE_PLAYLIST_SOURCE = "https://www.youtube.com/playlist?list="
QUEUE_PAUSED = "queue-paused"
TAKEOUT_CHANNEL = "https://www.youtube.com/channel/"


def takeout_entry(video_id):
    url = f"https://www.youtube.com/watch?v={video_id}"
    return {"id": video_id, "url": url, "title": url, "kind": "videos"}
SESSION_TOKEN = re.compile(r"[A-Za-z0-9_-]{8,40}")
HISTORY_PAGE = 40


def session_fields(data):
    """Validate the optional viewing-session fields sent with a watch report."""
    if "session" not in data:
        return None
    token, video_id, hour, weekday = (data.get(key) for key in ("session", "video_id", "hour", "weekday"))
    position = data.get("position", 0)
    if (not isinstance(token, str) or not SESSION_TOKEN.fullmatch(token)
            or not isinstance(video_id, str) or not collector.VIDEO_ID.fullmatch(video_id)
            or type(hour) is not int or not 0 <= hour <= 23 or type(weekday) is not int or not 0 <= weekday <= 6
            or type(position) not in (int, float) or not 0 <= position <= 1000000 or math.isnan(position)):
        raise ValueError("invalid_watch_time")
    return {"token": token, "video_id": video_id, "hour": hour, "weekday": weekday, "position": float(position)}


def valid_day(value):
    try:
        return isinstance(value, str) and datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d") == value
    except ValueError:
        return False


def checked_session_row(row):
    """Reject restored history rows that the history page could not render safely."""
    integers = ("hour", "weekday", "started_at", "ended_at", "seconds", "normal_seconds", "duration", "completed")
    if (not isinstance(row["id"], str) or not SESSION_TOKEN.fullmatch(row["id"])
            or not isinstance(row["video_id"], str) or not collector.VIDEO_ID.fullmatch(row["video_id"])
            or not valid_day(row["day"]) or any(type(row[key]) is not int for key in integers)
            or type(row["end_position"]) not in (int, float)
            or not isinstance(row["title"], str) or len(row["title"]) > 1000
            or not isinstance(row["channel_name"], str) or len(row["channel_name"]) > 1000
            or not (row["channel_id"] is None or (isinstance(row["channel_id"], str) and re.fullmatch(r"[a-f0-9]{10}", row["channel_id"])))):
        raise ValueError("backup_invalid")


def history_enabled(db):
    row = db.execute("SELECT value FROM app_option WHERE key='watch_history'").fetchone()
    return row is None or row["value"] != "off"


def record_session(db, fields, day, seconds, normal_seconds, completed):
    """Add to one viewing session. The title and channel are copied so the history outlives the video."""
    if fields is None or not history_enabled(db):
        return
    now = int(time.time())
    video = db.execute("""SELECT v.id, v.title, v.channel_id, COALESCE(c.name,'') AS channel_name,
        CASE WHEN typeof(json_extract(v.metadata,'$.duration')) IN ('integer','real')
             THEN CAST(json_extract(v.metadata,'$.duration') AS INTEGER) ELSE 0 END AS duration
        FROM video v LEFT JOIN channel c ON c.id=v.channel_id WHERE v.id=? AND v.state='ready'""",
        (fields["video_id"],)).fetchone()
    if video is None:
        return
    db.execute("""INSERT INTO watch_session(id,video_id,title,channel_id,channel_name,duration,day,hour,weekday,
            started_at,ended_at,seconds,normal_seconds,end_position,completed)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ON CONFLICT(id) DO UPDATE SET ended_at=excluded.ended_at,
            seconds=MIN(86400,watch_session.seconds+excluded.seconds),
            normal_seconds=MIN(172800,watch_session.normal_seconds+excluded.normal_seconds),
            end_position=excluded.end_position, completed=MAX(watch_session.completed,excluded.completed)
        WHERE watch_session.video_id=excluded.video_id""",
        (fields["token"], video["id"], video["title"], video["channel_id"], video["channel_name"], video["duration"],
         day, fields["hour"], fields["weekday"], now - seconds, now, seconds, normal_seconds,
         fields["position"], int(completed)))


# Waitress settings shared by the container entry point and the stalled-client tests.
SERVER_OPTIONS = {"threads": 16}


if __name__ == "__main__":
    from waitress import serve

    logging.basicConfig(level=logging.INFO)
    # As PID 1 the default SIGTERM action is ignored; exit promptly on docker stop.
    signal.signal(signal.SIGTERM, lambda *_: os._exit(0))
    serve(create_app(), host="0.0.0.0", port=8080, **SERVER_OPTIONS)
