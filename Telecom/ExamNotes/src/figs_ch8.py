# -*- coding: utf-8 -*-
"""Figures for Ch8 Data Communication: every crop is reproducible from here.

Run from this src folder:   python figs_ch8.py
Each figure is a clip-render of an embedded raster's rectangle on the source
page (so a shadow frame drawn under the picture is composited correctly), or
a manual box in page fractions. Never redrawn.
"""
import os
import fitz

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, "..", "..", "Notes"))
OUT = os.path.join(HERE, "figs")
SS = os.path.join("SS note(tf is this shit)", "Chapter 8 Data Coomunication.pdf")
KEC18 = os.path.join("Notes [KEC]", "Telecommunication-lecture18-DataCommunication.pdf")
DPI = 170


def add(name, pdf, page, pick=0, box=None, pad=0):
    doc = fitz.open(os.path.join(NOTES, pdf))
    pg = doc[page - 1]
    if box:
        W, H = pg.rect.width, pg.rect.height
        clip = fitz.Rect(box[0] * W, box[1] * H, box[2] * W, box[3] * H)
    else:
        rects = []
        for im in pg.get_images(full=True):
            for r in pg.get_image_rects(im[0]):
                rects.append(r)
        rects.sort(key=lambda r: -r.width * r.height)
        clip = rects[pick] + (-pad, -pad, pad, pad)
        clip &= pg.rect
    pix = pg.get_pixmap(dpi=DPI, clip=clip)
    path = os.path.join(OUT, name + ".png")
    pix.save(path)
    print(f"{name:24} {pix.width}x{pix.height}  <- {os.path.basename(pdf)} p{page}")


os.makedirs(OUT, exist_ok=True)
add("ch8_taxonomy", SS, 6)
add("ch8_circuit", SS, 8)
add("ch8_datagram", SS, 15)
add("ch8_datagram_delay", SS, 17)
add("ch8_vc", SS, 19)
add("ch8_vc_delay", SS, 26)
add("ch8_ipsilon", SS, 33)
add("ch8_trad_switch", SS, 68)
add("ch8_softswitch", SS, 69)
add("ch8_isdn_services", SS, 73)
add("ch8_isdn_bri", SS, 84)
add("ch8_isdn_pri", SS, 86)
add("ch8_isdn_func", SS, 89)
add("ch8_isdn_refpts", SS, 92)
add("ch8_isdn_layers", SS, 93)
add("ch8_bri_frame", SS, 95)
add("ch8_dsl_block", KEC18, 11)
add("ch8_adsl_block", KEC18, 14)
add("ch8_isdn_arch_kec", KEC18, 9)
