#!/usr/bin/env python3
r"""Draft alt text for the Instagram carousels.

Run it in an issue folder after building the carousels:

    pdflatex carousel.tex        (twice)
    python3 ../../tools/alt-text.py

It reads carousel.pdf and carousel-slides.txt and writes
carousel-alt-text.md: one section per Instagram post, with draft alt text
for every slide, in posting order.

The text on each slide is taken from the PDF.  Photos can't be described
automatically: if the article gives a description (imagealt, photoalt, or
the second [ ] of \imageslide), that is used; otherwise the slide says
[Describe the photo], to replace with a short description before posting.
If the article has a \postcaption, its draft caption is included too.
Always read the draft through before using it.

Needs Python 3 and the "pdftotext" program (part of Poppler, the same
toolkit as the pdftoppm command used to make the PNGs).
"""
import re
import subprocess
import sys
from pathlib import Path

PDF = Path(sys.argv[1] if len(sys.argv) > 1 else "carousel.pdf")
SLIDES = PDF.with_name(PDF.stem + "-slides.txt")
OUT = PDF.with_name(PDF.stem + "-alt-text.md")

KIND_NAMES = {
    "cover": "Cover", "photocover": "Cover (photo)", "body": "Text",
    "quote": "Quote", "image": "Photo", "closing": "Closing slide",
    "short": "Single slide", "profile": "Profile card",
}
# Text that appears on every slide (footer, group name) and adds nothing
NOISE = [
    r"HEPP NEWSLETTER(\s*\d+\s*/\s*\d+)?(\s*SWIPE\s*→)?(\s*LINK IN BIO)?",
    r"HEPP Newsletter · \S+ \d{4}", r"SWIPE\s*→", r"IOP High Energy Particle Physics Group",
    r"IOP HIGH ENERGY PARTICLE PHYSICS GROUP", r"IOP High Energy", r"Particle Physics Group",
]


def detex(s):
    """Turn simple LaTeX (titles, captions, alt text) back into plain text."""
    s = re.sub(r"\\par\b\s*", "\n\n", s)
    s = re.sub(r"\\dots\b\s*", "…", s)
    s = re.sub(r"\\textasciitilde\s*(\{\})?", "~", s)
    s = re.sub(r"\\textasciicircum\s*(\{\})?", "^", s)
    s = re.sub(r"\\textbackslash\s*(\{\})?", "\\\\", s)
    s = re.sub(r"\\([&%$#_{}])", r"\1", s)
    s = s.replace("---", "—").replace("--", "–").replace("``", "“").replace("''", "”")
    return s.replace("`", "‘")


def page_text(page):
    out = subprocess.run(
        ["pdftotext", "-raw", "-f", str(page), "-l", str(page), str(PDF), "-"],
        capture_output=True, text=True, check=True).stdout
    text = " ".join(l.strip() for l in out.splitlines() if l.strip())
    for p in NOISE:
        text = re.sub(p, " ", text)
    return re.sub(r"\s+", " ", text).strip()


def main():
    if not PDF.exists() or not SLIDES.exists():
        sys.exit(f"Can't find {PDF} and {SLIDES}: build the carousels first "
                 "(pdflatex carousel.tex, twice), then run this in the same folder.")
    kinds, starts, tags = {}, [], {}   # page -> kind; [(first page, title, n)]; n -> tags
    alts, captions = {}, {}            # page -> photo description; n -> draft caption
    cards = {}                         # n -> (name, role) for profile cards
    for line in SLIDES.read_text(encoding="utf-8").splitlines():
        m = re.match(r"Slide (\d+): (\w+)", line)
        if m:
            kinds[int(m.group(1))] = m.group(2)
            continue
        m = re.match(r"Alt (\d+): (.*)", line)
        if m:
            alts[int(m.group(1))] = detex(m.group(2)).strip()
            continue
        m = re.match(r"Card (\d+): (.*)", line)
        if m:
            prefix, first, last, role = (detex(x).strip() for x in (m.group(2) + "|||").split("|")[:4])
            cards[m.group(1)] = (" ".join(x for x in (prefix, first, last) if x), role)
            continue
        m = re.match(r"Caption (\d+): (.*)", line)
        if m:
            captions[m.group(1)] = detex(m.group(2)).strip()
            continue
        m = re.match(r"Tags (\d+): (.*)", line)
        if m:
            tags[m.group(1)] = [detex(t).strip() for t in m.group(2).split(",") if t.strip()]
            continue
        m = re.match(r"(?:Article|Profile) (\d+) \((.*)\)(.*)PDF page (\d+)", line)
        if m and "last slide" not in m.group(3):
            starts.append((int(m.group(4)), detex(m.group(2)), m.group(1)))
    starts.sort()
    total = max(kinds) if kinds else 0

    md = ["# Alt text for the Instagram posts", "",
          f"Drafted from `{PDF.name}`. Read it through before posting, and replace "
          "any **[Describe the photo]** with a short description of the photo.", ""]
    for i, (first, title, num) in enumerate(starts):
        art_tags = tags.get(num, [])
        last = (starts[i + 1][0] - 1) if i + 1 < len(starts) else total
        n = last - first + 1
        md += [f"## {title}", "",
               f"PDF pages {first}–{last} ({n} slide{'s' if n > 1 else ''})", ""]
        if num in captions:
            md += ["**Caption draft:**", ""] + \
                  ["> " + l if l else ">" for l in captions[num].split("\n")] + [""]
        for k, page in enumerate(range(first, last + 1), start=1):
            kind = kinds.get(page, "body")
            text = page_text(page)
            if kind in ("cover", "photocover", "short") and art_tags:
                # tags are printed in capitals on the slide; list them properly
                for t in art_tags:
                    text = text.replace(t.upper(), " ")
                text = re.sub(r"\s+", " ", text).strip() + " Tags: " + ", ".join(art_tags) + "."
            if kind == "closing":
                text = "Read the full newsletter: link in bio."
            photo = alts.get(page, "[Describe the photo]").rstrip(".")
            if kind in ("image", "photocover"):
                text = f"{photo}. {text}".strip()
            elif kind == "profile":
                if num in cards:   # build it from the log, not the capitals on the card
                    name, role = cards[num]
                    text = f"Introducing {name}" + (f", {role}" if role else "") + "."
                    if art_tags:
                        text += " Keywords: " + ", ".join(art_tags) + "."
                text = f"{photo}. {text}".strip()
            elif kind == "quote":
                text = re.sub(r"(^|\s)“\s", r"\1", text).lstrip("“\" ").strip()
            md.append(f"{k}. **{KIND_NAMES.get(kind, 'Slide')}:** {text}")
        md.append("")
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {OUT} ({len(starts)} posts, {total} slides)")


if __name__ == "__main__":
    main()
