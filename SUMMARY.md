# Summary — open-source font collection (2026-12-05)

Everything is on disk in `~/workspace/fonts`. Published 2026-12-05: GitHub repo https://github.com/christopher47634/font-collection (main) and the Notion catalogue page “字体合集 Font Collection”. Verified complete 2026-12-06: all 37 files byte-identical to the remote, all 22 licences in place (see REMOTE-AUDIT-2026-12-06.md). The HMS repo is untouched (read only).

## What was collected

**22 families, 37 font files, 138.8 MB** (the `collection/` folder is 140 MB on disk including the licence files). All are TrueType: 21 variable files and 16 static.

| Group | Families |
| --- | --- |
| Chinese · display (5) | Ma Shan Zheng 马善政, Zhi Mang Xing 志莽行书, Liu Jian Mao Cao 刘建毛草, ZCOOL XiaoWei 站酷小薇, ZCOOL QingKe HuangYou 站酷庆科黄油体 |
| Chinese · text (4) | LXGW WenKai 霞鹜文楷 (Regular + Medium), LXGW Neo ZhiSong 霞鹜新致宋, Noto Serif SC 思源宋体 (VF), Noto Sans SC 思源黑体 (VF) |
| Latin · serif (4) | Fraunces, EB Garamond, Newsreader, Source Serif 4 (all variable + italic) |
| Latin · sans (3) | Inter, IBM Plex Sans, Instrument Sans (all variable + italic) |
| Latin · mono (2) | JetBrains Mono (VF + italic), IBM Plex Mono (Regular / Italic / Medium / SemiBold) |
| Latin · display (4) | Playfair Display, Instrument Serif, DM Serif Display, Bricolage Grotesque |

Licences: 21 × SIL OFL 1.1, plus 1 × IPA Font License 1.0 (LXGW Neo ZhiSong). IPA 1.0 is OSI-approved and allows redistribution, but modified versions must be renamed. I counted it as an "equivalent open licence". Drop that family if you want OFL/Apache/MIT only.

The Chinese display faces are each about 4–8 MB, but the CJK text faces are big: WenKai is about 25 MB per weight, Noto Serif SC 24 MB and Noto Sans SC 17 MB. Together they make up about 75% of the size.

## Sources

- Files from **google/fonts** (`raw.githubusercontent.com/google/fonts/main/ofl/<slug>/`): all families except LXGW. The upstream design repos (googlefonts/mashanzheng, rsms/inter, IBM/plex, …) are linked per font in README.md and fonts.json.
- **GitHub releases**: LXGW WenKai v1.530 (`lxgw/LxgwWenKai`) and LXGW Neo ZhiSong v1.071 (`lxgw/LxgwNeoZhiSong`).

## Verification

- Each file was checked for TrueType magic bytes and parsed with fontTools (family name, glyph count, variable axes). All 37 passed, and the details are in `download-log.json`.
- Each licence was checked twice:
  - The upstream licence file was downloaded next to the fonts (`OFL.txt` / `LICENSE.txt`) and checked for the licence title.
  - The font's own embedded licence string (name ID 13) was read and matches: OFL in 36 files, and the opensource.org IPA URL in Neo ZhiSong.
- **Failed downloads: none.** The only first-run failure was a wrong guess at the Neo ZhiSong licence filename, which I fixed by using `LICENSE.md` from the repo.
- Specimens: `tools/check_specimens.py` confirms every `url()` path resolves. It also confirms that every Chinese font on each page covers every Chinese character on that page, with no missing glyphs.
- I took Firefox screenshots through Playwright (`tools/shoot.mjs`): no font-load errors, and I fixed the layout problems they showed. Chrome is not available on this VM, so the pages were not checked in Chrome.

## Reverse-index findings (`hms-font-reverse-index.md`)

- The HMS design system self-hosts **9 renamed faces from 8 upstream families**:
  - **HMS Serif** ← Noto Serif SC: the first-screen (首屏) font, titles, names and the 近现代 era.
  - **HMS Sans** ← Noto Sans SC: small UI text.
  - **HMS Latin** ← Inter: numbers with `tnum` / `cv11` / `ss01`.
  - Six era (朝代) faces:
    - HMS Brush ← Ma Shan Zheng
    - HMS Xing ← Zhi Mang Xing
    - HMS Kai / HMS Kai Medium ← LXGW WenKai
    - HMS Xiaowei ← ZCOOL XiaoWei
    - HMS Ming ← LXGW Neo ZhiSong
- **All 9 are in the collection**, with matching upstream file names for `pipeline/era-fonts.py`. Inter in the collection has `tnum`, `cv11` and `ss01` (checked). `pipeline/fonts.py` already pins Inter v4's `opsz` axis, so the file works as it is. Only the expected file names differ (`*-Variable.ttf` vs `*-VF.ttf` / `InterVariable.ttf`), so use the `HMS_*` env vars.
- **Gaps (intentional):** these appear only as fallbacks in the CSS font stacks. PingFang SC, Hiragino Sans GB, Microsoft YaHei, Songti SC / STSong / SimSun, Kaiti SC / STKaiti / KaiTi, SF Mono / Menlo / Consolas / ui-monospace are proprietary system fonts. HarmonyOS Sans SC's licence does not meet the open-licence bar. Each has an open-source stand-in in the collection, listed in the index. Source Han Serif SC is the same design as Noto Serif SC, so it is already covered.

## Specimens (`specimens/`, open locally)

1. `magazine-spread.html`: a two-page magazine spread. It uses ZCOOL XiaoWei + Fraunces for the headlines, a vertical Zhi Mang Xing quote, Noto Serif SC + Newsreader body text, a LXGW WenKai pull quote, a Playfair drop cap, Instrument Sans kickers, Inter tabular figures and IBM Plex Mono folios.
2. `book-cover.html`: a 史记 cover, title page and chapter opening. It uses Ma Shan Zheng + DM Serif Display, a Liu Jian Mao Cao watermark, LXGW Neo ZhiSong + EB Garamond small caps, a Zhi Mang Xing epigraph and a LXGW WenKai body.
3. `index.html`: a type-index sheet of all 22 families with licence and HMS tags. It is generated from fonts.json, with a ZCOOL QingKe HuangYou + Bricolage Grotesque header.

The Chinese texts are classical public-domain works (苏轼《赤壁赋》《念奴娇》, 司马迁《史记》《报任安书》, 张若虚《春江花月夜》). The English copy and translations were written for the specimens.

## Published

- **GitHub:** https://github.com/christopher47634/font-collection (main). All 22 families / 37 files uploaded 2026-12-05; audit 2026-12-06 confirmed every .ttf byte-identical and every licence in place (REMOTE-AUDIT-2026-12-06.md).
- **Notion:** catalogue page “字体合集 Font Collection” — 22 families in tables per category, linking to the repo.
- **Repo folder:** the whole `~/workspace/fonts` directory (`README.md`, `fonts.json`, `collection/` with licences, `specimens/`, `hms-font-reverse-index.md`, `tools/`, `.gitignore`). `.gitignore` excludes `tools/shots/` (local screenshots) and the internal-only files (`download-log.json`, `notion-create-args.json`, `tools/build_notion_page.py`).
  - At 140 MB this is within GitHub's limits, since the largest file is 25 MB, which is under the 50 MB warning and 100 MB block limits. Consider Git LFS for `*.ttf`, or publish the CJK text faces as release assets.
  - To rebuild: `python3 -I tools/download.py && python3 -I tools/build_catalog.py && python3 -I tools/build_index_specimen.py`.
- **Still open:** whether to keep the IPA-licensed Neo ZhiSong. If you mirror the repo, keep each font's licence file next to it, as OFL and IPA require.

No usage-limit errors were hit.
