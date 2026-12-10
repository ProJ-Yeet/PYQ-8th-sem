# -*- coding: utf-8 -*-
"""Figure crops for Telecom Ch1 (and the shared cropper used by figs_ch2/5/7).

Figures are copied from the source PDFs, never redrawn.

    python figs_ch1.py          # writes figs/ch1_*.png

cap(name, pdf, page, caption_regex): vector textbook mode. Finds the caption
line on that page, takes the union of the vector drawings that sit above it
(and below the last full-width prose line), adds the label text inside that
box, and renders the box with the caption included.
box(name, pdf, page, (x0, y0, x1, y1)): manual clip in page fractions.
"""
import os
import re
import sys

import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes"))
FIGS = os.path.join(HERE, "figs")
GNAN = os.path.join(NOTES, "Telecommunication 2078",
                    "Telecom Book-[P._Gnanasivam]_Telecommunication_Switching_and_Ne(BookZZ.org).pdf")
BELL = os.path.join(NOTES, "Books", "DIGITAL TELEPHONY.pdf")
DPI = 200


def _save(page, clip, name):
    os.makedirs(FIGS, exist_ok=True)
    pix = page.get_pixmap(dpi=DPI, clip=clip)
    out = os.path.join(FIGS, name + ".png")
    pix.save(out)
    # a crop that came out blank is a bug, not a figure
    dark = sum(1 for b in pix.samples[::7] if b < 128) / max(1, len(pix.samples[::7]))
    print(f"{name:28} p{page.number+1:<4} {clip.width:5.0f}x{clip.height:<5.0f} ink {dark*100:4.1f}%")
    if dark < 0.005:
        sys.exit(f"{name}: crop is blank")


def cap(name, pdf, page_no, caption, pad=4, above=None, below_cap=True, xpad=0):
    doc = fitz.open(pdf)
    page = doc[page_no - 1]
    W = page.rect.width
    cy0 = cy1 = None
    lines = []
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for ln in b["lines"]:
            t = "".join(s["text"] for s in ln["spans"]).strip()
            lines.append((fitz.Rect(ln["bbox"]), t))
            if cy0 is None and re.search(caption, t, re.I) and re.match(r"(Fig|Figure)", t, re.I):
                cy0, cy1 = ln["bbox"][1], ln["bbox"][3]
    if cy0 is None:
        sys.exit(f"{name}: caption {caption!r} not on p{page_no}")
    # top limit: last long prose line above the caption (unless given)
    top = 40.0
    if above is not None:
        top = above
    else:
        for r, t in lines:
            if r.y1 < cy0 - 6 and r.width > 0.6 * W and len(t) > 60:
                top = max(top, r.y1)
    rect = None
    for d in page.get_drawings():
        r = d["rect"]
        if r.y0 >= top - 1 and r.y1 <= cy0 + 1 and r.height < page.rect.height * 0.8:
            rect = r if rect is None else rect | r
    if rect is None:
        sys.exit(f"{name}: no drawings above caption")
    for r, t in lines:
        if r.y0 >= rect.y0 - 2 and r.y1 <= cy0 and r.intersects(rect + (-30, -2, 30, 2)) and r.width < 0.6 * W:
            rect |= r
    if below_cap:
        rect |= fitz.Rect(rect.x0, cy0, rect.x1, cy1)
    rect = fitz.Rect(rect.x0 - pad - xpad, rect.y0 - pad, rect.x1 + pad + xpad, rect.y1 + pad) & page.rect
    _save(page, rect, name)


def box(name, pdf, page_no, frac):
    doc = fitz.open(pdf)
    page = doc[page_no - 1]
    W, H = page.rect.width, page.rect.height
    a, b, c, d = frac
    _save(page, fitz.Rect(a * W, b * H, c * W, d * H), name)


if __name__ == "__main__":
    box("ch1_classification", os.path.join(NOTES, "Notes by AKS Sir", "Telecommunication Chapter I A.pdf"), 4, (0.04, 0.205, 0.96, 0.612))
    cap("ch1_pulse_train", GNAN, 41, r"3\.6", above=0, pad=5)
    cap("ch1_hierarchy_ituT", GNAN, 23, r"1\.11")
    cap("ch1_strowger_block", GNAN, 76, r"4\.7")
