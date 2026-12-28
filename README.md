# 108 Upanishads — All 8,328 Passages & 32-Language Crux

A complete, interactive web reader, structured JSON dataset, and Python 3 CLI covering all **108 Upanishads** (Muktika canon, **8,328 numbered passages**) in **Sanskrit (Devanagari) + IAST**, with instant native transliteration across **Indian scripts**, a curated **Crux of the Upanishads** in all **22 Constitutional Indian Languages + 10 Major World Languages (32 languages total)**, and one-click live passage translation.

## Features

- **All 108 Upanishads (8,328 Passages)**: Organized in traditional Muktika order with Veda classification (*Rigveda, Shukla Yajurveda, Krishna Yajurveda, Samaveda, Atharvaveda*) and opening/closing Śānti Mantras.
- **22 Constitutional Indian Languages + 10 World Languages**:
  - **Indian (22)**: Sanskrit, Hindi, Bengali, Marathi, Telugu, Tamil, Gujarati, Urdu, Kannada, Odia, Malayalam, Punjabi, Assamese, Maithili, Kashmiri, Konkani, Manipuri, Nepali, Bodo, Dogri, Santhali, Sindhi.
  - **World (10)**: English, Spanish, French, German, Mandarin Chinese, Japanese, Arabic, Russian, Portuguese, Korean.
- **Instant Native Indian Script Rendering**: Offline phonetic transliteration of every Sanskrit mantra into Devanagari, Bengali/Assamese, Gujarati, Gurmukhi (Punjabi), Odia, Tamil, Telugu, Kannada, Malayalam, and IAST.
- **On-Demand 32-Language Passage Translation**: Click **Translate** on any passage to translate it into your active language (cached in `localStorage`).
- **Crux of the Upanishads**: Distilled essence in all 32 languages, the **4 Mahāvākyas**, **8 Core Vedāntic Pillars**, and the **10 Mukhya (Principal) Upanishads** with direct jump links.
- **Python 3 CLI (`scripts/upanishad_cli.py`)**: List, read, search, transliterate, and view the Crux directly from the terminal.

## Quick Start

### 1. Live Web Reader (GitHub Pages)
Enable GitHub Pages on `main` / `/ (root)` to host `index.html` directly. For local preview:
```bash
python3 -m http.server 8000
```

### 2. Python 3 CLI
```bash
python3 scripts/upanishad_cli.py list --veda Rigveda
python3 scripts/upanishad_cli.py read isha 1 --script tamil
python3 scripts/upanishad_cli.py search "सत्यमेव"
python3 scripts/upanishad_cli.py random
python3 scripts/upanishad_cli.py crux --lang hi
```

## Source Attribution & License

The 108 Upanishads Sanskrit & IAST dataset (8,328 passages) is sourced from [vedicscriptures/upanishads](https://github.com/vedicscriptures/upanishads) (GNU GPL v3.0). This repository is released under the **GNU General Public License v3.0**.
