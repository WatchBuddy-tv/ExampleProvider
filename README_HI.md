# <img src="https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/bb/1d/47/bb1d4757-5384-a7d1-83ac-eb0d8f1b45a8/Placeholder.mill/64x64bb.png" height="32" align="center"> WatchBuddy प्रदाता ब्लूप्रिंट

[![स्थिति](https://img.shields.io/badge/Status-Beta-orange?style=flat-square)](#)
[![WatchBuddy से जोड़ें](https://img.shields.io/badge/Add-example.watchbuddy.tv-blue?style=flat-square)](https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=https://example.watchbuddy.tv)
[![Python संस्करण](https://img.shields.io/pypi/pyversions/KekikStream?logo=python&logoColor=white&label=Python&style=flat-square)](#)
[![लाइसेंस](https://img.shields.io/badge/License-GPLv3-red?style=flat-square)](https://github.com/keyiflerolsun/KekikStream/blob/master/LICENSE)

**WatchBuddy कंटेंट प्रदाताओं के लिए आधिकारिक SDK और शुरुआती ढांचा**
विकेंद्रीकृत स्क्रेपर बनाइए, उन्हें अलग वातावरण में परखिए, और बिना अतिरिक्त झंझट के WatchBuddy इकोसिस्टम से जोड़िए।

[🇺🇸 English](./README.md) • [🇹🇷 Türkçe](./README_TR.md) • [🇫🇷 Français](./README_FR.md) • [🇷🇺 Русский](./README_RU.md) • [🇺🇦 Українська](./README_UK.md) • [🇮🇳 हिन्दी](./README_HI.md)

यह ब्लूप्रिंट WatchBuddy के लिए मानकीकृत प्रदाता सेवा बनाने की बुनियाद देता है। प्रदाता एक स्वतंत्र सेवा होती है, जो विकेंद्रीकृत नेटवर्क के माध्यम से WatchBuddy के वेब और मोबाइल क्लाइंट तक सामग्री पहुँचाती है।

- 🔌 **तुरंत जोड़ें:** अपना प्रदाता URL WatchBuddy में जोड़ें और तुरंत इस्तेमाल शुरू करें।
- 🧪 **अलग विकास वातावरण:** लोकल-फर्स्ट संरचना आपको मुख्य सिस्टम से अलग रहकर प्लगइन परखने देती है।
- 🎬 **मजबूत मीडिया कोर:** उन्नत लिंक निष्कर्षण के लिए KekikStream पर आधारित।
- 🛡️ **CORS के साथ अनुकूल:** ज़रूरत पड़ने पर सामान्य CORS या प्रॉक्सी व्यवस्था के साथ काम करता है।

## 📂 प्रोजेक्ट संरचना

```text
├── Stream/
│   ├── Plugins/      # आपकी साइट स्क्रेपर फ़ाइलें
│   └── Extractors/   # आपके लिंक समाधानकर्ता
├── FastAPI/          # प्रदाता API कोर
├── docs/             # 📚 डेवलपर गाइड
├── run.py            # मुख्य प्रवेश बिंदु
├── Makefile          # 🧰 make
├── validate.py       # परीक्षण और सत्यापन उपकरण
└── .env              # विन्यास
```

## 🚀 त्वरित शुरुआत

> आवश्यकताएँ: [uv](https://docs.astral.sh/uv/) और `make`। Python 3.14 और निर्भरताएँ पहली बार शुरू करने पर स्थापित हो जाती हैं।

```bash
# 1. रिपॉज़िटरी क्लोन करें
git clone https://github.com/WatchBuddy-tv/ExampleProvider.git
cd ExampleProvider
# 2. परिवेश तैयार करें
cp .env.example .env
# 3. सेवा शुरू करें
make run
```

👉 **प्रदाता पता:** http://127.0.0.1:3310
👉 **WatchBuddy स्थानीय एकीकरण:** https://keyiflerolsun.tr/http-protocol-redirector/?r=watchbuddy://provider?url=http://localhost:3310

`make` सभी कमांड दिखाता है। प्लगइन बनाना, परखना और संरचना: **[डेवलपर गाइड](./docs/GUIDE_HI.md)**

## 🌐 लाइसेंस

Copyright (C) 2026 by keyiflerolsun.
GNU GENERAL PUBLIC LICENSE Version 3 के अंतर्गत लाइसेंस प्राप्त।

<p align="center">
    यह प्रोजेक्ट <a href="https://github.com/keyiflerolsun">@keyiflerolsun</a> द्वारा <a href="https://t.me/KekikAkademi">@KekikAkademi</a> के लिए विकसित किया गया है।
</p>
