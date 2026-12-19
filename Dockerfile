FROM node:26.15.1-trixie-slim AS javascript
FROM python:3.14.11-slim-trixie
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
# Keep the library in the mounted volumes even when the image runs without Compose.
ENV DATA_DIR=/data ARCHIVE_DIR=/archive
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg ca-certificates \
    && rm -rf /var/lib/apt/lists/*
COPY --from=javascript /usr/local/bin/node /usr/local/bin/node
RUN node --version
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --upgrade pip==26.3.1 \
    && python -m pip install --no-cache-dir -r requirements.txt
COPY app.py collector.py dependencies.py playlist_files.py catalog_backup.py full_backup.py youtube_takeout.py ./
COPY static/ static/
EXPOSE 8080
CMD ["python", "app.py"]
