#!/usr/bin/env python3
"""Build an ATS-friendly DOCX and PDF from a resume Markdown file.

Usage:
    .venv/bin/python tools/build.py resumes/general/Erfan_Delavari_Resume_General.md

Writes <same name>.docx and <same name>.pdf next to the Markdown file.

Markdown dialect (keep to it so the parser stays simple):
    # Full Name
    Headline line
    Contact line (pipe separated)
    ## SECTION HEADER
    ### Left text || Right text         entry line, right side is right-aligned (dates)
    #### Left text || Right text        sub-entry (a role inside a company)
    - bullet
    **Label:** rest                    labelled line (skills)
    any other line                     paragraph
Inline **bold** is supported everywhere.
"""
import html
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

FONT = "Calibri"
BODY_PT = 10.5
ACCENT = RGBColor(0x1F, 0x3A, 0x5F)
MARGIN_IN = 0.6
PAGE_W_IN = 8.5
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def parse(md: str):
    lines = [l.rstrip() for l in md.splitlines()]
    blocks, header = [], []
    in_header = True
    for line in lines:
        if not line.strip() or line.strip().startswith("<!--"):
            continue
        if line.startswith("# "):
            blocks.append(("name", line[2:].strip()))
            continue
        if line.startswith("## "):
            in_header = False
            blocks.append(("section", line[3:].strip()))
            continue
        if in_header:
            blocks.append(("headerline", line.strip()))
            continue
        if line.startswith("#### "):
            blocks.append(("sub", *split_lr(line[5:])))
        elif line.startswith("### "):
            blocks.append(("entry", *split_lr(line[4:])))
        elif line.startswith("- "):
            blocks.append(("bullet", line[2:].strip()))
        else:
            blocks.append(("para", line.strip()))
    return blocks


def split_lr(text):
    left, _, right = text.partition("||")
    return left.strip(), right.strip()


def runs(text):
    """Yield (chunk, bold) pairs from **bold** markup."""
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if part:
            yield part, i % 2 == 1


# ---------- DOCX ----------

def add_runs(p, text, size=BODY_PT, bold=None, color=None):
    for chunk, b in runs(text):
        r = p.add_run(chunk)
        r.bold = bold if bold is not None else b
        r.font.size = Pt(size)
        r.font.name = FONT
        if color:
            r.font.color.rgb = color


def spacing(p, before=0, after=0):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.05


def bottom_border(p):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), "6")
    b.set(qn("w:space"), "1")
    b.set(qn("w:color"), "1F3A5F")
    pbdr.append(b)
    pPr.append(pbdr)


def build_docx(blocks, out: Path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(PAGE_W_IN), Inches(11)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(MARGIN_IN))
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(BODY_PT)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    right_tab = Inches(PAGE_W_IN - 2 * MARGIN_IN)

    header_idx = 0
    for kind, *data in blocks:
        if kind == "name":
            p = doc.add_paragraph()
            add_runs(p, data[0], size=20, bold=True, color=ACCENT)
            spacing(p, after=1)
        elif kind == "headerline":
            p = doc.add_paragraph()
            first = header_idx == 0
            add_runs(p, data[0], size=11.5 if first else 10, bold=first or None)
            spacing(p, after=1)
            header_idx += 1
        elif kind == "section":
            p = doc.add_paragraph()
            add_runs(p, data[0].upper(), size=11.5, bold=True, color=ACCENT)
            spacing(p, before=9, after=3)
            bottom_border(p)
        elif kind in ("entry", "sub"):
            left, right = data
            p = doc.add_paragraph()
            p.paragraph_format.tab_stops.add_tab_stop(right_tab, WD_TAB_ALIGNMENT.RIGHT)
            add_runs(p, left, bold=True if kind == "entry" else None,
                     size=BODY_PT + (0.5 if kind == "entry" else 0))
            if kind == "sub":
                for r in p.runs:
                    r.italic = not r.bold
            if right:
                add_runs(p, "\t" + right, bold=False)
            spacing(p, before=5 if kind == "entry" else 3, after=1)
        elif kind == "bullet":
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, data[0])
            spacing(p, after=1)
            p.paragraph_format.left_indent = Inches(0.22)
        elif kind == "para":
            p = doc.add_paragraph()
            add_runs(p, data[0])
            spacing(p, after=2)
    doc.core_properties.title = blocks[0][1] + " Resume"
    doc.core_properties.author = blocks[0][1]
    doc.save(out)


# ---------- HTML / PDF ----------

def inline_html(text):
    return "".join(f"<b>{html.escape(c)}</b>" if b else html.escape(c) for c, b in runs(text))


CSS = f"""
@page {{ size: Letter; margin: {MARGIN_IN}in; }}
body {{ font-family: Calibri, Carlito, 'Segoe UI', Arial, sans-serif; font-size: {BODY_PT}pt;
       line-height: 1.25; color: #111; margin: 0; }}
h1 {{ font-size: 20pt; color: #1F3A5F; margin: 0 0 1pt; }}
.hl {{ margin: 0 0 1pt; font-size: 10pt; }}
.hl.first {{ font-size: 11.5pt; font-weight: bold; }}
h2 {{ font-size: 11.5pt; color: #1F3A5F; border-bottom: 0.75pt solid #1F3A5F;
     margin: 9pt 0 3pt; padding-bottom: 1pt; letter-spacing: .3pt; }}
.e {{ display: flex; justify-content: space-between; margin: 5pt 0 1pt; font-weight: bold; }}
.s {{ display: flex; justify-content: space-between; margin: 3pt 0 1pt; font-style: italic; }}
.s b {{ font-style: normal; }}
.e span:last-child, .s span:last-child {{ font-weight: normal; font-style: normal; white-space: nowrap; padding-left: 12pt; }}
ul {{ margin: 0; padding-left: 16pt; }}
li {{ margin: 0 0 1pt; }}
p {{ margin: 0 0 2pt; }}
"""


def build_html(blocks):
    out, header_idx, in_list = [], 0, False
    for kind, *data in blocks:
        if kind != "bullet" and in_list:
            out.append("</ul>")
            in_list = False
        if kind == "name":
            out.append(f"<h1>{inline_html(data[0])}</h1>")
        elif kind == "headerline":
            cls = "hl first" if header_idx == 0 else "hl"
            out.append(f'<p class="{cls}">{inline_html(data[0])}</p>')
            header_idx += 1
        elif kind == "section":
            out.append(f"<h2>{inline_html(data[0].upper())}</h2>")
        elif kind in ("entry", "sub"):
            cls = "e" if kind == "entry" else "s"
            out.append(f'<div class="{cls}"><span>{inline_html(data[0])}</span>'
                       f"<span>{inline_html(data[1])}</span></div>")
        elif kind == "bullet":
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline_html(data[0])}</li>")
        elif kind == "para":
            out.append(f"<p>{inline_html(data[0])}</p>")
    if in_list:
        out.append("</ul>")
    title = html.escape(blocks[0][1] + " Resume")
    return (f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title>"
            f"<style>{CSS}</style></head><body>{''.join(out)}</body></html>")


def build_pdf(html_text, out: Path):
    tmp = out.with_suffix(".html")
    tmp.write_text(html_text, encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", tmp.resolve().as_uri()],
                   check=True, capture_output=True)
    tmp.unlink()


def main():
    src = Path(sys.argv[1])
    blocks = parse(src.read_text(encoding="utf-8"))
    build_docx(blocks, src.with_suffix(".docx"))
    if Path(CHROME).exists():
        build_pdf(build_html(blocks), src.with_suffix(".pdf"))
    print("built", src.with_suffix(".docx"), src.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
