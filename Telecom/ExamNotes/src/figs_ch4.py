# -*- coding: utf-8 -*-
"""Crop every Chapter 4 figure from its source PDF into figs/ (never redrawn).

    python figs_ch4.py            # writes figs/ch4_*.png

Two ways to locate a figure:
  cap(name, pdf, page, caption_regex)  vector textbook page (Gnanasivam): the
      box runs from the last prose block above the caption down to the caption,
      widened to the drawings in between.
  box(name, pdf, page, (x0, y0, x1, y1))  page-size fractions, for scanned
      pages (Bellamy, slides) where the whole page is one image.
"""
import os
import re
import sys

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes"))
FIGS = os.path.join(HERE, "figs")
GN = os.path.join(NOTES, "Telecommunication 2078",
                  "Telecom Book-[P._Gnanasivam]_Telecommunication_Switching_and_Ne(BookZZ.org).pdf")
BEL = os.path.join(NOTES, "Books", "DIGITAL TELEPHONY.pdf")
SL4 = os.path.join(NOTES, "Slides", "Chapter 4 Digital Switching.pdf")
DPI = 220


def save(name, page, rect):
    pm = page.get_pixmap(clip=rect, dpi=DPI)
    out = os.path.join(FIGS, name + ".png")
    pm.save(out)
    dark = sum(1 for b in pm.samples[::pm.n * 7] if b < 128) / max(1, len(pm.samples[::pm.n * 7]))
    print(f"{name:28s} {pm.width}x{pm.height}  ink {dark*100:4.1f}%")


def cap(name, pdf, pno, rx, pad=4, include_caption=False):
    d = fitz.open(pdf)
    p = d[pno - 1]
    W = p.rect.width
    blocks = p.get_text("blocks")
    capb = None
    for b in blocks:
        # the caption block STARTS with the figure number; prose that merely
        # cites "shown in Fig. 5.16." must not match
        if re.match(rx, b[4].strip()):
            capb = b
            break
    if capb is None:
        sys.exit(f"{name}: caption {rx!r} not found on p{pno}")
    cy = capb[1]
    # prose = wide text block (>55% width) wholly above the caption, not a label
    top = 80.0   # below the running header (page no. + book title, y < 78)
    for b in blocks:
        if b[3] <= cy - 1 and (b[2] - b[0]) > 0.55 * W and b[4].count(" ") > 8:
            top = max(top, b[3])
    # drawings between prose and caption fix the horizontal extent
    xs0, xs1, ys0 = W, 0, cy
    for dr in p.get_drawings():
        r = dr["rect"]
        if r.y0 >= top - 1 and r.y1 <= cy + 1 and r.width < 0.98 * W:
            xs0, xs1, ys0 = min(xs0, r.x0), max(xs1, r.x1), min(ys0, r.y0)
    for b in blocks:   # labels inside the figure
        if b[1] >= top - 1 and b[3] <= cy - 1:
            xs0, xs1, ys0 = min(xs0, b[0]), max(xs1, b[2]), min(ys0, b[1])
    if xs1 <= xs0:
        xs0, xs1 = 40, W - 40
    bottom = capb[3] if include_caption else cy
    save(name, p, fitz.Rect(xs0 - pad, ys0 - pad, xs1 + pad, bottom + (pad if include_caption else -1)))


def box(name, pdf, pno, fr):
    d = fitz.open(pdf)
    p = d[pno - 1]
    W, H = p.rect.width, p.rect.height
    save(name, p, fitz.Rect(fr[0] * W, fr[1] * H, fr[2] * W, fr[3] * H))


def main():
    os.makedirs(FIGS, exist_ok=True)
    # 4.1 digital exchange and SPC
    cap("ch4_spc_central", GN, 85, r"Fig\. 4\.16\.")
    cap("ch4_dss_hw", GN, 134, r"Fig\. 6\.4\. Hardware")
    # 4.2 space switching, multistage
    cap("ch4_three_stage", GN, 108, r"Fig\. 5\.11\.")
    box("ch4_nonblock_worst", BEL, 258, (0.20, 0.63, 0.80, 0.91))
    cap("ch4_prob3", GN, 111, r"Fig\. 5\.12\.")
    cap("ch4_space_sw", GN, 119, r"Fig\. 5\.20\.")
    # 4.3 time switch
    cap("ch4_tsi", GN, 115, r"Fig\. 5\.16\.")
    box("ch4_tsi_modes", BEL, 277, (0.06, 0.05, 0.95, 0.245))
    cap("ch4_time_sw", GN, 119, r"Fig\. 5\.21\.")
    # 4.4 combination switches
    cap("ch4_ts", GN, 120, r"Fig\. 5\.22\. Time space")
    cap("ch4_sts", GN, 123, r"Fig\. 5\.23\.")
    cap("ch4_tst", GN, 124, r"Fig\. 5\.24\.")


if __name__ == "__main__":
    main()
