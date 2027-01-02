# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> Plan Fournisseur WatchBuddy

[![Statut](https://img.shields.io/badge/Status-Beta-orange?style=flat-square)](#)
[![Ajouter example.watchbuddy.tv a WatchBuddy](https://img.shields.io/badge/Add-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Version Python](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![Licence](https://img.shields.io/badge/License-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**SDK officiel et boilerplate pour les fournisseurs de contenu WatchBuddy**
Construisez des scrapers decentralises, testez-les en isolation, puis integrez-les proprement dans l'ecosysteme WatchBuddy. 🚀

[🇺🇸 English](./README.md) • [🇹🇷 Türkçe](./README_TR.md) • [🇷🇺 Русский](./README_RU.md) • [🇺🇦 Українська](./README_UK.md) • [🇮🇳 हिन्दी](./README_HI.md)

Ce blueprint fournit un environnement standardise pour developper des **fournisseurs WatchBuddy**. Un fournisseur est un service autonome qui alimente WatchBuddy (Web/Mobile) via un reseau decentralise.

- 🔌 **Plug & Play**: ajoutez l'URL de votre fournisseur a WatchBuddy et commencez a regarder.
- 🧪 **Developpement isole**: architecture local-first pour tester vos plugins sans impacter le coeur du systeme.
- 🎬 **Noyau media unifie**: propulse par KekikStream pour l'extraction avancee de liens.
- 🛡️ **Compatible CORS**: fonctionne avec des configurations CORS/proxy standards si necessaire.

## 📂 Structure du projet

```text
├── Stream/
│   ├── Plugins/      # 🔌 Vos scrapers de sites (ex: RareFilmm.py)
│   └── Extractors/   # 🔗 Vos resolvers de liens (ex: NoTorrentExtractor.py)
├── FastAPI/          # ⚡ Noyau API du fournisseur
├── docs/             # 📚 Guide développeur
├── run.py            # 🚀 Point d'entree principal
├── Makefile          # 🧰 make
├── validate.py       # 🧪 Outil de test et validation
└── .env              # ⚙️ Configuration
```

## 🚀 Demarrage rapide

> Prérequis : [uv](https://docs.astral.sh/uv/) et `make`. Python 3.14 et les dépendances sont installés au premier démarrage.

```bash
# 1. Cloner le dépôt
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. Configurer l'environnement
cp .env.example .env
# 3. Démarrer le moteur
make run
```

👉 **Acces fournisseur:** `http://127.0.0.1:3310`
👉 **Integration WatchBuddy (localhost):** [Ajouter http://localhost:3310 a WatchBuddy](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310)

`make` affiche toutes les commandes. Créer un plugin, le tester et l'architecture : **[Guide développeur](./docs/GUIDE_FR.md)**

## 🌐 Copyright et licence

*Copyright (C) 2026 par* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️ Distribue sous [GNU GENERAL PUBLIC LICENSE Version 3](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE).

<p align="center">
  Ce projet est developpe par <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> pour <a href="https://t.me/KekikAkademi">@KekikAkademi</a>. <br>
  <sub>⭐ Si ce SDK vous est utile, pensez a lui donner une etoile.</sub>
</p>
