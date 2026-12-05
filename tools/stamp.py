#!/usr/bin/env python3
"""Gives beleaf and beleaf next a new version number before publishing a change.

Run from the repository root:  python3 tools/stamp.py
It writes the same number (date and time in Chicago, e.g. 2026.12.04-2313) into index.html and next/index.html
(shown in beleaf menu > About beleaf, and used by Check for updates) and into sw.js (the offline copy).
"""
import re, datetime, zoneinfo
now = datetime.datetime.now(zoneinfo.ZoneInfo('America/Chicago'))
ver, short = now.strftime('%Y.%m.%d-%H%M'), now.strftime('%Y%m%d-%H%M')
for p in ['index.html', 'next/index.html']:
    s = open(p, encoding='utf-8').read()
    s, n = re.subn(r"const BELEAF_BUILD = '[0-9.\-]+';", f"const BELEAF_BUILD = '{ver}';", s)
    assert n == 1, p
    open(p, 'w', encoding='utf-8').write(s)
s = open('sw.js', encoding='utf-8').read()
s = re.sub(r'\d{8}-\d{4}', short, s)
open('sw.js', 'w', encoding='utf-8').write(s)
print(ver)
