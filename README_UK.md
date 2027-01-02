# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> Шаблон провайдера WatchBuddy

[![Статус](https://img.shields.io/badge/Status-Beta-orange?style=flat-square)](#)
[![Додати example.watchbuddy.tv у WatchBuddy](https://img.shields.io/badge/Add-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Версія Python](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![Ліцензія](https://img.shields.io/badge/License-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**Офіційний SDK і boilerplate для контент-провайдерів WatchBuddy**
Створюйте децентралізовані скрейпери, тестуйте їх ізольовано та без зайвих кроків інтегруйте в екосистему WatchBuddy. 🚀

[🇺🇸 English](./README.md) • [🇹🇷 Türkçe](./README_TR.md) • [🇫🇷 Français](./README_FR.md) • [🇷🇺 Русский](./README_RU.md) • [🇮🇳 हिन्दी](./README_HI.md)

Цей шаблон надає стандартизоване середовище для розробки **провайдерів WatchBuddy**. Провайдер — це окремий сервіс, який постачає контент у WatchBuddy (Web/Mobile) через децентралізовану мережу.

- 🔌 **Plug & Play**: додайте URL свого провайдера у WatchBuddy і відразу починайте перегляд.
- 🧪 **Ізольована розробка**: архітектура local-first дозволяє тестувати плагіни без впливу на ядро.
- 🎬 **Єдине медіаядро**: на базі KekikStream для розширеного витягування посилань.
- 🛡️ **Дружньо до CORS**: працює зі стандартними CORS/proxy-сценаріями за потреби.

## 📂 Структура проєкту

```text
├── Stream/
│   ├── Plugins/      # 🔌 Ваші скрейпери сайтів (наприклад, RareFilmm.py)
│   └── Extractors/   # 🔗 Ваші резолвери посилань (наприклад, NoTorrentExtractor.py)
├── FastAPI/          # ⚡ Ядро API провайдера
├── docs/             # 📚 Посібник розробника
├── run.py            # 🚀 Основна точка входу
├── Makefile          # 🧰 make
├── validate.py       # 🧪 Інструмент тестування та валідації
└── .env              # ⚙️ Конфігурація
```

## 🚀 Швидкий старт

> Вимоги: [uv](https://docs.astral.sh/uv/) і `make`. Python 3.14 і залежності встановляться під час першого запуску.

```bash
# 1. Клонуйте репозиторій
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. Налаштуйте середовище
cp .env.example .env
# 3. Запустіть рушій
make run
```

👉 **Доступ до провайдера:** `http://127.0.0.1:3310`
👉 **Інтеграція з WatchBuddy (localhost):** [Додати http://localhost:3310 у WatchBuddy](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310)

`make` показує всі команди. Створення плагіна, тестування та архітектура: **[Посібник розробника](./docs/GUIDE_UK.md)**

## 🌐 Авторські права та ліцензія

*Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️ Ліцензія: [GNU GENERAL PUBLIC LICENSE Version 3](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE).

<p align="center">
  Проєкт розроблено <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> для <a href="https://t.me/KekikAkademi">@KekikAkademi</a>. <br>
  <sub>⭐ Якщо SDK був корисним, підтримайте проєкт зіркою.</sub>
</p>
