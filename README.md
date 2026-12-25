# A Life in Liberty — Bulgarian translation

Bulgarian translation project for *A Life in Liberty: Liber Amicorum in Honor of Hans-Hermann Hoppe*, edited by Jörg Guido Hülsmann and Stephan Kinsella (Papinian Press, Houston, Texas, 2024). The original is published under the Creative Commons Attribution 4.0 International License (CC BY 4.0).

## Layout

| Path | Content |
|---|---|
| `source/` | Official EPUB, PDF, and Word files (kept locally only; excluded from Git by `.gitignore`) |
| `en/` | English text extracted from the corrected EPUB, one Markdown file per section |
| `en/images/` | Publisher logo, front portrait, and chapter figures |
| `bg/` | Bulgarian translation, one file per `en/` file, same structure |
| `tools/extract_epub.py` | EPUB → `en/` extractor (needs BeautifulSoup) |
| `tools/validate_en.py` | Checks footnote integrity, leftover HTML, soft hyphens, and image links in `en/` |
| `tools/check_parity.py` | Checks 1:1 structure between `en/` and `bg/` (Python 3 standard library only) |
| `tools/check_bg_text.py` | Extra Bulgarian text checks (straight quotes, unaccented Стефан, `[CHECK]` markers) |
| `glossary.md` | Terms, names, existing Bulgarian editions; locked Rothbard-at-100 decisions carried over |
| `style.md` | Translation and formatting rules carried over from *Rothbard at 100* |

## Source

- EPUB: `hoppe-life-in-liberty-corrections-2024-11-05.epub` (2,688,876 bytes, SHA-256 `433f7200b6c71aed72693af907b5a6040e0386b629a3deea58e078fca6313f9a`).
- PDF: `hoppe-life-in-liberty-corrections-2024-11-05.pdf` (5,421,057 bytes, 412 pages, SHA-256 `fe55a57aed7523b9168d99b9de6cefa392360813e3ce7e237e1be895d7bcfbfb`). Same corrected second printing, October 2024.
- Word files: `hoppe-life-in-liberty-word-files.zip` (1,476,629 bytes), unpacked locally in `source/word/`.
- Landing page: https://stephankinsella.com/hoppe-liber-amicorum/

The English files were extracted from the EPUB. The copyright page and the contents page numbers were checked against the PDF, because the EPUB copyright page omits the publisher line and the back-cover photo line, and the EPUB contents has no page numbers.

## English files (measured)

Word counts are whitespace-separated tokens of the Markdown, including footnote text and Markdown markers.

| File | Words | Footnotes | Images |
|---|---:|---:|---:|
| `00-frontmatter.md` | 592 | 0 | 2 |
| `01-preface.md` | 451 | 0 | 0 |
| `02-part-one.md` | 7 | 0 | 0 |
| `03-ch01-gulcin-imre-hoppe-life-with-a-freedom-fighter.md` | 985 | 1 | 0 |
| `04-ch02-dalton-dedicated.md` | 287 | 0 | 0 |
| `05-ch03-nick-hoppe-a-father.md` | 1,103 | 0 | 0 |
| `06-ch04-rockwell-in-honor-of-hans-hoppe.md` | 816 | 2 | 0 |
| `07-ch05-iglody-a-beacon-of-light.md` | 1,665 | 1 | 0 |
| `08-ch06-forbush-two-weddings-and-a-foundation.md` | 1,099 | 3 | 0 |
| `09-ch07-herbener-the-triumph-of-hans-hermann-hoppe.md` | 826 | 4 | 0 |
| `10-ch08-grozinger-a-warrior-spirit.md` | 435 | 0 | 0 |
| `11-ch09-richard-2006-was-a-good-year.md` | 1,071 | 0 | 0 |
| `12-ch10-jacob-a-heartfelt-tribute-to-my-good-friend-hans.md` | 3,457 | 9 | 0 |
| `13-ch11-baykal-a-series-of-fortunate-events.md` | 545 | 0 | 0 |
| `14-ch12-barr-principled.md` | 1,116 | 2 | 0 |
| `15-ch13-morin-my-dinner-with-professor-hoppe.md` | 718 | 4 | 0 |
| `16-part-two.md` | 7 | 0 | 0 |
| `17-ch14-gabb-the-pope-of-libertarianism.md` | 3,212 | 10 | 0 |
| `18-ch15-thornton-hans-hoppe-is-no-revolutionary.md` | 1,414 | 1 | 0 |
| `19-ch16-polleit-hoppe-turned-me-into-an-extreme-apriorist.md` | 4,230 | 19 | 0 |
| `20-ch17-gertchev-the-humble-hero-of-truth.md` | 3,166 | 8 | 0 |
| `21-ch18-taghizadegan-an-austrian-perspective-on-hans-hermann-hoppe-and-the-proper.md` | 2,169 | 0 | 0 |
| `22-ch19-chiocca-hoppe-and-the-current-stage-of-austro-libertarianism-in-braz.md` | 3,926 | 18 | 0 |
| `23-ch20-sima-from-the-foundations-to-the-overlooked-problems-of-today.md` | 967 | 0 | 0 |
| `24-ch21-grau-on-argumentation-ethics-human-nature-and-law.md` | 6,168 | 27 | 0 |
| `25-ch22-gebauer-an-intellectual-provocateur.md` | 1,215 | 1 | 0 |
| `26-ch23-haffner-transforming-toward-hoppean-security-production.md` | 6,553 | 47 | 0 |
| `27-part-three.md` | 7 | 0 | 0 |
| `28-ch24-deist-a-note-on-hoppe-s-open-borders-critics.md` | 1,850 | 4 | 0 |
| `29-ch25-howden-immigration-and-the-subsistence-fund.md` | 5,874 | 5 | 0 |
| `30-part-four.md` | 6 | 0 | 0 |
| `31-ch26-french-hoppe-on-time-preference-and-democracy.md` | 1,893 | 15 | 0 |
| `32-ch27-bouillon-democracy-and-philanthropy.md` | 5,070 | 20 | 0 |
| `33-ch28-mueller-should-political-parties-be-abolished.md` | 5,326 | 25 | 0 |
| `34-ch29-wong-hoppe-on-democracy-and-prosperity.md` | 709 | 2 | 0 |
| `35-part-five.md` | 7 | 0 | 0 |
| `36-ch30-van-dun-law-argumentation-ethics-hoppe-and-me.md` | 5,074 | 29 | 0 |
| `37-ch31-fusillo-crime-governments-and-psychopathology-from-a-praxeological-p.md` | 5,105 | 33 | 0 |
| `38-ch32-durr-the-ethics-of-physics.md` | 5,730 | 23 | 4 |
| `39-ch33-kinsella-defamation-as-a-type-of-intellectual-property.md` | 9,300 | 52 | 0 |
| `40-part-six.md` | 5 | 0 | 0 |
| `41-ch34-salonia-medieval-christendom-and-libertarianism.md` | 1,934 | 4 | 0 |
| `42-ch35-bagus-the-use-of-private-property-in-a-state-culture.md` | 4,523 | 9 | 0 |
| `43-ch36-togel-one-thousand-liechtensteins.md` | 956 | 1 | 0 |
| `44-ch37-israel-was-milton-friedman-a-causal-realist.md` | 5,133 | 29 | 0 |
| `45-ch38-nef-keep-off-is-a-good-maxim.md` | 2,194 | 0 | 0 |
| `46-ch39-carpio-a-hoppean-alternative-to-hayek-s-spontaneous-order.md` | 4,314 | 5 | 2 |
| `47-ch40-hulsmann-the-economics-of-metaphysics.md` | 5,947 | 3 | 0 |
| `48-ch41-dilorenzo-some-of-my-favorite-hoppe-quotes.md` | 588 | 9 | 0 |
| `49-editors-and-contributors.md` | 1,168 | 0 | 0 |
| **Total** | **120,913** | **425** | **8** |

## Not extracted

- The English back-of-book index, PDF pages 397–411 (printed pages 385–399), is intentionally not extracted. The Bulgarian index must be built from the final Bulgarian layout.
- Cover-only EPUB pages and the duplicate cover image are not extracted. PDF page 412 is blank.

## Checks

```
python3 tools/validate_en.py
python3 tools/check_parity.py --self en   # footnote integrity of the English files
python3 tools/check_parity.py             # en/ vs bg/ parity
```

`check_parity.py --self en` reports chapter 30 (`36-ch30-van-dun-law-argumentation-ethics-hoppe-and-me.md`) as missing a reference for footnote 6. The reference is present, but it is followed immediately by a colon (`[^6]: “The fundamental principle…”`), and the checker treats any `[^n]:` as a definition. `tools/validate_en.py` counts that reference correctly.

## Attribution (CC BY 4.0)

*A Life in Liberty: Liber Amicorum in Honor of Hans-Hermann Hoppe*, edited by Jörg Guido Hülsmann and Stephan Kinsella. Papinian Press, Houston, Texas, 2024. Copyright © 2024, Jörg Guido Hülsmann, Stephan Kinsella and the respective authors. Published under a Creative Commons Attribution (CC BY) 4.0 International License, https://creativecommons.org/licenses/by/4.0/.
