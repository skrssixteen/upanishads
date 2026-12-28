#!/usr/bin/env python3
"""
108 Upanishads & Multilingual Crux CLI
Explore all 108 Upanishads (8,328 passages), transliterate into 9 Indian scripts,
and read the Crux in all 22 Indian languages + 10 major world languages.
"""
import argparse
import json
import os
import random
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "upanishads_108.json")
CRUX_PATH = os.path.join(BASE_DIR, "data", "crux_multilingual.json")

SCRIPT_OFFSETS = {
    "devanagari": 0x0900,
    "bengali": 0x0980,
    "gurmukhi": 0x0A00,
    "gujarati": 0x0A80,
    "odia": 0x0B00,
    "tamil": 0x0B80,
    "telugu": 0x0C00,
    "kannada": 0x0C80,
    "malayalam": 0x0D00,
}

TAMIL_MAP = {
    'अ':'அ','आ':'ஆ','इ':'இ','ई':'ஈ','उ':'உ','ऊ':'ஊ','ऋ':'ரு','ए':'ஏ','ऐ':'ஐ','ओ':'ஓ','औ':'ஔ',
    'ा':'ா','ि':'ி','ी':'ீ','ु':'ு','ू':'ூ','ृ':'்ரு','े':'ே','ै':'ை','ो':'ோ','ौ':'ௌ','्':'்',
    'ं':'ம்','ँ':'ம்','ः':'꞉','ॐ':'ஓம்',
    'क':'க','ख':'க','ग':'க','घ':'க','ङ':'ங',
    'च':'ச','छ':'ச','ज':'ஜ','झ':'ஜ','ञ':'ஞ',
    'ट':'ட','ठ':'ட','ड':'ட','ढ':'ட','ण':'ண',
    'त':'த','थ':'த','द':'த','ध':'த','न':'ந',
    'प':'ப','फ':'ப','ब':'ப','भ':'ப','म':'ம',
    'य':'ய','र':'ர','ल':'ல','व':'வ','श':'ஶ','ष':'ஷ','स':'ஸ','ह':'ஹ','ळ':'ள',
    '०':'௦','१':'௧','२':'௨','३':'௩','४':'௪','५':'௫','६':'௬','७':'௭','८':'௮','९':'௯'
}


def transliterate_devanagari(text, target_script):
    if target_script == "devanagari" or target_script not in SCRIPT_OFFSETS:
        return text
    if target_script == "tamil":
        return "".join(TAMIL_MAP.get(ch, ch) for ch in text)
    offset = SCRIPT_OFFSETS[target_script] - 0x0900
    out = []
    for ch in text:
        cp = ord(ch)
        if 0x0901 <= cp <= 0x0963 or 0x0966 <= cp <= 0x096F:
            out.append(chr(cp + offset))
        else:
            out.append(ch)
    return "".join(out)


def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def load_crux():
    with open(CRUX_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


def main():
    parser = argparse.ArgumentParser(description="Browse all 108 Upanishads (8,328 passages) & 32-language Crux.")
    sub = parser.add_subparsers(dest="cmd")

    p_list = sub.add_parser("list", help="List all 108 Upanishads")
    p_list.add_argument("--veda", help="Filter by Veda (e.g. Rigveda, Samaveda, Yajurveda, Atharvaveda)")

    p_read = sub.add_parser("read", help="Read a passage, e.g. read isha 1")
    p_read.add_argument("slug", help="Upanishad slug (e.g. isha, katha, mandukya)")
    p_read.add_argument("passage", type=int, nargs="?", default=1, help="Passage number (default: 1)")
    p_read.add_argument("--script", default="devanagari", choices=list(SCRIPT_OFFSETS.keys()), help="Indian script")

    p_search = sub.add_parser("search", help="Search across all 8,328 passages")
    p_search.add_argument("query", help="Sanskrit or IAST keyword")
    p_search.add_argument("-n", "--limit", type=int, default=10, help="Max results")

    sub.add_parser("random", help="Display a random mantra from the 108 Upanishads")

    p_crux = sub.add_parser("crux", help="Display the Crux of the Upanishads")
    p_crux.add_argument("--lang", default="en", help="Language code (22 Indian + 10 world, e.g. en, hi, ta, bn, es, ja)")

    args = parser.parse_args()

    if args.cmd == "list":
        data = load_data()
        for w in data["works"]:
            if args.veda and args.veda.lower() not in w["v"].lower():
                continue
            tag = " [Mukhya]" if w["m"] else ""
            print(f"{w['i']:3d}. {w['id']:28s} | {w['t']} ({w['sa']}) | {w['v']} | {w['ct']} passages{tag}")

    elif args.cmd == "read":
        data = load_data()
        work = next((w for w in data["works"] if w["id"] == args.slug.lower()), None)
        if not work:
            sys.exit(f"Upanishad '{args.slug}' not found. Run 'list' to see valid slugs.")
        match = next((p for p in work["p"] if p[0] == args.passage), None)
        if not match:
            sys.exit(f"Passage {args.passage} not found in {work['t']} (1..{work['ct']}).")
        print(f"\n=== {work['t']} ({work['sa']}) — Passage {match[0]} / {work['ct']} [{work['v']}] ===\n")
        print(transliterate_devanagari(match[1], args.script))
        print(f"\nIAST:\n{match[2]}\n")

    elif args.cmd == "search":
        data = load_data()
        q = args.query.lower()
        hits = []
        for w in data["works"]:
            for p in w["p"]:
                if q in p[1].lower() or q in p[2].lower():
                    hits.append((w["t"], w["id"], p[0], p[1], p[2]))
        print(f"Found {len(hits)} matches for '{args.query}' (showing up to {args.limit}):")
        for t, slug, pn, sa, ia in hits[: args.limit]:
            print(f"\n--- {t} ({slug} #{pn}) ---\n{sa}\n{ia}")

    elif args.cmd == "random":
        data = load_data()
        w = random.choice(data["works"])
        p = random.choice(w["p"])
        print(f"\n=== {w['t']} ({w['sa']}) — Passage {p[0]} [{w['v']}] ===\n{p[1]}\n\n{p[2]}\n")

    elif args.cmd == "crux":
        cx = load_crux()
        lang = next((l for l in cx["languages"] if l["code"] == args.lang.lower()), cx["languages"][0])
        print(f"\n=== {cx['title']} [{lang['name']} / {lang['native']}] ===")
        print(f"Essence: {lang['essence']}\n")
        print("--- 4 Mahavakyas ---")
        for m in cx["mahavakyas"]:
            print(f"• {m['sa']} ({m['iast']}) — {m['en']} | {m['source_title']} [{m['veda']}]")
        print("\n--- 10 Principal Upanishads ---")
        for p in cx["principal_10"]:
            print(f"• {p['title']} [{p['veda']}]: {p['crux']}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
