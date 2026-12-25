#!/usr/bin/env python3
"""Validate extracted English Markdown for A Life in Liberty."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN = ROOT / "en"
files = sorted(EN.glob("*.md"))
errors = 0
words = footnotes = images = 0
chapters = parts = 0
for p in files:
    t = p.read_text(encoding="utf-8")
    words += len(t.split())
    defs = re.findall(r"^\[\^([^\]]+)\]:", t, re.M)
    # A reference may be followed by a colon in the sentence, e.g. [^6]: "...".
    # Count [^n] as a reference unless it is a definition line.
    refs = []
    for i, line in enumerate(t.splitlines(), 1):
        if re.match(r"^\[\^[^\]]+\]:", line):
            # definition line may itself contain references
            rest = re.sub(r"^\[\^[^\]]+\]:", "", line)
            refs += re.findall(r"\[\^([^\]]+)\]", rest)
            continue
        refs += re.findall(r"\[\^([^\]]+)\]", line)
    footnotes += len(defs)
    images += len(re.findall(r"!\[\]\(images/", t))
    if "-ch" in p.name:
        chapters += 1
    if "-part-" in p.name:
        parts += 1
    if sorted(refs) != sorted(defs):
        errors += 1
        print("footnote mismatch", p.name, "refs", refs, "defs", defs)
    if len(defs) != len(set(defs)):
        errors += 1
        print("duplicate footnote defs", p.name)
    if re.search(r"</?[A-Za-z][^>]*>", t):
        errors += 1
        print("raw HTML", p.name)
    if "\u00ad" in t:
        errors += 1
        print("soft hyphen", p.name)
    for m in re.findall(r"!\[\]\((images/[^)]+)\)", t):
        if not (EN / m).exists():
            errors += 1
            print("missing image", p.name, m)

print(f"files {len(files)}")
print(f"chapters {chapters}")
print(f"parts {parts}")
print(f"words {words}")
print(f"footnotes {footnotes}")
print(f"images {images}")
print(f"errors {errors}")
raise SystemExit(1 if errors else 0)
