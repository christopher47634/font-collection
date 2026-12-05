"""Check specimen pages: every url() font path exists, and report CJK characters on each page that a
CJK font referenced by that page lacks (a quick coverage check for the display faces).

Usage: python3 -I tools/check_specimens.py
"""
import pathlib
import re

from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
ok = True
for page in sorted((ROOT / "specimens").glob("*.html")):
    src = page.read_text(encoding="utf-8")
    urls = sorted(set(re.findall(r'url\("([^"]+)"\)', src)))
    text = re.sub(r"<style>.*?</style>|<[^>]+>", "", src, flags=re.S)
    cjk = sorted(set(c for c in text if "㐀" <= c <= "鿿"))
    print(f"== {page.name}: {len(urls)} font urls, {len(cjk)} distinct CJK chars")
    for u in urls:
        path = (page.parent / u).resolve()
        if not path.exists():
            ok = False
            print("   MISSING FILE", u)
            continue
        if "/chinese/" in u:
            cmap = TTFont(path, lazy=True).getBestCmap()
            missing = "".join(c for c in cjk if ord(c) not in cmap)
            if missing:
                print(f"   {path.name}: lacks {missing}")
print("all font files present" if ok else "SOME FONT FILES MISSING")
