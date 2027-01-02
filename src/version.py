"""Hängt an interne Links ?v=<Version> an, damit der Browser nach einem Update nicht die alte Seite aus dem Cache zeigt.
Die Version ist ein Hash über alle Quelldateien: gleiche Quellen ergeben gleiche Seiten."""
import glob, hashlib, os, re

here = os.path.dirname(os.path.abspath(__file__))
h = hashlib.sha1()
for f in sorted(glob.glob(os.path.join(here, "*.py")) + glob.glob(os.path.join(here, "*.json"))):
    h.update(open(f, "rb").read())
ver = h.hexdigest()[:7]
pages = ["index", "bangkok", "hua-hin", "khao-sok", "krabi", "koh-lanta", "reservierungen"]
pat = re.compile(r'href="(' + "|".join(pages) + r')\.html(#[^"]*)?"')
for p in pages:
    fn = os.path.join(here, "..", p + ".html")
    s = open(fn, encoding="utf-8").read()
    s, n = pat.subn(lambda m: f'href="{m.group(1)}.html?v={ver}{m.group(2) or ""}"', s)
    open(fn, "w", encoding="utf-8").write(s)
    print(p, n, "Links, v=" + ver)

import offline
offline.build(ver, pages)
