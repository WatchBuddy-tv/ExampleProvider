# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> WatchBuddy Provider Blueprint

[![Status](https://img.shields.io/badge/Status-Beta-orange?style=flat-square)](#)
[![Add example.watchbuddy.tv to WatchBuddy](https://img.shields.io/badge/Add-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Python Version](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![License](https://img.shields.io/badge/License-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**Official SDK and Boilerplate for WatchBuddy Content Providers**
Build decentralized scrapers, test them in isolation, and integrate seamlessly with the WatchBuddy ecosystem. 🚀

[🇹🇷 Türkçe](./README_TR.md) • [🇫🇷 Français](./README_FR.md) • [🇷🇺 Русский](./README_RU.md) • [🇺🇦 Українська](./README_UK.md) • [🇮🇳 हिन्दी](./README_HI.md)

This blueprint provides a standardized environment for developing **WatchBuddy Providers**. A Provider is a standalone service that supplies content to WatchBuddy (Web/Mobile) through a decentralized network.

- 🔌 **Plug & Play**: Add your provider URL to WatchBuddy and start watching.
- 🧪 **Isolated Development**: Local-first architecture allows you to test your plugins without affecting the core system.
- 🎬 **Unified Media Core**: Powered by KekikStream for advanced link extraction.
- 🛡️ **CORS Friendly**: Works with standard CORS/proxy setups when needed.

## 📂 Project Structure

```text
├── Stream/
│   ├── Plugins/      # 🔌 Your Website Scrapers (e.g., RareFilmm.py)
│   └── Extractors/   # 🔗 Your Link Resolvers (e.g., NoTorrentExtractor.py)
├── FastAPI/          # ⚡ Provider API Core
├── docs/             # 📚 Developer Guide
├── run.py            # 🚀 Main entry point
├── Makefile          # 🧰 make
├── validate.py       # 🧪 Plugin testing & validation tool
└── .env              # ⚙️ Configuration
```

## 🚀 Quick Start

> Prerequisites: [uv](https://docs.astral.sh/uv/) and `make`. Python 3.14 and the dependencies are installed on the first start.

```bash
# 1. Clone the repository
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. Setup environment
cp .env.example .env
# 3. Start the engine
make run
```

👉 **Access Provider:** `http://127.0.0.1:3310`
👉 **WatchBuddy Integration (Localhost):** [Add http://localhost:3310 to WatchBuddy](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310)

`make` lists every command. Writing a plugin, testing it and the architecture: **[Developer Guide](./docs/GUIDE.md)**

## 🌐 Copyright & License

*Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️ Licensed under [GNU GENERAL PUBLIC LICENSE Version 3](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE).

<p align="center">
  This project is developed by <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> for <a href="https://t.me/KekikAkademi">@KekikAkademi</a>. <br>
  <sub>⭐ If you find this SDK useful, don't forget to give it a star!</sub>
</p>
