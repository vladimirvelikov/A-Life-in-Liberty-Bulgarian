# Style guide

Starting base for *A Life in Liberty: Liber Amicorum in Honor of Hans-Hermann Hoppe* (Jörg Guido Hülsmann and Stephan Kinsella, eds., Papinian Press, 2024).

Status: rules below were **approved by Vlado (2026-12-24)** for *Rothbard at 100* and are carried over. References to Rothbard-only files are adapted to this book. Book-specific title decisions are in `glossary.md` (locked by Vlado, 2026-12-25).

## 1. Structure: 1:1 with the English

- `bg/<file>.md` mirrors `en/<file>.md`: same file name, same headings (same levels), same block order, same number of paragraphs, block quotes, list items, tables and figures.
- Footnotes keep their numbers: `[^12]` in the text and `[^12]:` at the end of the file. Do not renumber, merge or split footnotes.
- Author notes printed unnumbered at the foot of a chapter’s opening page are kept as a paragraph starting `*[Author note ...]*`, in the same place as in `en/` (after the body, before the footnotes).
- Section breaks shown as ornaments in print are `* * *`.
- Figures are kept as images in `en/images/`; translate only captions.
- Tables are Markdown tables; translate row labels and headers, keep numbers as printed (the source uses decimal commas, e.g. `4,5M€`).
- After each chapter run `python3 tools/check_parity.py <file>.md`.

## 2. Citations and bibliography

- English bibliographic citations (author, *title*, publisher, year, page, URL) stay **unchanged and in English**, in footnotes and in chapter reference lists. This book has no separate back-of-book bibliography.
- Only the surrounding prose of a footnote is translated ("See", "quoted in", "emphasis added" → „Вж.“, „цитирано в“, „курсивът е добавен“).
- Book and article titles mentioned in running text are translated only if a confirmed Bulgarian edition exists (see `glossary.md`); otherwise keep the English title in italics and optionally add a Bulgarian rendering in brackets at first mention.
- Chapter reference-list entries are kept in English.

## 3. Contents, index, page numbers

- The Contents list in `00-frontmatter.md` keeps the English print page numbers only as a record. Rebuild the Bulgarian contents from the final Bulgarian layout.
- The English back-of-book index (PDF pages 397–411, printed pages 385–399) is **not** extracted and **not** translated. Build a new index from the final Bulgarian layout.

## 4. Voice

- Keep each contributor’s voice: Hoppe’s long formal sentences, Tucker’s and French’s conversational tone, Kinsella’s footnote-heavy legal style, Polleit’s technical prose. Do not flatten them into one style.
- Keep first person, rhetorical questions, and emphasis as in the source.

## 5. Bulgarian typography

- Quotation marks: „...“ (Bulgarian style). Nested quotes: „... «...» ...“ (angle quotes / guillemets).
- Dash: use the em dash „—“ with spaces, as Bulgarian typography does, for parenthetical dashes. Keep en dash „–“ for ranges (pp. 17–19).
- Ellipsis: … (single character), as in the source.
- Apostrophes in English citations stay as in the source.
- Foreign terms stay in italics and in their original spelling: *a priori*, *Handeln*, *ceteris paribus*, *wertfrei*, *Gedenkschrift*, *idem*, *ibid.* (*Festschrift* → „юбилеен сборник“; *laissez-faire* → „свобода на инициативата“, with *(*laissez-faire*)* at first mention.)
- Titles of books and journals in running text: italics, as in the English.
- Numbers: follow Bulgarian usage in running text; keep numbers in citations as printed.

## 6. Uncertainty marker

- Anything uncertain (term, name, quotation, damaged OCR) is marked `[CHECK: short note]` in `bg/`. All markers must be resolved before delivery.
- Never invent missing text, citations or Bulgarian titles.

## 7. Figures and front-matter images

- Figures and the front-matter portrait and publisher logo are kept as images in `en/images/`. Translate captions only.
- This book has no scanned appendix.

## 8. Attribution for exports (CC BY 4.0)

Every export must carry this notice (Bulgarian wording to be confirmed by Vlado):

> *A Life in Liberty: Liber Amicorum in Honor of Hans-Hermann Hoppe*, edited by Jörg Guido Hülsmann and Stephan Kinsella. Papinian Press (Houston, Texas), 2024. Copyright © 2024 Jörg Guido Hülsmann, Stephan Kinsella, and the respective authors. Published under the Creative Commons Attribution 4.0 International License (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/.
> Bulgarian translation by [translator name], [year]. This translation is also licensed under CC BY 4.0. Changes: translated into Bulgarian; index rebuilt.

License text: the copyright page of the source says “Published under a Creative Commons Attribution (CC BY) 4.0 International License”.
