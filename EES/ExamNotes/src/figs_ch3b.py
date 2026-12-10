# -*- coding: utf-8 -*-
"""Crops for ch3b (PEM is redrawn in TikZ: the deck image is black text on
transparency and renders unlabelled) (3.2-3.6): embedded rasters pulled straight out of
Bikal sir's Ch3 decks. Run from src/:  python figs_ch3b.py"""
import os

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
DECKS = os.path.join(HERE, "..", "..", "Notes", "1.Lecture Slides",
                     "Chapter 3. Renewable Energy Sources")
OUT = os.path.join(HERE, "figs")

# name, deck, page (1-based), xref of the embedded image
SPECS = [
    ("ch3b_hawt", "Chapter 3 Session2.pdf", 17, 70),   # HAWT parts (HowStuffWorks)
    ("ch3b_sofc", "Chapter 3 Session3.pdf", 15, 73),   # SOFC
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, deck, page, xref in SPECS:
        d = fitz.open(os.path.join(DECKS, deck))
        assert xref in [i[0] for i in d[page - 1].get_images(full=True)], (name, page)
        pix = fitz.Pixmap(d, xref)
        if pix.n - pix.alpha >= 4:          # CMYK -> RGB
            pix = fitz.Pixmap(fitz.csRGB, pix)
        dst = os.path.join(OUT, name + ".png")
        pix.save(dst)
        print(name, pix.width, "x", pix.height)


if __name__ == "__main__":
    main()
