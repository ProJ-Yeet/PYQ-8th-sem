# -*- coding: utf-8 -*-
"""Crop every Chapter 6 figure out of its source PDF (never redrawn).

Run from this src folder:   python figs_ch6.py
Writes figs/ch6_*.png. Boxes are fractions of the page (x0, y0, x1, y1).
"""
import os
import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes"))
FIGS = os.path.join(HERE, "figs")
GN = "Telecommunication 2078/Telecom Book-[P._Gnanasivam]_Telecommunication_Switching_and_Ne(BookZZ.org).pdf"
FLOOD = "Notes by AKS Sir/Telecommunication Chapter VI B.pdf"

SPECS = [
    # name, pdf, 1-based page, box, dpi
    ("ch6_decision_tree", "PUL/TrafficEngineering.pdf", 9, (0.06, 0.05, 0.94, 0.49), 200),
    ("ch6_intl_number", GN, 229, (0.17, 0.215, 0.83, 0.345), 220),
    ("ch6_nsn_format", GN, 229, (0.17, 0.748, 0.83, 0.892), 220),
    ("ch6_queue_model", GN, 211, (0.14, 0.826, 0.74, 0.94), 220),
    ("ch6_loss_system", FLOOD, 8, (0.17, 0.13, 0.73, 0.245), 200),
]


def main():
    os.makedirs(FIGS, exist_ok=True)
    for name, pdf, page, box, dpi in SPECS:
        doc = fitz.open(os.path.join(NOTES, pdf))
        pg = doc[page - 1]
        r = pg.rect
        clip = fitz.Rect(r.x0 + box[0] * r.width, r.y0 + box[1] * r.height,
                         r.x0 + box[2] * r.width, r.y0 + box[3] * r.height)
        pix = pg.get_pixmap(dpi=dpi, clip=clip)
        out = os.path.join(FIGS, name + ".png")
        pix.save(out)
        # a crop that came out blank is a wrong box, not a figure
        dark = sum(1 for b in pix.samples[::pix.n] if b < 128) / (pix.width * pix.height)
        print(f"{name:22} {pix.width}x{pix.height}  ink {dark*100:.1f}%")


if __name__ == "__main__":
    main()
