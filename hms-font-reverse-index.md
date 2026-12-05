# HMS design system — font reverse-index

Source of truth read (read-only): `~/workspace/hms-main/repo/AGENTS.md` (sections 首屏性能约定, 全站质感升级 → 字体 / 小字 (HMS Sans), 朝代字体), cross-checked against `src/v3/eras.json`, `src/v3/fonts.css`, `src/v3/type.css`, `src/v3/app.css`, `src/v2/lab.css`, `pipeline/fonts.py` and `public/fonts/era/LICENSES.md`.

HMS never ships upstream font files directly: `pipeline/fonts.py` and `pipeline/era-fonts.py` subset each source font to the characters the site uses, convert to WOFF2, split by unicode-range and **rename to `HMS ×××`** (required by OFL/IPA for modified versions). So every HMS face below maps back to one upstream open-source font.

## 1. Self-hosted faces (all in this collection)

| HMS face | Role in the design | Upstream font | Source | Licence | In collection |
| --- | --- | --- | --- | --- | --- |
| **HMS Serif** | 首屏字体 + site-wide titles, person names, quotations (12 unicode-range shards; shard 0 = first-screen characters, not preloaded; held back on slow networks via `:root[data-hold-serif]`). Also the 近现代 era face (names 700, text). Weight axis cut to 400–800. | Noto Serif SC 思源宋体 (variable) | https://github.com/notofonts/noto-cjk · GF build https://github.com/google/fonts/tree/main/ofl/notoserifsc | OFL-1.1 | ✅ `collection/chinese/text/noto-serif-sc/NotoSerifSC-Variable.ttf` |
| **HMS Sans** | Small Chinese UI text 10–19 px (meta 12, labels 11, legends 11.5; Chinese min 11.5 px) — replaces Microsoft YaHei. Weight 400–600. | Noto Sans SC 思源黑体 (variable) | https://github.com/notofonts/noto-cjk · GF build https://github.com/google/fonts/tree/main/ofl/notosanssc | OFL-1.1 | ✅ `collection/chinese/text/noto-sans-sc/NotoSansSC-Variable.ttf` |
| **HMS Latin** | All Latin letters and numerals, first in `--font-sans` and `--font-mono`; `tnum`, `cv11`, `ss01` features kept for tabular numbers. | Inter (variable) | https://github.com/rsms/inter | OFL-1.1 | ✅ `collection/latin/sans/inter/Inter-Variable.ttf` (v4.001; `tnum`/`cv11`/`ss01` present — verified) |
| **HMS Brush** | 朝代字体: names, 先秦·秦汉 (古拙) | Ma Shan Zheng 马善政毛笔楷书 | https://github.com/googlefonts/mashanzheng | OFL-1.1 | ✅ `collection/chinese/display/ma-shan-zheng/` |
| **HMS Xing** | 朝代字体: names, 三国·魏晋南北朝 (only ≥18 px; `size-adjust: 122%`; small sizes fall back to Kai) | Zhi Mang Xing 志莽行书 | https://github.com/googlefonts/zhimangxing | OFL-1.1 | ✅ `collection/chinese/display/zhi-mang-xing/` |
| **HMS Kai Medium** | 朝代字体: names, 隋唐·五代 | LXGW WenKai Medium 霞鹜文楷 中粗 | https://github.com/lxgw/LxgwWenKai | OFL-1.1 | ✅ `collection/chinese/text/lxgw-wenkai/LXGWWenKai-Medium.ttf` (v1.530) |
| **HMS Kai** | 朝代字体: body text for 古拙 / 魏晋 / 唐 groups (bios, cards, reading panel, K-line detail, event bar, canvas node cards) | LXGW WenKai Regular 霞鹜文楷 | https://github.com/lxgw/LxgwWenKai | OFL-1.1 | ✅ `collection/chinese/text/lxgw-wenkai/LXGWWenKai-Regular.ttf` (v1.530) |
| **HMS Xiaowei** | 朝代字体: names, 宋·辽金西夏·元 | ZCOOL XiaoWei 站酷小薇 | https://github.com/googlefonts/zcool-xiaowei | OFL-1.1 | ✅ `collection/chinese/display/zcool-xiaowei/` |
| **HMS Ming** | 朝代字体: names for 明·清, body text for 宋 and 明·清 groups | LXGW Neo ZhiSong 霞鹜新致宋 | https://github.com/lxgw/LxgwNeoZhiSong | IPA-1.0 | ✅ `collection/chinese/text/lxgw-neozhisong/LXGWNeoZhiSong.ttf` (v1.071) |

Era map (from `src/v3/eras.json`): 古拙 Brush / Kai · 魏晋 Xing / Kai · 唐 Kai Medium / Kai · 宋 Xiaowei / Ming · 明 Ming / Ming · 近现代 Serif (700) / Serif.

**Result: 9 / 9 self-hosted HMS faces (8 upstream families) are in the collection, with licence files.**

## 2. Fallback / system fonts named in CSS stacks (gaps — intentionally not collected)

These appear only as fallbacks after the HMS faces, or in the legacy v2 lab view. They are platform fonts, not open source, so they can't be collected; the open-source stand-in already in the collection is listed.

| Font in CSS | Where | Why not collected | Open-source stand-in here |
| --- | --- | --- | --- |
| PingFang SC, Hiragino Sans GB | `--font-sans`, `--font-mono` fallbacks | Apple system fonts, proprietary | Noto Sans SC |
| Microsoft YaHei / YaHei UI | same | Microsoft system font, proprietary | Noto Sans SC |
| HarmonyOS Sans SC | same | Huawei's free-of-charge licence is not OFL/Apache/MIT-equivalent (no redistribution of modified versions) — fails the licence bar | Noto Sans SC |
| Songti SC, STSong, SimSun | `--font-serif` / v2 `--serif` fallbacks | System fonts, proprietary | Noto Serif SC / LXGW Neo ZhiSong |
| Source Han Serif SC | `--font-serif` fallback | Same design as Noto Serif SC (OFL); Noto is the GF-packaged build | Noto Serif SC (equivalent) |
| Kaiti SC, STKaiti, KaiTi | v2 `lab.css` `.v2tip blockquote` | System fonts, proprietary | LXGW WenKai |
| ui-monospace, SF Mono, Menlo, Consolas | v2 `lab.css` `--mono` | System fonts, proprietary | JetBrains Mono, IBM Plex Mono |
| system-ui | final fallback | Generic keyword | — |

## 3. Notes for anyone rebuilding HMS fonts from this collection

- `pipeline/fonts.py` looks for `NotoSerifSC-VF.ttf`, `NotoSansSC-VF.ttf`, `InterVariable.ttf` under `C:\Windows\Fonts`, or `HMS_SERIF` / `HMS_SANS` / `HMS_LATIN` env vars — point those at the collection files (names differ: `NotoSerifSC-Variable.ttf`, `NotoSansSC-Variable.ttf`, `Inter-Variable.ttf`). The Inter v4 file has an `opsz` axis (14–32); fonts.py already pins `opsz` to 14 and cuts `wght` to 300–700, so the collection file works as-is.
- `pipeline/era-fonts.py` expects the source files listed in `eras.json` (`MaShanZheng-Regular.ttf`, `ZhiMangXing-Regular.ttf`, `ZCOOLXiaoWei-Regular.ttf`, `LXGWWenKai-Regular.ttf`, `LXGWWenKai-Medium.ttf`, `LXGWNeoZhiSong.ttf`) — the collection keeps exactly these file names.
- Versions in the collection are current upstream (WenKai v1.530, Neo ZhiSong v1.071); the HMS subsets may have been built from older versions, so a rebuild can change glyphs slightly.
