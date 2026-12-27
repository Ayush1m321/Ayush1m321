#!/usr/bin/env python3
"""
Lightweight daily updater for the 09 January 2027 certificate countdown
inside hero, medals, and cert-upcoming SVGs (dark & light themes).
Zero external dependencies — safe for GitHub Actions ubuntu-latest.
"""

import datetime as dt
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
TARGET = dt.date(2027, 1, 9)
TODAY_IST = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date()
DAYS = max(0, (TARGET - TODAY_IST).days)


def update_file(path: Path, replacements):
    if not path.exists():
        return
    txt = path.read_text(encoding="utf-8")
    new_txt = txt
    for pattern, repl in replacements:
        new_txt = re.sub(pattern, repl, new_txt)
    if new_txt != txt:
        path.write_text(new_txt, encoding="utf-8")
        print(f"Updated {path.name} -> T-{DAYS:02d}D")
    else:
        print(f"No change in {path.name}")


def main():
    hero_repl = [(r"09 Jan 2027 \(T−\d+D\)", f"09 Jan 2027 (T−{DAYS}D)")]
    medals_repl = [(r"NEXT: 09 JAN · T−\d+D", f"NEXT: 09 JAN · T−{DAYS}D")]
    status = f"T−{DAYS:02d} DAYS" if DAYS > 0 else "UNLOCKED!"
    cert_repl = [
        (r">T−\d+ DAYS<|>UNLOCKED!<", f">{status}<"),
        (r"\(T−\d+ DAYS\)|\(UNLOCKED!\)", f"({status})"),
    ]
    for theme in ("dark", "light"):
        update_file(ASSETS / f"hero-{theme}.svg", hero_repl)
        update_file(ASSETS / f"medals-{theme}.svg", medals_repl)
        update_file(ASSETS / f"cert-upcoming-{theme}.svg", cert_repl)


if __name__ == "__main__":
    main()
