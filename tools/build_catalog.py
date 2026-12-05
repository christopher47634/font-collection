"""Build fonts.json and README.md from manifest.FONTS + download-log.json (run download.py first).

Usage: python3 -I tools/build_catalog.py
"""
import json
import pathlib
import sys

TOOLS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from manifest import FONTS  # noqa: E402

ROOT = TOOLS.parent
LOG = {e["id"]: e for e in json.loads((ROOT / "download-log.json").read_text(encoding="utf-8"))}
LICENCE_NAMES = {"OFL-1.1": "SIL Open Font License 1.1", "IPA-1.0": "IPA Font License 1.0 (OSI-approved)"}
# Families the HMS design system uses (see hms-font-reverse-index.md).
HMS = {
    "ma-shan-zheng": "HMS Brush", "zhi-mang-xing": "HMS Xing", "zcool-xiaowei": "HMS Xiaowei",
    "lxgw-wenkai": "HMS Kai / HMS Kai Medium", "lxgw-neozhisong": "HMS Ming",
    "noto-serif-sc": "HMS Serif", "noto-sans-sc": "HMS Sans", "inter": "HMS Latin",
}
SECTIONS = [("chinese", "display", "Chinese · Display"), ("chinese", "text", "Chinese · Text"),
            ("latin", "serif", "Latin · Serif"), ("latin", "sans", "Latin · Sans"),
            ("latin", "mono", "Latin · Mono"), ("latin", "display", "Latin · Display")]


def human(n):
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{n / 1024:.0f} KB"


catalog = []
for f in FONTS:
    log = LOG[f["id"]]
    catalog.append(dict(
        id=f["id"], family=f["family"], name_zh=f.get("zh"), script=f["script"], category=f["category"],
        style=f["style"], licence=f["licence"], licence_name=LICENCE_NAMES[f["licence"]],
        licence_verified=log["licence_verified"], licence_file=log.get("licence_file"),
        source=f["source"], intended_use=f["use"], note=f["note"], used_by_hms=HMS.get(f["id"]),
        files=[dict(path=x["path"], url=x["url"], bytes=x["bytes"], format=x["format"], glyphs=x["glyphs"], axes=x["axes"])
               for x in log["files"]],
    ))

total = sum(x["bytes"] for c in catalog for x in c["files"])
nfiles = sum(len(c["files"]) for c in catalog)
(ROOT / "fonts.json").write_text(json.dumps(dict(
    name="Open-source font collection (Chinese + Latin)",
    generated="2026-12-05", families=len(catalog), files=nfiles, total_bytes=total, fonts=catalog,
), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

md = [
    "# Open-source font collection — Chinese + Latin",
    "",
    f"{len(catalog)} families · {nfiles} font files · {human(total)} · every licence checked against the upstream source "
    "(licence file downloaded next to the fonts, and the font's own embedded licence string matched).",
    "",
    "All fonts are free to use, embed and redistribute under **SIL OFL 1.1**, except LXGW Neo ZhiSong (**IPA Font License 1.0**, OSI-approved). "
    "Under both licences, modified versions (e.g. subsets) must be renamed and keep the licence; the fonts may not be sold on their own.",
    "",
    "- Machine-readable catalog: [`fonts.json`](fonts.json)",
    "- Specimens: [`specimens/`](specimens/) — open the HTML files locally",
    "- HMS design-system font map: [`hms-font-reverse-index.md`](hms-font-reverse-index.md)",
    "- Rebuild: `python3 -I tools/download.py && python3 -I tools/build_catalog.py`",
    "",
    "★ = used by the HMS design system.",
    "",
]
for script, cat, title in SECTIONS:
    md += [f"## {title}", "", "| Font | Style | Licence | Intended use | Character | Files |", "| --- | --- | --- | --- | --- | --- |"]
    for c in catalog:
        if (c["script"], c["category"]) != (script, cat):
            continue
        name = f"[{c['family']}]({c['source']})" + (f" {c['name_zh']}" if c["name_zh"] else "") + (" ★" if c["used_by_hms"] else "")
        files = "<br>".join(f"[`{pathlib.Path(x['path']).name}`]({x['path']}) {human(x['bytes'])}" for x in c["files"])
        lic = f"[{c['licence']}]({c['licence_file']})"
        md.append(f"| {name} | {c['style']} | {lic} | {c['intended_use']} | {c['note']} | {files} |")
    md.append("")
md += ["## Layout", "", "```", "collection/<chinese|latin>/<category>/<font-id>/<font files> + OFL.txt | LICENSE.txt", "```", ""]
(ROOT / "README.md").write_text("\n".join(md), encoding="utf-8")
print(f"{len(catalog)} families, {nfiles} files, {human(total)}")
