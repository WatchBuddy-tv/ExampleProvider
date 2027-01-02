# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> Шаблон провайдера WatchBuddy

[![Статус](https://img.shields.io/badge/Status-Beta-orange?style=flat-square)](#)
[![Добавить example.watchbuddy.tv в WatchBuddy](https://img.shields.io/badge/Add-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Версия Python](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![Лицензия](https://img.shields.io/badge/License-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**Официальный SDK и boilerplate для контент-провайдеров WatchBuddy**
Создавайте децентрализованные скрейперы, тестируйте их изолированно и без лишних шагов интегрируйте в экосистему WatchBuddy. 🚀

[🇺🇸 English](./README.md) • [🇹🇷 Türkçe](./README_TR.md) • [🇫🇷 Français](./README_FR.md) • [🇺🇦 Українська](./README_UK.md) • [🇮🇳 हिन्दी](./README_HI.md)

Этот шаблон дает стандартизированную среду для разработки **провайдеров WatchBuddy**. Провайдер — это отдельный сервис, который поставляет контент в WatchBuddy (Web/Mobile) через децентрализованную сеть.

- 🔌 **Plug & Play**: добавьте URL провайдера в WatchBuddy и сразу начинайте смотреть.
- 🧪 **Изолированная разработка**: архитектура local-first позволяет тестировать плагины без влияния на ядро.
- 🎬 **Единое медиаядро**: на базе KekikStream для расширенного извлечения ссылок.
- 🛡️ **Дружелюбно к CORS**: работает со стандартными CORS/proxy-сценариями при необходимости.

## 📂 Структура проекта

```text
├── Stream/
│   ├── Plugins/      # 🔌 Ваши скрейперы сайтов (например, RareFilmm.py)
│   └── Extractors/   # 🔗 Ваши резолверы ссылок (например, NoTorrentExtractor.py)
├── FastAPI/          # ⚡ Ядро API провайдера
├── docs/             # 📚 Руководство разработчика
├── run.py            # 🚀 Основная точка входа
├── Makefile          # 🧰 make
├── validate.py       # 🧪 Инструмент тестирования и валидации
└── .env              # ⚙️ Конфигурация
```

## 🚀 Быстрый старт

> Требования: [uv](https://docs.astral.sh/uv/) и `make`. Python 3.14 и зависимости установятся при первом запуске.

```bash
# 1. Клонируйте репозиторий
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. Настройте окружение
cp .env.example .env
# 3. Запустите движок
make run
```

👉 **Доступ к провайдеру:** `http://127.0.0.1:3310`
👉 **Интеграция с WatchBuddy (localhost):** [Добавить http://localhost:3310 в WatchBuddy](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310)

`make` показывает все команды. Создание плагина, тестирование и архитектура: **[Руководство разработчика](./docs/GUIDE_RU.md)**

## 🌐 Авторские права и лицензия

*Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️ Лицензия: [GNU GENERAL PUBLIC LICENSE Version 3](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE).

<p align="center">
  Проект разработан <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> для <a href="https://t.me/KekikAkademi">@KekikAkademi</a>. <br>
  <sub>⭐ Если SDK оказался полезным, поддержите проект звездой.</sub>
</p>
