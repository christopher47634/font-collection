# Open-source font collection — Chinese + Latin

22 families · 37 font files · 138.8 MB · every licence checked against the upstream source (licence file downloaded next to the fonts, and the font's own embedded licence string matched).

All fonts are free to use, embed and redistribute under **SIL OFL 1.1**, except LXGW Neo ZhiSong (**IPA Font License 1.0**, OSI-approved). Under both licences, modified versions (e.g. subsets) must be renamed and keep the licence; the fonts may not be sold on their own.

- Machine-readable catalog: [`fonts.json`](fonts.json)
- Specimens: [`specimens/`](specimens/) — open the HTML files locally
- HMS design-system font map: [`hms-font-reverse-index.md`](hms-font-reverse-index.md)
- Rebuild: `python3 -I tools/download.py && python3 -I tools/build_catalog.py`

★ = used by the HMS design system.

## Chinese · Display

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [Ma Shan Zheng](https://github.com/googlefonts/mashanzheng) 马善政毛笔楷书 ★ | Brush regular script (楷书), single weight | [OFL-1.1](collection/chinese/display/ma-shan-zheng/OFL.txt) | Headlines, names, cover titles with ancient / ink-brush character | Heavy, wet brush kaishu — dignified and archaic without being hard to read. | [`MaShanZheng-Regular.ttf`](collection/chinese/display/ma-shan-zheng/MaShanZheng-Regular.ttf) 5.6 MB |
| [Zhi Mang Xing](https://github.com/googlefonts/zhimangxing) 志莽行书 ★ | Running script (行书), single weight | [OFL-1.1](collection/chinese/display/zhi-mang-xing/OFL.txt) | Large display only (≥18px): pull quotes, chapter openers, signatures | Flowing xingshu with real calligraphic rhythm; sits small on the body, so size it up (~120%). | [`ZhiMangXing-Regular.ttf`](collection/chinese/display/zhi-mang-xing/ZhiMangXing-Regular.ttf) 3.9 MB |
| [Liu Jian Mao Cao](https://github.com/googlefonts/liujianmaocao) 刘建毛草 | Cursive grass script (草书), single weight | [OFL-1.1](collection/chinese/display/liu-jian-mao-cao/OFL.txt) | One- to four-character display accents, seals-of-mood, poster titles | Expressive caoshu — gorgeous as a gesture, illegible as text; use like an illustration. | [`LiuJianMaoCao-Regular.ttf`](collection/chinese/display/liu-jian-mao-cao/LiuJianMaoCao-Regular.ttf) 4.7 MB |
| [ZCOOL XiaoWei](https://github.com/googlefonts/zcool-xiaowei) 站酷小薇 ★ | Song-style title face (宋风标题), single weight | [OFL-1.1](collection/chinese/display/zcool-xiaowei/OFL.txt) | Magazine headlines and section titles with a literary, Song-dynasty print feel | A slender, high-contrast Song display cut — elegant and a little bookish. | [`ZCOOLXiaoWei-Regular.ttf`](collection/chinese/display/zcool-xiaowei/ZCOOLXiaoWei-Regular.ttf) 6.0 MB |
| [ZCOOL QingKe HuangYou](https://github.com/googlefonts/zcool-qingke-huangyou) 站酷庆科黄油体 | Geometric bold display sans, single weight | [OFL-1.1](collection/chinese/display/zcool-qingke-huangyou/OFL.txt) | Posters, modern headlines, editorial kickers | Squared-off, condensed and punchy — the contemporary counterweight to the brush faces. | [`ZCOOLQingKeHuangYou-Regular.ttf`](collection/chinese/display/zcool-qingke-huangyou/ZCOOLQingKeHuangYou-Regular.ttf) 7.9 MB |

## Chinese · Text

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [LXGW WenKai](https://github.com/lxgw/LxgwWenKai) 霞鹜文楷 ★ | Kai (楷体) text face, Regular + Medium (v1.530) | [OFL-1.1](collection/chinese/text/lxgw-wenkai/OFL.txt) | Long-form reading, essays, captions, notes; Medium for names and subheads | A warm, legible kaishu built on Klee One — the friendliest Chinese body face in open source. | [`LXGWWenKai-Regular.ttf`](collection/chinese/text/lxgw-wenkai/LXGWWenKai-Regular.ttf) 24.7 MB<br>[`LXGWWenKai-Medium.ttf`](collection/chinese/text/lxgw-wenkai/LXGWWenKai-Medium.ttf) 24.6 MB |
| [LXGW Neo ZhiSong](https://github.com/lxgw/LxgwNeoZhiSong) 霞鹜新致宋 ★ | Ming / Song (明朝体) text face, single weight (v1.071) | [IPA-1.0](collection/chinese/text/lxgw-neozhisong/LICENSE.txt) | Book body text, literary layouts, classical quotations | Crisp Ming-style serif derived from IPAmj Mincho — reads like a well-printed Chinese book. | [`LXGWNeoZhiSong.ttf`](collection/chinese/text/lxgw-neozhisong/LXGWNeoZhiSong.ttf) 10.0 MB |
| [Noto Serif SC](https://github.com/notofonts/noto-cjk) 思源宋体 ★ | Song serif, variable weight 200–900 | [OFL-1.1](collection/chinese/text/noto-serif-sc/OFL.txt) | Headlines through body; the workhorse Chinese serif | Adobe/Google pan-CJK Song: neutral, complete, and handsome at every weight. | [`NotoSerifSC-Variable.ttf`](collection/chinese/text/noto-serif-sc/NotoSerifSC-Variable.ttf) 24.0 MB |
| [Noto Sans SC](https://github.com/notofonts/noto-cjk) 思源黑体 ★ | Hei sans, variable weight 100–900 | [OFL-1.1](collection/chinese/text/noto-sans-sc/OFL.txt) | UI text, captions, small print, data labels | The clear, even Chinese sans — the right choice whenever text gets small. | [`NotoSansSC-Variable.ttf`](collection/chinese/text/noto-sans-sc/NotoSansSC-Variable.ttf) 16.9 MB |

## Latin · Serif

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [Fraunces](https://github.com/undercasetype/Fraunces) | 'Old Style soft' serif, variable (opsz 9–144, wght 100–900, SOFT, WONK) + italic | [OFL-1.1](collection/latin/serif/fraunces/OFL.txt) | Display headlines at large optical size; also good text at opsz 9–14 | Wonky, soft-shouldered Cooper-ish display — characterful, warm, very 2020s editorial. | [`Fraunces-Variable.ttf`](collection/latin/serif/fraunces/Fraunces-Variable.ttf) 352 KB<br>[`Fraunces-Italic-Variable.ttf`](collection/latin/serif/fraunces/Fraunces-Italic-Variable.ttf) 405 KB |
| [EB Garamond](https://github.com/octaviopardo/EBGaramond12) | Garamond revival, variable 400–800 + italic | [OFL-1.1](collection/latin/serif/eb-garamond/OFL.txt) | Book text, title pages, classical and literary settings | Claude Garamont's 16th-century romans, faithfully revived — the timeless book face. | [`EBGaramond-Variable.ttf`](collection/latin/serif/eb-garamond/EBGaramond-Variable.ttf) 831 KB<br>[`EBGaramond-Italic-Variable.ttf`](collection/latin/serif/eb-garamond/EBGaramond-Italic-Variable.ttf) 737 KB |
| [Newsreader](https://github.com/productiontype/Newsreader) | Transitional news serif, variable (opsz 6–72, wght 200–800) + italic | [OFL-1.1](collection/latin/serif/newsreader/OFL.txt) | Magazine and long-form body text, decks, captions | Production Type's news face — sturdy, compact and highly readable on screen. | [`Newsreader-Variable.ttf`](collection/latin/serif/newsreader/Newsreader-Variable.ttf) 441 KB<br>[`Newsreader-Italic-Variable.ttf`](collection/latin/serif/newsreader/Newsreader-Italic-Variable.ttf) 484 KB |
| [Source Serif 4](https://github.com/adobe-fonts/source-serif) | Fournier-style transitional serif, variable (opsz 8–60, wght 200–900) + italic | [OFL-1.1](collection/latin/serif/source-serif-4/OFL.txt) | Reports, documentation, academic body text | Adobe's calm, precise serif; pairs naturally with Noto Serif SC (same design lineage). | [`SourceSerif4-Variable.ttf`](collection/latin/serif/source-serif-4/SourceSerif4-Variable.ttf) 1.2 MB<br>[`SourceSerif4-Italic-Variable.ttf`](collection/latin/serif/source-serif-4/SourceSerif4-Italic-Variable.ttf) 835 KB |

## Latin · Sans

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [Inter](https://github.com/rsms/inter) ★ | Neo-grotesque UI sans, variable (opsz 14–32, wght 100–900) + italic | [OFL-1.1](collection/latin/sans/inter/OFL.txt) | Interfaces, data, captions, tabular numbers (tnum) | The modern screen sans: neutral, exhaustive OpenType features, superb tabular figures. | [`Inter-Variable.ttf`](collection/latin/sans/inter/Inter-Variable.ttf) 856 KB<br>[`Inter-Italic-Variable.ttf`](collection/latin/sans/inter/Inter-Italic-Variable.ttf) 885 KB |
| [IBM Plex Sans](https://github.com/IBM/plex) | Grotesque with engineered details, variable (wdth 75–100, wght 100–700) + italic | [OFL-1.1](collection/latin/sans/ibm-plex-sans/OFL.txt) | Corporate/editorial sans, captions, technical writing | Plex's squared curves and ink-trap-like joins give it a humane, engineered voice. | [`IBMPlexSans-Variable.ttf`](collection/latin/sans/ibm-plex-sans/IBMPlexSans-Variable.ttf) 525 KB<br>[`IBMPlexSans-Italic-Variable.ttf`](collection/latin/sans/ibm-plex-sans/IBMPlexSans-Italic-Variable.ttf) 586 KB |
| [Instrument Sans](https://github.com/Instrument/instrument-sans) | Contemporary grotesque, variable (wdth 75–100, wght 400–700) + italic | [OFL-1.1](collection/latin/sans/instrument-sans/OFL.txt) | Brand/editorial sans, kickers, navigation, small caps-like labels | Crisp and slightly condensed — a sharp, fashionable alternative to Inter. | [`InstrumentSans-Variable.ttf`](collection/latin/sans/instrument-sans/InstrumentSans-Variable.ttf) 190 KB<br>[`InstrumentSans-Italic-Variable.ttf`](collection/latin/sans/instrument-sans/InstrumentSans-Italic-Variable.ttf) 197 KB |

## Latin · Mono

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono) | Code monospace, variable 100–800 + italic | [OFL-1.1](collection/latin/mono/jetbrains-mono/OFL.txt) | Code, data tables, technical captions | Tall x-height and calm forms; the most comfortable coding mono in long sessions. | [`JetBrainsMono-Variable.ttf`](collection/latin/mono/jetbrains-mono/JetBrainsMono-Variable.ttf) 183 KB<br>[`JetBrainsMono-Italic-Variable.ttf`](collection/latin/mono/jetbrains-mono/JetBrainsMono-Italic-Variable.ttf) 187 KB |
| [IBM Plex Mono](https://github.com/IBM/plex) | Typewriter-flavoured monospace; static Regular, Italic, Medium, SemiBold | [OFL-1.1](collection/latin/mono/ibm-plex-mono/OFL.txt) | Editorial mono: folios, metadata, kickers, footnotes, code | Mono with personality — slab-ish serifs and a lovely italic; great for print metadata. | [`IBMPlexMono-Regular.ttf`](collection/latin/mono/ibm-plex-mono/IBMPlexMono-Regular.ttf) 132 KB<br>[`IBMPlexMono-Italic.ttf`](collection/latin/mono/ibm-plex-mono/IBMPlexMono-Italic.ttf) 141 KB<br>[`IBMPlexMono-Medium.ttf`](collection/latin/mono/ibm-plex-mono/IBMPlexMono-Medium.ttf) 134 KB<br>[`IBMPlexMono-SemiBold.ttf`](collection/latin/mono/ibm-plex-mono/IBMPlexMono-SemiBold.ttf) 137 KB |

## Latin · Display

| Font | Style | Licence | Intended use | Character | Files |
| --- | --- | --- | --- | --- | --- |
| [Playfair Display](https://github.com/clauseggers/Playfair) | High-contrast Didone-ish display, variable 400–900 + italic | [OFL-1.1](collection/latin/display/playfair-display/OFL.txt) | Magazine headlines and covers at large sizes | Fashion-magazine contrast with hairline serifs; the italic is especially lush. | [`PlayfairDisplay-Variable.ttf`](collection/latin/display/playfair-display/PlayfairDisplay-Variable.ttf) 294 KB<br>[`PlayfairDisplay-Italic-Variable.ttf`](collection/latin/display/playfair-display/PlayfairDisplay-Italic-Variable.ttf) 272 KB |
| [Instrument Serif](https://github.com/Instrument/instrument-serif) | Condensed display serif, Regular + Italic | [OFL-1.1](collection/latin/display/instrument-serif/OFL.txt) | Large headlines, covers, pull quotes | Tight, refined and quietly luxurious — headline serif that saves horizontal space. | [`InstrumentSerif-Regular.ttf`](collection/latin/display/instrument-serif/InstrumentSerif-Regular.ttf) 68 KB<br>[`InstrumentSerif-Italic.ttf`](collection/latin/display/instrument-serif/InstrumentSerif-Italic.ttf) 70 KB |
| [DM Serif Display](https://github.com/googlefonts/dm-fonts) | Transitional high-contrast display serif, Regular + Italic | [OFL-1.1](collection/latin/display/dm-serif-display/OFL.txt) | Headlines, drop caps, book-cover titles | Plump, high-contrast and confident; reads beautifully big and dark. | [`DMSerifDisplay-Regular.ttf`](collection/latin/display/dm-serif-display/DMSerifDisplay-Regular.ttf) 75 KB<br>[`DMSerifDisplay-Italic.ttf`](collection/latin/display/dm-serif-display/DMSerifDisplay-Italic.ttf) 70 KB |
| [Bricolage Grotesque](https://github.com/ateliertriay/bricolage) | Quirky grotesque, variable (opsz 12–96, wdth 75–100, wght 200–800) | [OFL-1.1](collection/latin/display/bricolage-grotesque/OFL.txt) | Expressive sans headlines, posters, kickers | French-flavoured grotesque with ink traps that grow at display sizes — playful but disciplined. | [`BricolageGrotesque-Variable.ttf`](collection/latin/display/bricolage-grotesque/BricolageGrotesque-Variable.ttf) 399 KB |

## Layout

```
collection/<chinese|latin>/<category>/<font-id>/<font files> + OFL.txt | LICENSE.txt
```
