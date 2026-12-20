# GridTube

English · [Português do Brasil](README.pt-BR.md)

[Latest release](https://github.com/mateusbracosta/GridTube/releases/latest)

GridTube is a self-hosted video library for preserving YouTube videos and watching them offline. Download videos while connected, then browse and play your archive over your local network.

- Browse a channel's videos, Shorts, live archives, and playlists before choosing what to download. Set a title rule and optionally follow new uploads.
- Set **Maximum resolution** globally, by channel, or for a single link. This limit applies to both **Compact** and **Original quality**. Compact finds a smaller variant at the best resolution and frame rate within the limit; Original follows the source's quality preference within the same limit. **Best available (no limit)** removes the resolution cap. The main audio and video streams are copied from YouTube. Some videos lack a resolution on YouTube; a long video may have 360p and 720p but no 480p. By default GridTube does not substitute another one: the video waits in the queue until you choose. **Settings → Downloads → When the resolution is missing** can instead use the nearest resolution below or above for every download; each download form can pick a different choice for that download. When you paste a link, the resolution list shows only what that video offers. When you tick videos in a channel, GridTube checks up to 20 of them and lists only the resolutions they all have, plus **Best available**. In both forms, if your default is missing, the download button stays disabled until you choose. Use **Choose resolution** on a waiting video, **Choose for all**, or select several and use **Change resolution**.
- Save preferred audio and subtitle languages, chosen from every language YouTube offers (named in the interface language). Find and download additional tracks from the player when the source offers them. YouTube may refuse machine-translated subtitles for a while (HTTP 429); the player marks the track as failed and GridTube requests the subtitle again on its own after about 15 minutes, 1 hour, 6 hours and 24 hours, showing when the next attempt is due. You can also retry it yourself.
- Organize videos into channels and playlists. The interface supports English, Brazilian Portuguese, Spanish, German, French, Italian, Russian, Japanese, Korean and Simplified Chinese.
- Add tags to channels and playlists and filter the library by tag. Describe playlists for context. Dark is the default theme; the sun/moon button in the top bar switches to light mode and is remembered in this browser. Interface settings also offer the theme and compact or comfortable cards. Both themes share the same sizes for buttons, fields, headings and filters. On phones, the side menu dims the rest of the screen and closes when you tap outside it; Statistics shows periods in two columns. Optional playlist auto-advance stops at the last item.

## Screenshots

![Library with recently added videos](docs/screenshots/library.png)

![Player with the Up next list](docs/screenshots/player.png)

![Watch statistics and habits](docs/screenshots/statistics.png)

<details>
<summary>Light mode</summary>

<img src="docs/screenshots/light/library.png" alt="Library with recently added videos (light mode)" width="900">

<img src="docs/screenshots/light/library-empty.png" alt="Empty library on first run (light mode)" width="900">

<img src="docs/screenshots/light/player.png" alt="Player with the Up next list (light mode)" width="900">

<img src="docs/screenshots/light/player-theater.png" alt="Player in theater mode (light mode)" width="900">

<img src="docs/screenshots/light/player-settings-menu.png" alt="Player settings menu (light mode)" width="420">

<img src="docs/screenshots/light/statistics.png" alt="Watch statistics and habits (light mode)" width="900">

<img src="docs/screenshots/light/statistics-empty.png" alt="Statistics before watching anything (light mode)" width="900">

<img src="docs/screenshots/light/watched-history.png" alt="Watch history grouped by day (light mode)" width="900">

<img src="docs/screenshots/light/watched-history-empty.png" alt="Empty watch history (light mode)" width="900">

<img src="docs/screenshots/light/ignored-empty.png" alt="Ignored page (light mode)" width="900">

<img src="docs/screenshots/light/unfiled-empty.png" alt="Unfiled page (light mode)" width="900">

<img src="docs/screenshots/light/downloads-queue.png" alt="Download queue in progress (light mode)" width="900">

<img src="docs/screenshots/light/downloads-empty.png" alt="Empty download queue (light mode)" width="900">

<img src="docs/screenshots/light/add-channel.png" alt="Add channel with channel preferences (light mode)" width="900">

<img src="docs/screenshots/light/add-channel-catalog.png" alt="Choosing videos from a channel catalog (light mode)" width="900">

<img src="docs/screenshots/light/settings-downloads.png" alt="Download settings (light mode)" width="900">

<img src="docs/screenshots/light/settings-interface.png" alt="Interface settings (light mode)" width="900">

<img src="docs/screenshots/light/settings-system.png" alt="System settings: backups (light mode)" width="440"> <img src="docs/screenshots/light/settings-system-more.png" alt="System settings: backups, Takeout import, archive check and yt-dlp (light mode)" width="440">

<img src="docs/screenshots/light/language-menu.png" alt="Interface language menu (light mode)" width="420">

</details>

<details>
<summary>Dark mode</summary>

<img src="docs/screenshots/dark/library.png" alt="Library with recently added videos (dark mode)" width="900">

<img src="docs/screenshots/dark/library-unwatched.png" alt="Library before anything was watched (dark mode)" width="900">

<img src="docs/screenshots/dark/library-empty.png" alt="Empty library on first run (dark mode)" width="900">

<img src="docs/screenshots/dark/channel.png" alt="Channel page with banner, profile and videos (dark mode)" width="900">

<img src="docs/screenshots/dark/player.png" alt="Player with the Up next list (dark mode)" width="900">

<img src="docs/screenshots/dark/player-theater.png" alt="Player in theater mode (dark mode)" width="900">

<img src="docs/screenshots/dark/player-settings-menu.png" alt="Player settings menu (dark mode)" width="420">

<img src="docs/screenshots/dark/statistics.png" alt="Watch statistics and habits (dark mode)" width="900">

<img src="docs/screenshots/dark/statistics-empty.png" alt="Statistics before watching anything (dark mode)" width="900">

<img src="docs/screenshots/dark/watched-history.png" alt="Watch history grouped by day (dark mode)" width="900">

<img src="docs/screenshots/dark/watched-history-empty.png" alt="Empty watch history (dark mode)" width="900">

<img src="docs/screenshots/dark/ignored-empty.png" alt="Ignored page (dark mode)" width="900">

<img src="docs/screenshots/dark/unfiled-empty.png" alt="Unfiled page (dark mode)" width="900">

<img src="docs/screenshots/dark/downloads-queue.png" alt="Download queue in progress (dark mode)" width="900">

<img src="docs/screenshots/dark/downloads-empty.png" alt="Empty download queue (dark mode)" width="900">

<img src="docs/screenshots/dark/add-channel-catalog.png" alt="Choosing videos from a channel catalog (dark mode)" width="900">

<img src="docs/screenshots/dark/add-channel-checking-resolutions.png" alt="Checking the selected videos' resolutions (dark mode)" width="900">

<img src="docs/screenshots/dark/settings-downloads.png" alt="Download settings (dark mode)" width="900">

<img src="docs/screenshots/dark/settings-interface.png" alt="Interface settings (dark mode)" width="900">

<img src="docs/screenshots/dark/settings-system.png" alt="System settings: backups (dark mode)" width="440"> <img src="docs/screenshots/dark/settings-system-more.png" alt="System settings: backups, Takeout import, archive check and yt-dlp (dark mode)" width="440">

<img src="docs/screenshots/dark/language-menu.png" alt="Interface language menu (dark mode)" width="420">

</details>

<details>
<summary>Phone and other dialogs</summary>

<img src="docs/screenshots/mobile-library.png" alt="Library on a phone" width="390">

<img src="docs/screenshots/empty-mobile.png" alt="Empty library on a phone" width="390">

<img src="docs/screenshots/mobile-sidebar.png" alt="Sidebar on a phone" width="390">

<img src="docs/screenshots/mobile-settings.png" alt="Settings on a phone" width="390">

<img src="docs/screenshots/mobile-settings-system.png" alt="System settings on a phone" width="390">

<img src="docs/screenshots/mobile-statistics.png" alt="Statistics on a phone" width="390">

<img src="docs/screenshots/options-new-playlist.png" alt="New playlist dialog" width="900">

<img src="docs/screenshots/page-watched-marked.png" alt="Videos marked as watched" width="900">

</details>

Screenshots show public gameplay videos saved in a test library.

## Run with Docker

With Git, Docker and Compose installed, clone the repository and start GridTube.

~~~sh
git clone https://github.com/mateusbracosta/GridTube.git
cd GridTube
docker compose up -d --build --wait
~~~

Open [GridTube](http://localhost:3987). The default bind address is 127.0.0.1. To use it on a trusted local network, set `GRIDTUBE_BIND` to your host's LAN IP address. `GRIDTUBE_PORT` changes the host port. Optional HTTP Basic authentication protects the UI, API and media routes: set a long random `GRIDTUBE_API_KEY` in `.env`; the browser will request credentials (username `gridtube`, password the key). Keep the service behind a trusted network or VPN; use HTTPS through a reverse proxy outside the LAN. The proxy must overwrite `X-Forwarded-Proto` and `X-Forwarded-Host` with the public request values.

Without `GRIDTUBE_API_KEY`, GridTube only answers requests addressed to an IP address, `localhost`, a single-label name or a local suffix (`.local`, `.lan`, `.home.arpa`, `.internal`, `.localhost`). This blocks DNS rebinding from websites. If you open it through another name, list it in `GRIDTUBE_ALLOWED_HOSTS` (comma-separated; a leading dot such as `.example.com` allows subdomains; `*` disables the check). Responses forbid framing and MIME sniffing. The Compose service drops Linux capabilities except file ownership and access overrides and enables `no-new-privileges`. Video byte ranges are streamed by the server's event loop, so players left paused or clients that stop reading cannot tie up the request threads.

Click the GridTube logo to return to the library from another screen. Clicking it while already in the library reloads the page. The red grid-and-play symbol is used in the app and its browser favicon.

### Choose a drive and folder for your videos

Before starting GridTube, create a `.env` file next to `compose.yaml` and set the archive path on the Docker host. Choose the line for your system and replace the example path.

~~~dotenv
# Windows
GRIDTUBE_ARCHIVE_PATH="D:/Geral/GridTube/Videos"
# Linux or Orange Pi (use this instead on Linux)
# GRIDTUBE_ARCHIVE_PATH=/mnt/hd/GridTube/Videos
~~~

Saved videos go in `library/` inside that folder. Working files and playback cache go in `work/` on the same drive. The default archive folder is `./archive`. To migrate an existing installation, run `docker compose stop`, copy the contents of the current archive to the new folder, then set the path and run `docker compose up -d --wait`.

### ARM64 and small servers

The same Compose command builds GridTube on a 64-bit Docker host, including boards such as the Orange Pi Zero 3 running a 64-bit Linux distribution. `uname -m` should report `aarch64` on the board. Serve the library from the board and play it in a browser on your local network. The browser decodes the video and its codec support determines playback compatibility.

Set `GRIDTUBE_PLAYBACK_CACHE_MIB=512` in `.env` if disk space is tight. The default is 4096 MiB. The cache holds temporary versions for alternate audio and keeps the version being prepared even if it exceeds the target. The original files stay in the library. Keeping the archive on a USB drive leaves space on the system card.

## Use the archive

1. Choose **Add channel** to browse a channel or **Download link** to save an individual video or a whole playlist. In **Download link**, pick **Video** or **Playlist**. For a playlist, **Check playlist** lists every video and marks which are already in the library, queued, in **Removed** or still to download; the next button downloads only the missing ones into **Unfiled** (or the chosen channel) and creates a GridTube playlist with all of them. Running it again on the same link updates that playlist instead of creating another, and the playlist page offers **Download new playlist videos**. YouTube mixes (links starting with `RD`) are endless and are refused.
2. In the download options, choose the quality mode, preferred audio language, and subtitles. A channel can override global defaults, and a link can override either.
3. Open a saved video from the library. Click the video surface to play or pause. The settings gear opens a YouTube-style menu: each row shows an icon, a name and the current value (**Theater mode**, **Audio track**, **Subtitles/CC**, **Playback speed**, **Quality**, **Download more languages** and **Keyboard shortcuts**), and rows with › open a submenu with a check mark on the active option and a back button. The saved source track is labeled **Original**; downloaded alternate tracks show their language. The full-width player bar spans the video, with a thin progress bar that thickens on hover and shows the buffered range: play/pause, volume (the slider expands on hover) and duration on the left, in translucent pills; captions, settings, theater mode and fullscreen on the right. In playlists, an autoplay switch appears on the bar. Theater mode is hidden on phone-sized screens. A compact 4K, 2K, FHD or HD badge sits close to the gear when saved resolution metadata supports it; SD videos have no badge. The bar hides during uninterrupted playback and returns on pointer activity or pause. Speed ranges from 0.25× to 2× and is remembered in this browser. Shortcuts include Space/K (play/pause), arrows (5 seconds), J/L (10 seconds), Shift+< / Shift+> (speed), R (1×), M (mute), F (fullscreen), T (theater) and C (captions). Use the settings menu to switch between saved tracks or discover additional tracks while online.

The **Watched** page opens on **History**: every video you play, grouped by day with the newest first, with the time watched, a Finished mark and how many times you came back. Each entry keeps its own copy of the title and channel, so it stays in the history even after you delete the video. Remove one entry with the ✕ button, **Clear history** to wipe it, or **Pause history** to stop recording new plays. Clearing or pausing never touches Statistics, your videos or the watched marks. The other tabs on that page list the videos marked as watched.

The **Autoplay** switch in the player bar, like YouTube's, starts the next suggested video when the current one ends: the next one in the playlist when you opened the video from a playlist, otherwise the next video from the same channel, then the rest of the library. The choice is remembered in this browser.

The home page banner opens on the video you last left off, with its own progress kept, so Play picks up right where you stopped; once there is no such video, it shows the most recently added one instead.

Choose **Statistics** in the sidebar to see watch time and distinct videos watched today, this week, this month and all time, plus how many reached the end. Playback time accumulates while a video plays, regardless of whether you finish it or change playback speed. A separate **At 1× speed** block estimates how long the same watched content would take at normal speed and shows the time saved (or extra time at a slower speed). Durations below one minute appear in seconds instead of as zero minutes. A video is counted after 30 seconds of playback or when playback ends; completion is recorded when the player reaches the end. Statistics are included in the catalog backup. The **Archive** block at the top counts saved videos (with Shorts and live streams), channels and playlists, the total length and how many were watched, and shows the space the archive folder takes and the free space on its disk, in the unit that fits (KB, MB, GB or TB). The size is measured again every few minutes.

The library, channels, Unfiled, playlists, Watched and Ignored have **Videos**, **Shorts** and **Live streams** tabs. Videos is the default. YouTube channels also have a **Playlists** tab listing the playlists the channel published, with their cover and how many of their videos are saved. Open one to see only its saved videos, use **Download the missing ones** (opens the selection already filtered) or **Pin to playlists**: it then appears among the app's playlists and picks up its videos downloaded later. **Unpin** removes only the app playlist; the videos stay in the library. A playlist first downloaded by its link becomes the channel's as soon as the channel lists it, so it never shows twice: pinning it reuses it, and a copy pinned earlier is merged into it when GridTube starts. This tab does not change playlists created in the app. Returning from the player preserves the tab, page and filters. **Newest first / Oldest first** uses the publication date, falling back to capture date; the order is saved in this browser. On playlist and channel pages you can always drag a video onto another to place it before or after it; on a phone or with the keyboard, open the video's **⋯** and use **To the start**, **Move up**, **Move down** or **To the end**. The first move starts from the order on screen (newest or oldest), saves the arrangement and switches to **Manual order**, which appears in the menu from then on. Choosing Newest or Oldest shows that order again and keeps the arrangement for when you pick Manual order; moving a video from Newest or Oldest starts a new arrangement from that order. These pages load more videos as you scroll instead of showing page buttons, so any loaded video can be dragged anywhere. The arrangement is stored in the catalog (and its backup), so it opens the same way on every device. Videos added later go after the arranged ones. Private, deleted and members-only entries of YouTube playlists are left out instead of failing in the queue. The `.m3u8` file of a playlist arranged by hand follows the same order. Tabs filter the display without changing playlist memberships or files.

Each content tab offers **All, New, Today, This week, Unwatched and In progress**. Filters can be combined to narrow results; All clears them. Today and This week use publication dates and the browser's local day, with the week starting on Monday. In progress includes waiting/active downloads and partially watched videos. All is the default and keeps watched videos visible.

Channel actions, content tabs, filters and sorting share compact rounded 28-pixel controls, consistent corners and small outline icons, with subdued selection colors.

Selected downloads appear immediately as cards in the channel and library, with their title, thumbnail preview, queue state and measured progress. Errors appear on the card and in Downloads, with retry and trash controls. Pending thumbnail previews come from YouTube while online; completed videos use saved local thumbnails. No percentage is invented when progress cannot be measured.

Use **Mark as watched / Mark as unwatched** in the video menu. Finishing playback also marks it watched. **Watched** in the sidebar lists these videos. The former Continue watching menu is now **Ignored**: **Ignore video** hides a saved video from ordinary lists and suggestions while preserving its files, progress, channel and playlist memberships. Use **Return to library** under Ignored to show it again. Direct playback links and exports remain available.

When channel monitoring downloads a newly discovered video automatically, its card shows **New** until you open it. Manual downloads and existing videos do not receive this badge. Opening clears it persistently for this shared library, even without starting playback. **New badge duration (days)** defaults to **Until the video is opened** (empty or 0); a custom number expires it earlier when that time elapses. Marking it watched also clears New.

In **Settings → Downloads**, **Shorts** and **Live streams** control all new captures: manual selections, links, retries and channel monitoring. Each channel can override the global choice. **Do not download** blocks that type without deleting existing videos, subtitles, audio tracks or progress. **Shorts only** also blocks regular videos and live recordings. Waiting jobs are checked again against current preferences before capture; blocked jobs show a reason and can be retried after changing the preference. Already running transfers are not forcibly cancelled. These download rules are separate from Interface visibility settings.

Both selectors offer **Allow / Do not download / Only**, with explicit type names. **Live streams only** downloads just live recordings. If both types are set to Only, their union is allowed: Shorts and live recordings, without regular videos.

**Maximum video duration (minutes)** defaults to **No limit** (empty or 0) and accepts a custom whole number. Channels can inherit the global limit or use 0 for no limit. **Automatically delete from disk after (days)** defaults to **Never** (empty or 0). A custom value permanently removes expired video bundles, sidecars and their catalog records, including ignored videos. Age starts at download completion; older archives without that timestamp use their capture date. Checks run periodically in batches and respect files being exported or prepared for playback. This setting is global; its activity and errors appear in System.

The duration ceiling also filters the channel selection catalog, its counts and Select all results. With a ceiling active, candidates with unknown duration are omitted until it can be confirmed. Saved videos remain accessible. Download fields share aligned controls; optional explanatory text can be expanded under Download preferences help.

In **Settings → Interface**, **Never show Shorts** and **Never show live streams** hide their tabs and content across the library, channels, playlists, Unfiled, Watched, Ignored and suggestions. These choices are saved in the current browser and do not affect downloads or files. Download and removal queues remain visible for management.

**Downloads** shows the title of a queued video as soon as it is available, with the video ID while the title is unavailable. Progress shows the current phase and its percentage. The app uses transferred bytes for video and audio downloads, and the processed media duration reported by FFmpeg when assembling a file. It labels estimates and uses an indeterminate bar when progress cannot be measured.

Choose **Icon and color** when creating or editing a local channel. For playlists created in the app, use **Customize** in the playlist header to edit the name, tags, description, icon and color. Tags filter videos in the library feed; the description appears beneath the playlist heading. The new name also updates the exported playlist folder and manifest without moving video folders. These choices appear in the sidebar and headers and are included in the catalog backup.

Drag a channel or a playlist in the sidebar to put it where you want; the rest keep their place. A channel or playlist you have not yet arranged stays in alphabetical order, and a new one joins that same order; once you drag anything in that list, a new channel or playlist instead joins at the end of the arrangement. The order is kept on every device.

Right-click a video and choose **Select video**, or use the video's three-dot menu, to start selecting items. The selection bar and checkboxes appear after the first item is selected and disappear when the last item is deselected or the selection is cleared. **Select this page** marks the visible page; selections are kept as you move between pages. Shift-click selects a range on the current page. Changing the collection or search clears the selection. **Move** sends every selected video to a channel (or Unfiled) at once, creating a new channel on the spot if you choose to. **Add** puts every selected video in a playlist, new or existing. **Delete selected** lets you keep the files or erase them from disk.

Use **Edit channel → Delete channel and videos** to remove a channel. Playlists offer **Delete playlist** in their header, with **Delete only the playlist (keep the videos)**, which leaves every video in its channel, in the library and on disk. The confirmation includes all collection items, across all pages, and warns about videos shared with other playlists. Deleting a playlist's videos affects those same videos throughout the library. Keeping files moves videos to **Removed**; deleting a channel leaves restored videos in **Unfiled**. Downloads are stopped before deleting their files. The deleted collection itself is not retained.

Channel profiles prefer the app's selected language and the browser's regional preference. On the first visit, the interface uses a supported browser language; an explicitly saved language choice takes priority. Strings missing from a translation fall back to English. Opening a channel fetches its profile in the selected locale when that version is missing. Saved versions remain available offline and switching languages keeps each version separate. YouTube may return the original text when no translation is available. Custom channel names and descriptions are kept as entered.

Under **Organize video**, the channel and playlist selectors include **Create a new channel…** and **Create a new playlist…**. Saving the creation form moves or adds the current video automatically. Deletion actions have red styling and trash icons; disk-erasure confirmations use solid red buttons.

Use **Cancel** to remove a queued item or interrupt a download, including the step that joins its video and audio. An active item shows **Cancelling…** until the process stops and its temporary files are cleared. An in-flight network request may need to finish first. **Remove attempt** clears a failed task from the list. You can add the video again later.

In the **Audio track** and **Subtitles/CC** submenus, use the trash button next to an extra track to delete its file from disk. The trash button next to a failed attempt clears the attempt. Video cards use the saved YouTube thumbnail when available and keep the watch position for the progress bar and playback resume.

Use the settings gear in the video’s bottom control bar to select playback speed (0.25× to 2×), choose a saved audio/dubbing track or subtitle, and open **Download more languages** to find more tracks. **Esc** returns from a submenu to the main menu and closes the settings from the main menu. Theater and fullscreen have their own adjacent icons. The control bar hides during uninterrupted playback and returns on pointer activity or pause. The speed is saved in this browser. With focus outside form fields and buttons, **K** or **Space** pauses and resumes; **←/→** seek 5 seconds, **J/L** 10 seconds, **Shift+< / Shift+>** decrease or increase speed, and **R** resets it to 1×. **M** toggles mute, **F** fullscreen and **C** captions. The player centers subtitles at the bottom. **Open on YouTube** is available on the watch page and in the video card's three-dot menu.

From **Organize video → Remove video**, choose **Remove from library** to keep the files and restore the entry later from **Removed**, or **Also delete from disk** to erase the saved bundle. Disk deletion requires a writable archive mount.

GridTube puts videos in the archive's `library/` folder, one directory per video, with the MP4 or WebM, a local JSON manifest, and any available sidecars. The `data/` directory holds the database and profile images. Copy `library/` to export just the media. To browse the files in Jellyfin, mount that directory read-only and use a Home Videos and Photos library. Direct playback depends on the Jellyfin client and codecs.

Each playlist also has a UTF-8 `playlist.m3u8` in the archive's `Playlists/` directory. Copy `library/` and `Playlists/` together to retain the relative paths. For a single playlist, use **Export playlist as ZIP** in its header. The archive contains the playlist, videos and available sidecars with paths relative to the extracted folder.

### Access the archive from other apps

The archive is a plain folder, so a file manager, a network share or a file sync service can open it. Share only the `library/` directory: partial downloads and the playback cache live in `work/`, outside it. Copies of videos can be taken straight from there.

After deleting a video or moving its folder outside GridTube, open **Settings → System → Check archive files** in GridTube. When moving a video between channel directories already in the archive, move its entire folder, retaining the `[ID]` suffix and the `video.json` manifest. Moving only the MP4 or WebM out of its folder puts the video in **Removed**.

The same check also confirms that every saved video is complete: the file can be read, its picture and sound were joined, and neither ends before the video does (a download cut short). The check runs in the background and shows how many videos it has checked and the percentage; it keeps going if you leave the page. With **Download damaged videos again** ticked (the default), each damaged video is queued again as soon as it is found; the current copy stays playable until the new one is published, then replaces it in the same folder. Without it, such a video shows a notice in the player with **Download again**. New downloads are checked as they finish: a stream that ends early is downloaded again (up to three times), and a capture that still comes out short fails instead of being saved. When YouTube itself always serves a shorter stream, the copy is kept and the player says so.

GridTube updates paths and playlists for recognized moves. When the media is missing, it keeps progress and playlist memberships under **Removed**. To recover, return the file to its original folder and check again, or select **Download again**. The check updates the catalog and leaves the files on disk.

### Backup, restore and clear app data

Under **Settings → System**, export a catalog backup as `gridtube-backup.jsonl`. It includes channels, playlists, video records, download jobs, watch progress and preferences. **Restore backup** opens a file picker. GridTube validates the selected file, applies its data when it restarts and verifies the database integrity and restored records. The screen confirms **Backup restored and verified** when the checks finish.

The media files stay in the archive. To move to a new host, copy the archive before restoring its catalog. Missing videos appear in **Removed** and can be restored after copying their files.

Tick **Download again the videos missing from the archive** before restoring to queue every video whose file is missing as soon as the restore is applied.

**Full backup with videos** saves the catalog and a copy of the whole `library/` folder in `Backups/<date and time>/` next to the archive (set `GRIDTUBE_BACKUP_DIR` to use another folder, for example a second drive mounted into the container). It can take a long time and needs as much free space as the archive; GridTube checks the space first, shows the progress and lets you cancel. Downloads continue meanwhile; videos saved after the backup starts are not part of it. A full backup listed on the same screen can be restored: GridTube copies its videos back into the archive, skipping files that are already there, validates its catalog and then restores it as above. Deleting a full backup only removes that backup folder.

### Import from YouTube

Under **Settings → System → Import from YouTube**, choose a [Google Takeout](https://takeout.google.com) export of your YouTube data: the `.zip`, or the `subscriptions.csv`, playlist `.csv` and watch history `.json` or `.html` files. To keep the file small, leave your own uploaded videos out of the export. GridTube shows what it found and how much is already in the archive, then lets you choose:

- **Subscriptions** become channels without downloading their back catalog; with automatic downloads on, new uploads are saved as they are published.
- Each ticked **playlist**, Watch later included, becomes a GridTube playlist. Videos already in the archive join it and the missing ones are queued.
- The **watch history** can mark those videos as watched and, optionally, queue the missing ones. History often lists thousands of videos.

Importing the same export again skips channels and playlists that already exist.

### Channels of loose videos and the sidebar

A video saved on its own, from a link or a playlist, stays in **Unfiled** while its channel is not in the sidebar. Once the channel is in the sidebar, those videos show only on its page (their files stay where they are); hiding or deleting the channel brings them back to Unfiled. The player always shows its YouTube channel with name, picture and description. Selecting the channel opens its page like any other, with its banner and the loose videos it has in the archive. That channel is kept out of the sidebar until you add it. Each channel's **Edit channel** dialog has **Show in the channel sidebar** to put it there or take any channel away from it. Adding the same channel later with **Add channel** reuses it and shows it in the sidebar.

Every download form (a link, a playlist, a channel selection, **Edit options and retry**) has **When the resolution is missing**, which starts from the global preference and can be changed for that download. The queue finds out which videos lack the resolution as it downloads them and applies that choice.

To replace a saved video with a different copy, for example in another resolution, open its **⋯** menu and choose **Download again with other options**. The current copy stays in the archive until the new one is ready; if the new download fails, the current copy is kept.

**Clear app data** resets the catalog, preferences and generated files. The default confirmation is `RESET` and keeps the media in `library/`. With disk deletion selected, type `RESET MEDIA` to also erase that library. Restore and reset apply when the service restarts.

### Manage the whole download queue

The **Downloads** page has buttons that act on the whole queue at once. **Pause queue** stops downloading: the video in progress goes back to the queue, and nothing starts until **Resume queue**. The pause is kept after a restart. **Retry failed** queues every failed download again; videos waiting for a resolution keep waiting for your choice (use **Choose for all**). **Cancel all** removes every download from the queue, including failed ones; videos already in the library stay there.

Failed downloads show a named reason with what to do, such as **Error 403 (forbidden)**, which is usually temporary, **Timeout**, **Error 429 (too many requests)**, the YouTube **bot check**, or a private, removed, members-only or region-blocked video. Hover over the message to see the original text; the activity log shows both.

## Update or move the library

Under **Settings → System**, choose **Update yt-dlp** to check the stable PyPI release. GridTube keeps the active version until the new version has passed an import check and the app restarts. Choose **Restart and apply** in Docker when a version is ready. A restart interrupts playback and resumes queued work. The activity log shows recent update results and errors. The installed update is stored in the `data/` volume and survives container recreation.

Each GridTube image ships with direct Python dependencies pinned to the latest stable PyPI releases checked for that app update. This keeps installed images reproducible without carrying stale bundled dependencies; yt-dlp can also be updated between app releases from **Settings → System**.

After updating the source, run the same Docker Compose command. The `data/` directory and the archive folder are bind-mounted and survive container recreation. Stop the service before copying both directories for a full migration. For an offline installation, also bring your Compose file and an image exported with Docker for the target machine's architecture.

See the [architecture and operations notes (PT-BR)](ARQUITETURA.md) for storage, API routes, and recovery.

**Habits** in Statistics adds your current and longest streak of days with playback, the average share of each video you watch, when you watch (by hour and by weekday), your most watched channels and the videos you came back to on more than one day. Time-of-day and channel figures start counting from the version that introduced them; earlier days only contribute to streaks and totals.

When you tick videos in a channel, the resolution picker for the selection appears only if a choice is needed, that is, when a selected video lacks the channel's resolution. While the videos are being checked, only a progress bar and a short message appear. Otherwise the channel default applies and the download button is ready.
