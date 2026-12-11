# -*- coding: utf-8 -*-
"""Dump the text of the EPP lecture notes and slides into ocr/notes_text/ (git-ignored).

Run from anywhere:  python extract_notes.py
PPTX -> one "## slide N" block per slide; PDF with a text layer -> one
"## p N" block per page. Image-only PDFs (epp-insight.pdf, EPP cases.pdf, EPP Ch-1.pdf) are
skipped here; none of them was needed for the notes.
"""
import os
import re
import zipfile

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ = os.path.normpath(os.path.join(HERE, "..", ".."))
NOTES = os.path.join(SUBJ, "Notes")
OUT = os.path.join(SUBJ, "ocr", "notes_text")


def pptx_text(path):
    z = zipfile.ZipFile(path)
    names = sorted((n for n in z.namelist()
                    if re.match(r"ppt/slides/slide\d+\.xml$", n)),
                   key=lambda n: int(re.findall(r"\d+", n)[-1]))
    out = []
    for n in names:
        x = z.read(n).decode("utf8", "ignore")
        paras = []
        for p in re.findall(r"<a:p>.*?</a:p>", x, re.S):
            t = "".join(re.findall(r"<a:t>([^<]*)</a:t>", p)).strip()
            if t:
                paras.append(t)
        num = re.findall(r"\d+", n)[-1]
        out.append(f"## slide {num}\n" + "\n".join(paras))
    return "\n\n".join(out)


def pdf_text(path):
    d = fitz.open(path)
    return "\n\n".join(f"## p {i + 1}\n" + pg.get_text("text", sort=True).strip()
                       for i, pg in enumerate(d))


def main():
    os.makedirs(OUT, exist_ok=True)
    for dp, _, fn in os.walk(NOTES):
        for f in sorted(fn):
            src = os.path.join(dp, f)
            rel = os.path.relpath(src, NOTES).replace(os.sep, "__")
            if f.lower().endswith(".pptx"):
                txt = pptx_text(src)
            elif f.lower().endswith(".pdf"):
                d = fitz.open(src)
                if sum(len(p.get_text()) for p in d) < 1000:
                    print("skip (no text layer):", rel)
                    continue
                txt = pdf_text(src)
            else:
                continue
            dst = os.path.join(OUT, os.path.splitext(rel)[0] + ".txt")
            with open(dst, "w", encoding="utf8") as fh:
                fh.write(txt)
            print(f"{len(txt):7d} chars  {rel}")


if __name__ == "__main__":
    main()
