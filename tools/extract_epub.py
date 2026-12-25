#!/usr/bin/env python3
"""Extract A Life in Liberty (corrected EPUB, 2024-11-05) into en/*.md.

Reads source/hoppe-life-in-liberty-corrections-2024-11-05.epub.
Skips cover-only pages and the English back-of-book Index.
Contents page numbers are taken from the matching PDF contents (the EPUB contents has no page numbers).
Copyright lines that the EPUB omits are taken from the PDF copyright page of the same printing.
"""
import os
import re
import shutil
import zipfile
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPUB = os.path.join(ROOT, "source", "hoppe-life-in-liberty-corrections-2024-11-05.epub")
EN = os.path.join(ROOT, "en")
IMG = os.path.join(EN, "images")

def classes(el):
    if not isinstance(el, Tag):
        return []
    c = el.get("class") or []
    if isinstance(c, str):
        return c.split()
    return list(c)

def has_class(el, name):
    return any(name == x or x.startswith(name) for x in classes(el))

def class_has(el, fragment):
    return any(fragment in x for x in classes(el))

def norm_ws(s):
    s = s.replace("\u00ad", "").replace("\u00a0", " ").replace("\ufffc", "")
    s = s.replace("\r", " ").replace("\n", " ").replace("\t", " ")
    s = re.sub(r" {2,}", " ", s)
    return s

def looks_like_url(s):
    t = re.sub(r"\s+", "", s)
    return t.startswith("http://") or t.startswith("https://") or t.startswith("www.")

def anchor_is_italic(a):
    spans = [c for c in a.children if isinstance(c, Tag)]
    texts = [c for c in a.children if isinstance(c, NavigableString) and str(c).strip()]
    if texts or not spans:
        return False
    return all(is_italic_span(c) for c in spans)

def italicish(el):
    return is_italic_span(el) or (isinstance(el, Tag) and el.name == "a" and anchor_is_italic(el))

def merge_italics_across_links(root):
    """Join italic text split by a link boundary, e.g. italic T + italic linked rest."""
    for parent in [root] + list(root.find_all(True)):
        changed = True
        while changed:
            changed = False
            children = list(parent.children)
            i = 0
            while i < len(children) - 1:
                a = children[i]
                b = children[i + 1]
                if italicish(a) and italicish(b):
                    # move b's content into a, keeping italics
                    if a.name == "a" and b.name == "span":
                        # append italic content inside the link
                        for child in list(b.children):
                            a.append(child.extract())
                        b.extract()
                    elif a.name == "span" and b.name == "a":
                        # prepend span content into the link's first italic span if possible
                        first = next((c for c in b.children if isinstance(c, Tag)), None)
                        if first is not None and is_italic_span(first):
                            for child in reversed(list(a.children)):
                                first.insert(0, child.extract() if isinstance(child, Tag) else child)
                            # if a had plain strings, they moved
                            a.extract()
                        else:
                            i += 1
                            continue
                    elif a.name == "span" and b.name == "span":
                        for child in list(b.children):
                            a.append(child.extract())
                        b.extract()
                    else:
                        i += 1
                        continue
                    changed = True
                    break
                i += 1

def render_inline(node, in_link=False):
    if isinstance(node, NavigableString):
        text = str(node)
        text = text.replace("\u00ad", "").replace("\ufffc", "")
        text = text.replace("\u00a0", " ")
        text = text.replace("\n", " ").replace("\r", " ").replace("\t", " ")
        text = text.replace("*", r"\*")
        return text
    if not isinstance(node, Tag):
        return ""
    if node.name in ("script", "style"):
        return ""
    if node.name == "br":
        return " "
    if node.name == "img":
        return ""
    cls = classes(node)
    # footnote marker
    if any("Footnote-InText-Number" in x for x in cls):
        num = node.get_text(strip=True)
        return f"[^{num}]"
    if node.name == "a" and any("Footnote" in x for x in cls):
        # anchors inside footnote numbers are handled by parent span; if reached directly, emit marker only when parent isn't the in-text span
        return "".join(render_inline(c) for c in node.children)
    inner = "".join(render_inline(c) for c in node.children)
    if node.name == "a":
        href = node.get("href") or ""
        visible = inner
        if looks_like_url(visible):
            compact = re.sub(r"\s+", "", visible.replace(r"\*", "*"))
            # Drop line-break spaces inside a printed URL. Keep the visible characters.
            visible = compact
        return visible
    if any(x == "italic" or x.startswith("italic") or "Hyperlink-italics" in x for x in cls) or node.name in ("em", "i"):
        return wrap_emph(inner, "*")
    if any(x == "bold" or x.startswith("bold") for x in cls) or node.name in ("strong", "b"):
        return wrap_emph(inner, "**")
    return inner

def wrap_emph(inner, mark):
    if inner.strip() == "":
        return inner
    lead = inner[: len(inner) - len(inner.lstrip(" "))]
    trail = inner[len(inner.rstrip(" ")) :]
    core = inner.strip(" ")
    return f"{lead}{mark}{core}{mark}{trail}"

def is_italic_span(el):
    if not isinstance(el, Tag) or el.name != "span":
        return False
    return any(x == "italic" or x.startswith("italic") or "Hyperlink-italics" in x for x in classes(el))

def merge_adjacent_italics(root):
    """Join neighbouring italic spans that InDesign split, so one phrase stays one italic."""
    for parent in [root] + list(root.find_all(True)):
        changed = True
        while changed:
            changed = False
            children = list(parent.children)
            i = 0
            while i < len(children) - 1:
                a = children[i]
                j = i + 1
                between = []
                while j < len(children) and isinstance(children[j], NavigableString) and str(children[j]).replace("\u00ad", "").strip() == "":
                    between.append(children[j])
                    j += 1
                if j < len(children) and is_italic_span(a) and is_italic_span(children[j]):
                    b = children[j]
                    for node in between:
                        a.append(NavigableString(str(node)))
                        node.extract()
                    for child in list(b.children):
                        a.append(child.extract())
                    b.extract()
                    changed = True
                    break
                i += 1

def para_text(p):
    merge_adjacent_italics(p)
    merge_italics_across_links(p)
    text = "".join(render_inline(c) for c in p.children)
    text = norm_ws(text).strip()
    text = re.sub(r" {2,}", " ", text)
    return text

def footnote_number(fn):
    a = fn.find("a", class_=lambda c: c and "_idFootnoteAnchor" in c)
    if a:
        return a.get_text(strip=True)
    return fn.get_text(strip=True)[:4]

def render_footnote(fn):
    num = footnote_number(fn)
    parts = []
    for p in fn.find_all("p"):
        cls = " ".join(classes(p))
        # remove the leading number anchor/span from the first paragraph
        p = BeautifulSoup(str(p), "html.parser").find("p")
        # strip number
        for a in list(p.find_all("a", class_=lambda c: c and "_idFootnoteAnchor" in c)):
            parent = a.parent
            a.decompose()
            if parent and parent.name == "span" and parent.get_text(strip=True) == "":
                parent.decompose()
        text = para_text(p)
        if "Footnote-Blockquotes" in cls:
            parts.append(("quote", text))
        else:
            parts.append(("para", text))
    lines = []
    first = True
    for kind, text in parts:
        if kind == "quote":
            lines.append(f"    > {text}")
        else:
            if first:
                lines.append(f"[^{num}]: {text}")
                first = False
            else:
                lines.append(f"    {text}")
    if first:
        lines.append(f"[^{num}]: ")
    return "\n".join(lines)

def slugify(s):
    s = s.lower()
    repl = {
        "ä": "a", "ö": "o", "ü": "u", "ß": "ss", "é": "e", "è": "e",
        "á": "a", "à": "a", "ç": "c", "ñ": "n", "š": "s", "ž": "z",
        "í": "i", "ó": "o", "ú": "u",
    }
    for a, b in repl.items():
        s = s.replace(a, b)
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s

CHAPTERS = [
    # num, surname slug, title slug override optional
    (1, "gulcin-imre-hoppe"),
    (2, "dalton"),
    (3, "nick-hoppe"),
    (4, "rockwell"),
    (5, "iglody"),
    (6, "forbush"),
    (7, "herbener"),
    (8, "grozinger"),
    (9, "richard"),
    (10, "jacob"),
    (11, "baykal"),
    (12, "barr"),
    (13, "morin"),
    (14, "gabb"),
    (15, "thornton"),
    (16, "polleit"),
    (17, "gertchev"),
    (18, "taghizadegan"),
    (19, "chiocca"),
    (20, "sima"),
    (21, "grau"),
    (22, "gebauer"),
    (23, "haffner"),
    (24, "deist"),
    (25, "howden"),
    (26, "french"),
    (27, "bouillon"),
    (28, "mueller"),
    (29, "wong"),
    (30, "van-dun"),
    (31, "fusillo"),
    (32, "durr"),
    (33, "kinsella"),
    (34, "salonia"),
    (35, "bagus"),
    (36, "togel"),
    (37, "israel"),
    (38, "nef"),
    (39, "carpio"),
    (40, "hulsmann"),
    (41, "dilorenzo"),
]

CONTENTS = """# Contents

Preface … xi

**Part One: Grato Animo Beneficiique Memores**

1. Life With a Freedom Fighter … 3  
*Gülçin Imre Hoppe*

2. Dedicated … 7  
*Emily Hoppe Dalton*

3. A Father … 9  
*Nick Hoppe*

4. In Honor of Hans Hoppe … 13  
*Llewellyn H. Rockwell, Jr.*

5. A Beacon of Light … 17  
*Lee Iglody*

6. Two Weddings and a Foundation … 23  
*Deanna L. Forbush*

7. The Triumph of Hans-Hermann Hoppe … 27  
*Jeffrey M. Herbener*

8. A Warrior Spirit … 31  
*Robert Grözinger*

9. 2006 Was a Good Year … 33  
*Olivier Richard*

10. A Heartfelt Tribute to My Good Friend Hans … 37  
*Thomas Jacob*

11. A Series of Fortunate Events … 47  
*Caner (Jay) Baykal*

12. Principled … 49  
*Jeffrey F. Barr*

13. My Dinner With Professor Hoppe … 53  
*Gregory Morin*

**Part Two: The Meaning of Hoppe**

14. The Pope of Libertarianism … 59  
*Sean Gabb*

15. Hans Hoppe is No Revolutionary … 69  
*Mark Thornton*

16. Hoppe Turned Me into an “Extreme Apriorist” … 73  
*Thorsten Polleit*

17. The Humble Hero of Truth … 87  
*Nikolay Gertchev*

18. An Austrian Perspective on Hans-Hermann Hoppe and the Property and Freedom Society … 95  
*Rahim Taghizadegan*

19. Hoppe and the Current Stage of Austro-libertarianism in Brazil … 103  
*Fernando Fiori Chiocca*

20. From the Foundations to the Overlooked Problems of Today … 113  
*Josef Šíma*

21. On Argumentation Ethics, Human Nature, and Law … 117  
*Oscar Grau*

22. An Intellectual Provocateur … 133  
*Carlos A. Gebauer*

23. Transforming Toward Hoppean Security Production … 137  
*Tim Haffner*

**Part Three: Free Trade and Migrations**

24. A Note on Hoppe’s “Open Borders” Critics … 159  
*Jeff Deist*

25. Immigration and the Subsistence Fund … 165  
*David Howden*

**Part Four: Contending With Democracy**

26. Hoppe on Time Preference and Democracy … 183  
*Doug French*

27. Democracy and Philanthropy … 189  
*Hardy Bouillon*

28. Should Political Parties be Abolished? … 205  
*Antony P. Mueller*

29. Hoppe on Democracy and Prosperity … 221  
*Peter Wong*

**Part Five: Freedom and The Law**

30. Law, Argumentation Ethics, Hoppe and Me … 227  
*Frank van Dun*

31. Crime, Governments, and Psychopathology from a Praxeological Perspective … 241  
*Alessandro Fusillo*

32. The Ethics of Physics … 255  
*David Dürr*

33. Defamation as a Type of Intellectual Property … 273  
*Stephan Kinsella*

**Part Six: Miscellaneous Essays**

34. Medieval Christendom and Libertarianism … 297  
*Matteo Salonia*

35. The Use of Private Property in a State Culture … 303  
*Philipp Bagus*

36. One Thousand Liechtensteins … 315  
*Andreas Tögel*

37. Was Milton Friedman a Causal Realist? … 319  
*Karl-Friedrich Israel*

38. “Keep off” is a Good Maxim … 335  
*Robert Nef*

39. A Hoppean Alternative to Hayek’s “Spontaneous Order” … 341  
*Juan Fernando Carpio*

40. The Economics of Metaphysics … 355  
*Jörg Guido Hülsmann*

41. Some of My Favorite Hoppe Quotes … 373  
*Thomas DiLorenzo*

Editors and Contributors … 377

Index … 385
"""

def copy_image(z, src, saved):
    name = os.path.basename(src)
    if name not in saved:
        data = z.read("OEBPS/Images/" + name)
        with open(os.path.join(IMG, name), "wb") as f:
            f.write(data)
        saved.add(name)
    return f"![](images/{name})"

def blocks_of(soup):
    """Yield block elements in document order: p, hr, img, ul, ol. Skip footnote containers' internals by handling footnotes separately."""
    body = soup.body
    for el in body.find_all(["p", "hr", "img", "ul", "ol"]):
        if el.find_parent(class_="_idFootnotes") or el.find_parent(class_="_idFootnote"):
            continue
        if el.name in ("ul", "ol"):
            yield el
            continue
        if el.name == "li":
            continue
        if el.find_parent(["ul", "ol"]) and el.name == "p":
            continue
        yield el

def render_list(el):
    lines = []
    ordered = el.name == "ol"
    n = 1
    for li in el.find_all("li", recursive=False):
        text = para_text(li)
        if ordered:
            lines.append(f"{n}. {text}")
            n += 1
        else:
            lines.append(f"- {text}")
    return "\n".join(lines)

def extract_chapter(soup, z, saved):
    title = None
    author = None
    number = None
    body_blocks = []
    author_notes = []
    footnotes = []

    for el in blocks_of(soup):
        if el.name == "img":
            body_blocks.append(copy_image(z, el.get("src"), saved))
            continue
        if el.name == "hr":
            continue
        if el.name in ("ul", "ol"):
            body_blocks.append(render_list(el))
            continue
        cls = classes(el)
        joined = " ".join(cls)
        text_plain = el.get_text("", strip=True).replace("\u00ad", "").replace("\ufffc", "")
        if text_plain == "":
            continue
        if any("Chapter-Numbers" in x for x in cls):
            number = para_text(el)
            continue
        if any("Chapter-Titles" in x for x in cls):
            title = para_text(el)
            continue
        if any("Chapter-Intros" in x for x in cls):
            author = para_text(el)
            continue
        if any("Author-Byline" in x for x in cls):
            author_notes.append(para_text(el))
            continue
        if any("Breaks" in x for x in cls):
            body_blocks.append("* * *")
            continue
        if any("Subheads" in x for x in cls):
            body_blocks.append("## " + para_text(el))
            continue
        if any(x == "Subs-2" or x.startswith("Subs-2") for x in cls):
            body_blocks.append("### " + para_text(el))
            continue
        if any(x == "sub-3" or x.startswith("sub-3") for x in cls):
            body_blocks.append("#### " + para_text(el))
            continue
        if any("sub-2" in x for x in cls):
            body_blocks.append("### " + para_text(el))
            continue
        if any("blockquote" in x for x in cls):
            body_blocks.append("> " + para_text(el))
            continue
        body_blocks.append(para_text(el))

    for fn in soup.find_all("div", class_="_idFootnote"):
        footnotes.append(render_footnote(fn))

    # Kinsella chapter: EPUB lists bio, star note, publications note.
    # Print puts the star note, then the publications note, then the bio, at the foot of the opening page.
    if author and author.startswith("Stephan Kinsella") and len(author_notes) == 3:
        bio = [n for n in author_notes if n.startswith("Stephan Kinsella is")]
        star = [n for n in author_notes if n.startswith("*") or n.startswith(r"\*")]
        rest = [n for n in author_notes if n not in bio and n not in star]
        if len(bio) == 1 and len(star) == 1 and len(rest) == 1:
            author_notes = star + rest + bio

    out = []
    out.append(f"# {title}")
    out.append("")
    out.append(author)
    out.append("")
    for b in body_blocks:
        out.append(b)
        out.append("")
    if author_notes:
        out.append("*[Author note (unnumbered, printed at the foot of the opening page):]*")
        out.append("")
        for n in author_notes:
            out.append(n)
            out.append("")
    if footnotes:
        for fn in footnotes:
            out.append(fn)
            out.append("")
    text = "\n".join(out).rstrip() + "\n"
    text = text.replace("others texts", "other texts")
    return number, title, author, text

def extract_simple_paragraphs(soup):
    paras = []
    for p in soup.find_all("p"):
        cls = classes(p)
        paras.append((" ".join(cls), para_text(p), p))
    return paras

def main():
    if os.path.isdir(EN):
        for name in os.listdir(EN):
            path = os.path.join(EN, name)
            if name.endswith(".md"):
                os.remove(path)
            elif name == "images" and os.path.isdir(path):
                shutil.rmtree(path)
    os.makedirs(IMG, exist_ok=True)
    z = zipfile.ZipFile(EPUB)
    saved = set()

    # spine
    opf = BeautifulSoup(z.read("OEBPS/content.opf"), "xml")
    manifest = {it.get("id"): it.get("href") for it in opf.find_all("item")}
    spine = [manifest[ref.get("idref")] for ref in opf.find("spine").find_all("itemref")]

    files_written = []
    seq = 0

    def write(name, text):
        path = os.path.join(EN, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text if text.endswith("\n") else text + "\n")
        files_written.append(name)

    # Front matter pieces
    title_soup = BeautifulSoup(z.read("OEBPS/Text/ALifeinLiberty_FrontMatter-1.xhtml"), "html.parser")
    copy_soup = BeautifulSoup(z.read("OEBPS/Text/ALifeinLiberty_FrontMatter-2.xhtml"), "html.parser")
    preface_soup = BeautifulSoup(z.read("OEBPS/Text/ALifeinLiberty_FrontMatter-5.xhtml"), "html.parser")

    logo = copy_image(z, "PapinianPress_TrueTransparentLogo_wHouston.png", saved)
    portrait = copy_image(z, "HansHoppe_OpeningPictureGS.jpg", saved)

    fm = []
    fm.append("# A Life in Liberty")
    fm.append("")
    fm.append("*Liber Amicorum in Honor of Hans-Hermann Hoppe*")
    fm.append("")
    fm.append("Edited by  ")
    fm.append("Jörg Guido Hülsmann and Stephan Kinsella")
    fm.append("")
    fm.append(logo)
    fm.append("")
    fm.append("## Copyright Page")
    fm.append("")
    # PDF copyright page of the same 2024-11-05 printing. EPUB omits the publisher line and the back-cover photo line,
    # and prints "Hülsmann and Stephan" where the PDF prints "Hülsmann, Stephan".
    fm.append("Papinian Press • Houston, Texas")
    fm.append("")
    fm.append("Copyright © 2024, Jörg Guido Hülsmann, Stephan Kinsella and the respective authors.")
    fm.append("")
    fm.append("Second printing, with corrections, October 2024")
    fm.append("")
    fm.append("Published under a Creative Commons Attribution (CC BY) 4.0 International License")
    fm.append("")
    fm.append("Main text font for the print version is Adobe Caslon; headers are LeMonde.")
    fm.append("")
    fm.append("Back cover photo is from the 2009 ceremony for Professor Hoppe’s first festschrift.")
    fm.append("")
    fm.append("Cover Design & Interior Formatting by Susi Clark of Creative Blueprint Design")
    fm.append("")
    fm.append("ISBN Paperback 979-8-9890306-4-4  ")
    fm.append("ISBN Hardcover 979-8-9890306-5-1  ")
    fm.append("ISBN Ebook 979-8-9890306-3-7")
    fm.append("")
    fm.append(portrait)
    fm.append("")
    fm.append(CONTENTS.rstrip())
    fm.append("")
    write("00-frontmatter.md", "\n".join(fm))

    # Preface
    pref = ["# Preface", ""]
    for p in preface_soup.find_all("p"):
        cls = " ".join(classes(p))
        if "Front-Back-Matter" in cls:
            continue
        t = para_text(p)
        if not t:
            continue
        t = t.replace("others texts", "other texts")
        pref.append(t)
        pref.append("")
    write("01-preface.md", "\n".join(pref))

    file_no = 2
    chapter_meta = {n: slug for n, slug in CHAPTERS}

    for href in spine:
        base = os.path.basename(href)
        if base in (
            "cover.xhtml",
            "toc.xhtml",
            "ALifeinLiberty_FrontMatter.xhtml",
            "ALifeinLiberty_FrontMatter-1.xhtml",
            "ALifeinLiberty_FrontMatter-2.xhtml",
            "ALifeinLiberty_FrontMatter-3.xhtml",
            "ALifeinLiberty_FrontMatter-4.xhtml",
            "ALifeinLiberty_FrontMatter-5.xhtml",
            "ALifeinLiberty_Index.xhtml",
        ):
            continue
        soup = BeautifulSoup(z.read("OEBPS/" + href), "html.parser")
        if base == "ALifeinLiberty_PartEditorsContributors.xhtml":
            lines = []
            for p in soup.find_all("p"):
                cls = " ".join(classes(p))
                t = para_text(p)
                if not t:
                    continue
                if "Front-Back-Matter" in cls:
                    lines.append("# " + t)
                elif "Subheads" in cls:
                    lines.append("## " + t.title() if t.isupper() else "## " + t)
                    # keep source uppercase? Rothbard uses # Editors and # Contributors title case.
                    # Source prints EDITORS / CONTRIBUTORS. Use title case headings like Rothbard.
                else:
                    lines.append(t)
                lines.append("")
            # fix headings to Rothbard style
            text = "\n".join(lines)
            text = text.replace("## Editors", "## Editors").replace("# Editors And Contributors", "# Editors and Contributors")
            write(f"{file_no:02d}-editors-and-contributors.md", text)
            file_no += 1
            continue

        # part divider?
        parts = [p for p in soup.find_all("p") if any(x == "Parts" or x.startswith("Parts") for x in classes(p))]
        chap_nums = [p for p in soup.find_all("p") if any("Chapter-Numbers" in x for x in classes(p))]
        if parts and not chap_nums:
            part_label = para_text(parts[0])
            subtitle = ""
            for p in soup.find_all("p"):
                cls = " ".join(classes(p))
                if "Part-Title" in cls or "TOC-Parts" in cls:
                    subtitle = para_text(p)
            word = {
                "Part One": "one",
                "Part Two": "two",
                "Part Three": "three",
                "Part Four": "four",
                "Part Five": "five",
                "Part Six": "six",
            }[part_label]
            text = f"# {part_label}\n\n{subtitle}\n"
            write(f"{file_no:02d}-part-{word}.md", text)
            file_no += 1
            continue

        if chap_nums:
            number, title, author, text = extract_chapter(soup, z, saved)
            n = int(number)
            slug_author = chapter_meta[n]
            slug_title = slugify(title.replace("\\*", ""))
            # keep slug reasonable length
            if len(slug_title) > 60:
                slug_title = slug_title[:60].rstrip("-")
            name = f"{file_no:02d}-ch{n:02d}-{slug_author}-{slug_title}.md"
            write(name, text)
            file_no += 1
            continue
        print("UNHANDLED", base)

    print("wrote", len(files_written))
    for n in files_written:
        print(n)
    print("images", sorted(saved))

if __name__ == "__main__":
    main()
