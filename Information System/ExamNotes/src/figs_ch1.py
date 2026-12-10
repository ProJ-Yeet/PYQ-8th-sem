# -*- coding: utf-8 -*-
"""Figure crops for IS Ch1. Copied from the lecture decks, never redrawn.

    python figs_ch1.py          # writes figs/ch1_*.png

media(name, pptx, member): the image embedded in a PPTX deck, as is.
box(name, pdf, page, (x0, y0, x1, y1)): manual clip of a PDF page, in page
fractions. Every crop is checked for ink so a blank one fails loudly.
"""
import io
import os
import sys
import zipfile

import fitz
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes"))
FIGS = os.path.join(HERE, "figs")
DPI = 200


def _check(pix, name, where):
    dark = sum(1 for b in pix.samples[::7] if b < 128) / max(1, len(pix.samples[::7]))
    print(f"{name:26} {where:12} {pix.width:5d}x{pix.height:<5d} ink {dark*100:4.1f}%")
    if dark < 0.005:
        sys.exit(f"{name}: crop is blank")


def media(name, pptx, member):
    os.makedirs(FIGS, exist_ok=True)
    data = zipfile.ZipFile(os.path.join(NOTES, pptx)).read("ppt/media/" + member)
    # flatten onto white: transparent pixels are stored as RGB 0,0,0 and a
    # bare alpha drop turns the whole background black
    im = Image.open(io.BytesIO(data)).convert("RGBA")
    flat = Image.new("RGBA", im.size, "white")
    flat.alpha_composite(im)
    out = os.path.join(FIGS, name + ".png")
    flat.convert("RGB").save(out)
    _check(fitz.Pixmap(fitz.csGRAY, fitz.Pixmap(out)), name, member)


def box(name, pdf, page_no, frac):
    os.makedirs(FIGS, exist_ok=True)
    page = fitz.open(os.path.join(NOTES, pdf))[page_no - 1]
    W, H = page.rect.width, page.rect.height
    clip = fitz.Rect(frac[0] * W, frac[1] * H, frac[2] * W, frac[3] * H)
    pix = page.get_pixmap(dpi=DPI, clip=clip)
    pix.save(os.path.join(FIGS, name + ".png"))
    _check(fitz.Pixmap(fitz.csGRAY, pix), name, f"p{page_no}")


JOSHI = os.path.join("Slides", "Chapter 1 Introduction to Information System.pdf")

if __name__ == "__main__":
    box("ch1_functional_mis", JOSHI, 20, (0.11, 0.03, 0.98, 0.93))
