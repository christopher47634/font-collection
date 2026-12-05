"""Download every font in manifest.FONTS into collection/<script>/<category>/<id>/ with its licence file,
then verify each file (magic bytes, fontTools parse, embedded licence string) and the licence text.
Writes download-log.json at the project root. Re-runnable: existing valid files are kept.

Usage: python3 -I tools/download.py
"""
import json
import pathlib
import sys
import urllib.request

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from manifest import FONTS, GF  # noqa: E402

from fontTools.ttLib import TTFont  # noqa: E402

ROOT = TOOLS.parent
MAGIC = {b"\x00\x01\x00\x00": "TrueType", b"OTTO": "OpenType/CFF", b"true": "TrueType (Apple)", b"wOF2": "WOFF2", b"wOFF": "WOFF"}
LICENCE_MARKERS = {"OFL-1.1": "SIL OPEN FONT LICENSE", "IPA-1.0": "IPA FONT LICENSE"}


def fetch(url, dest):
    if dest.exists() and dest.stat().st_size > 0:
        return "cached"
    req = urllib.request.Request(url, headers={"User-Agent": "font-collection/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
    dest.write_bytes(data)
    return "downloaded"


def check_font(path):
    head = path.read_bytes()[:4]
    kind = MAGIC.get(head)
    if not kind:
        raise ValueError(f"bad magic {head!r}")
    f = TTFont(path, lazy=True)
    name = f["name"]
    fam = name.getDebugName(16) or name.getDebugName(1)
    lic = name.getDebugName(13) or ""
    axes = [f"{a.axisTag} {a.minValue:g}–{a.maxValue:g}" for a in f["fvar"].axes] if "fvar" in f else []
    return dict(format=kind, family=fam, glyphs=f["maxp"].numGlyphs, axes=axes, embedded_licence=lic[:160])


log = []
for font in FONTS:
    folder = ROOT / "collection" / font["script"] / font["category"] / font["id"]
    folder.mkdir(parents=True, exist_ok=True)
    entry = dict(id=font["id"], folder=str(folder.relative_to(ROOT)), files=[], errors=[])
    lic_url = font.get("licence_url") or f"{GF}/{font['gf']}/OFL.txt"
    lic_name = "LICENSE.txt" if font["licence"] != "OFL-1.1" else "OFL.txt"
    try:
        fetch(lic_url, folder / lic_name)
        text = (folder / lic_name).read_text(encoding="utf-8", errors="replace").upper()
        marker = LICENCE_MARKERS[font["licence"]]
        entry["licence_file"] = str((folder / lic_name).relative_to(ROOT))
        entry["licence_verified"] = marker in text
        if marker not in text:
            entry["errors"].append(f"licence text lacks {marker!r}")
    except Exception as e:
        entry["licence_verified"] = False
        entry["errors"].append(f"licence {lic_url}: {e}")
    for url, local in font["files"]:
        dest = folder / local
        try:
            status = fetch(url, dest)
            info = check_font(dest)
            entry["files"].append(dict(path=str(dest.relative_to(ROOT)), url=url, bytes=dest.stat().st_size, status=status, **info))
        except Exception as e:
            dest.unlink(missing_ok=True)
            entry["errors"].append(f"{url}: {e}")
    print(f"{font['id']:24} files={len(entry['files'])} licence_ok={entry['licence_verified']} errors={entry['errors']}")
    log.append(entry)

(ROOT / "download-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
