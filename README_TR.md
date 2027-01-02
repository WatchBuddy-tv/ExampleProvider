# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> WatchBuddy Sağlayıcı Taslağı

[![Durum](https://img.shields.io/badge/Durum-Beta-orange?style=flat-square)](#)
[![example.watchbuddy.tv'yi WatchBuddy'ye Ekle](https://img.shields.io/badge/Ekle-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Python Versiyonu](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![Lisans](https://img.shields.io/badge/Lisans-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**WatchBuddy İçerik Sağlayıcıları için Resmi SDK ve Başlangıç Paketi**
Merkeziyetsiz tarayıcılar oluşturun, izole ortamda test edin ve WatchBuddy ekosistemine sorunsuz entegre olun. 🚀

[🇺🇸 English](./README.md) • [🇫🇷 Français](./README_FR.md) • [🇷🇺 Русский](./README_RU.md) • [🇺🇦 Українська](./README_UK.md) • [🇮🇳 हिन्दी](./README_HI.md)

Bu taslak, **WatchBuddy Sağlayıcıları** geliştirmek için standartlaştırılmış bir ortam sunar. Bir Sağlayıcı, merkeziyetsiz bir ağ üzerinden WatchBuddy (Web/Mobil) uygulamalarına içerik sağlayan bağımsız bir servistir.

- 🔌 **Tak ve Çalıştır**: Sağlayıcı URL'nizi WatchBuddy'ye ekleyin ve hemen izlemeye başlayın.
- 🧪 **İzole Geliştirme**: Yerel öncelikli mimari sayesinde, çekirdek sistemi etkilemeden eklentilerinizi test edin.
- 🎬 **Birleşik Medya Çekirdeği**: Gelişmiş link çıkarımı için KekikStream gücüyle donatılmıştır.
- 🛡️ **CORS Uyumlu**: Gerekirse standart CORS/proxy kurulumlarıyla çalışır.

## 📂 Proje Yapısı

```text
├── Stream/
│   ├── Plugins/      # 🔌 Web Sitesi Tarayıcılarınız (Örn: RareFilmm.py)
│   └── Extractors/   # 🔗 Link Çözücüleriniz (Örn: NoTorrentExtractor.py)
├── FastAPI/          # ⚡ Sağlayıcı API Çekirdeği
├── docs/             # 📚 Geliştirici Kılavuzu
├── run.py            # 🚀 Ana giriş noktası
├── Makefile          # 🧰 make
├── validate.py       # 🧪 Test ve doğrulama aracı
└── .env              # ⚙️ Konfigürasyon
```

## 🚀 Hızlı Başlangıç

> Gereksinimler: [uv](https://docs.astral.sh/uv/) ve `make`. Python 3.14 ve bağımlılıklar ilk açılışta kurulur.

```bash
# 1. Depoyu klonlayın
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. Ayarları yapılandırın
cp .env.example .env
# 3. Servisi başlatın
make run
```

👉 **Sağlayıcı Erişimi:** `http://127.0.0.1:3310`
👉 **WatchBuddy Entegrasyonu (Localhost):** [http://localhost:3310'u WatchBuddy'ye Ekle](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310)

`make` bütün komutları listeler. Eklenti yazma, test etme ve mimari: **[Geliştirici Kılavuzu](./docs/GUIDE_TR.md)**

## 🌐 Telif Hakkı ve Lisans

*Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️ [GNU GENERAL PUBLIC LICENSE Version 3](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE) koşullarıyla lisanslanmıştır.

<p align="center">
  Bu proje <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> tarafından <a href="https://t.me/KekikAkademi">@KekikAkademi</a> için geliştirilmiştir. <br>
  <sub>⭐ Bu SDK'yı yararlı bulduysanız yıldız vermeyi unutmayın!</sub>
</p>
