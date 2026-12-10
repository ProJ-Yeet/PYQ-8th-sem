# -*- coding: utf-8 -*-
"""Ch2 figure crops: the largest embedded raster on each lecture-slide page.

Run from anywhere:  python figs_ch2.py   -> figs/ch2_*.png
"""
import os

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes", "1.Lecture Slides",
                                      "Chapter 2. Energy Basics"))
OUT = os.path.join(HERE, "figs")

CROPS = [
    # name, file, 1-based page
    ("ch2_nuclear", "Nuclear Power Plant.pdf", 6),          # schematic of nuclear power plant
    ("ch2_greenhouse", "Chapter Two Session2.pdf", 5),      # natural vs enhanced greenhouse effect
    ("ch2_hdi_energy", "Chapter Two Session1.pdf", 13),     # HDI vs energy consumption (The Watt 2016)
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, f, p in CROPS:
        d = fitz.open(os.path.join(NOTES, f))
        imgs = sorted(d[p - 1].get_images(full=True), key=lambda i: -i[2] * i[3])
        pix = fitz.Pixmap(d, imgs[0][0])
        if pix.n - pix.alpha >= 4:
            pix = fitz.Pixmap(fitz.csRGB, pix)
        dst = os.path.join(OUT, name + ".png")
        pix.save(dst)
        # blank check: share of non-white pixels
        g = fitz.Pixmap(fitz.csGRAY, pix) if pix.n > 1 else pix
        dark = sum(1 for b in g.samples[::7] if b < 200) / (len(g.samples) / 7)
        print(f"{name}: {pix.width}x{pix.height}, ink {dark:.3f}")


if __name__ == "__main__":
    main()
