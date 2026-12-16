<div align="center">

# Study Rise — Telegram Forwarder & Content Saver Bot

**A fast, reliable Telegram bot built by [Murli Kumar](https://github.com/Murlikumar99) for forwarding, saving, and downloading content from public, private, and restricted Telegram channels/groups as well as 100+ media platforms.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pyrogram](https://img.shields.io/badge/Pyrofork-MTProto-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white)](https://github.com/TelegramPlayGround/pyrofork)
[![Telethon](https://img.shields.io/badge/Telethon-Client-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://docs.telethon.dev/)
[![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Render](https://img.shields.io/badge/Deploy-Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://render.com/)
[![Flask](https://img.shields.io/badge/Flask-Web_Health-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-Media-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPLv3-blue.svg?style=for-the-badge)](LICENSE)

</div>

---

## 📖 About

**Study Rise** is an open-source Telegram Forwarder & Content Saver Bot maintained by **[Murli Kumar](https://github.com/Murlikumar99)**. It is built to make saving, organizing, and forwarding educational courses, videos, PDFs, notes, and media effortless:

- **Direct Forward First:** When forwarding is permitted in a public or private channel, the bot copies messages directly with **zero downloading**, keeping transfers near-instant.
- **Restricted Mode Fallback:** When a channel or group disables forwarding/saving, your logged-in session securely fetches and re-uploads the media (with support for up to **4GB** files, custom thumbnails, captions, and topic groups).
- **All-in-One Media Support:** Handles videos, PDFs, documents, audio, photos, and external links from 100+ sites via `yt-dlp`, with both **MongoDB** (for production on Render) and **local JSON** (for zero-setup local testing).

---

## ✨ Key Features

- **Zero-Download Direct Forwarding** — Instantly forwards/copies videos, PDFs, documents, photos, audio, and text without downloading whenever forwarding is allowed.
- **Restricted Content Bypass** — Automatically falls back to secure download & re-upload for channels/groups where saving or forwarding is restricted.
- **Full Channel & Invite Link Extraction** — Paste a public channel link (`https://t.me/channel`), private channel link (`https://t.me/c/123456`), or private invite link (`https://t.me/+...`) to extract all videos, PDFs, and files automatically.
- **Unlimited Batch & Single Processing** — No artificial message caps or forced channel-join gates.
- **Up to 4GB File Uploads** — Supports large media uploads via optional premium user session (`STRING`) or automatic splitting.
- **100+ Site Media Downloader** — Built-in `yt-dlp` support for YouTube, Instagram, Facebook, X/Twitter, and more (`/dl` & `/adl`).
- **Custom Settings & Encryption** — Custom thumbnails, captions, word replacement/removal, topic group uploads (`-100ID/TOPIC_ID`), and AES-GCM encrypted user sessions.
- **Zero-Config Local Testing** — Automatically falls back to a local JSON database (`./local_db`) when `MONGO_DB` is not set.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.10+ (`asyncio`) |
| **Telegram Clients** | Pyrofork (Pyrogram V2) & Telethon |
| **Database** | MongoDB (`motor` async driver) + Local JSON fallback |
| **Media & Thumbnails** | FFmpeg, `ffprobe`, OpenCV, Pillow, `yt-dlp`, Mutagen |
| **Security** | `cryptography` (PBKDF2-HMAC + AES-GCM) |
| **Web Server / Healthcheck** | Flask |
| **Deployment** | Docker & Render Blueprint (`render.yaml`) |

---

## ⚡ Bot Commands

| Command | Description |
| :--- | :--- |
| `/start` | Start the bot |
| `/login` | Log in with your Telegram account for private channels |
| `/logout` | Terminate and remove your saved session |
| `/batch` | Extract a range of posts from a link |
| `/single` | Process a single post link |
| `/stop` / `/cancel` | Stop an active extraction or login flow |
| `/setbot` / `/rembot` | Add or remove a custom bot token |
| `/settings` | Configure chat ID, caption, rename tag, thumbnail, and word filters |
| `/dl <url>` | Download video from supported platforms |
| `/adl <url>` | Download audio (MP3 with cover art) from supported platforms |
| `/status` | Check login and account status |
| `/help` | View command help |

---

## ⚙️ Environment Variables

See [`.env.example`](.env.example) for a ready-to-use template:

| Variable | Required | Description |
| :--- | :---: | :--- |
| `API_ID` | Yes | Telegram API ID from [my.telegram.org](https://my.telegram.org) |
| `API_HASH` | Yes | Telegram API Hash from [my.telegram.org](https://my.telegram.org) |
| `BOT_TOKEN` | Yes | Bot token from [@BotFather](https://t.me/BotFather) |
| `MONGO_DB` | Prod | MongoDB Atlas URI (leave empty locally to use `./local_db`) |
| `DB_NAME` | No | Database name (default: `telegram_downloader`) |
| `OWNER_ID` | Yes | Space-separated Telegram user ID(s) of bot owner(s) |
| `LOG_GROUP` | No | Group/channel ID for logs and >2GB transfers |
| `STRING` | No | Optional Pyrogram session string for 4GB uploads |

---

## 🚀 Deployment

### 1. Deploy on Render (One-Click Blueprint)

1. Push/fork this repository on GitHub.
2. In Render, click **New + → Blueprint** (or **Web Service** with **Docker** runtime) and connect this repository.
3. Render automatically reads [`render.yaml`](render.yaml) and [`Dockerfile`](Dockerfile), installs `ffmpeg` and Python dependencies, and binds the Flask healthcheck to `$PORT`.
4. Add your environment variables (`API_ID`, `API_HASH`, `BOT_TOKEN`, `MONGO_DB`, `OWNER_ID`) and deploy.

### 2. Run Locally (No MongoDB Needed)

```bash
git clone https://github.com/Murlikumar99/Telegram-Forwarder-Bot-.git
cd Telegram-Forwarder-Bot-
pip install -r requirements.txt
cp .env.example .env
# Edit .env with API_ID, API_HASH, BOT_TOKEN, OWNER_ID (leave MONGO_DB empty for local JSON DB)
python3 main.py
```

---

<div align="center">

**Maintained by [Murli Kumar](https://github.com/Murlikumar99) • Study Rise**

Licensed under the [GNU Affero General Public License v3.0 (AGPL-3.0)](LICENSE)

</div>
