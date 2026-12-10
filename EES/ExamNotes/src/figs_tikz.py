# -*- coding: utf-8 -*-
r"""Render every TikZ diagram macro (\newcommand{\figXxx} in chN-figs.tex)
to figs/figXxx.png, for the Anki deck (tools/anki_from_notes.py maps a
\figXxx macro to figs/figXxx.png). The PDFs use the TikZ directly; these
PNGs are only a build input for the deck.

    python figs_tikz.py            # all chapters
    python figs_tikz.py ch7 ch8    # some chapters

Each figure is set alone in a 12 cm minipage (\resizebox{\linewidth}
figures fill it), compiled with pdflatex, rendered at 200 dpi and cropped
to its ink. A blank render fails loudly.
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

import fitz
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, "figs")
BS = chr(92)
DEF_RE = re.compile(re.escape(BS) + r"newcommand\{" + re.escape(BS) + r"(fig[A-Za-z]+)\}")


def render(figfile, name, work):
    tex = (BS + "documentclass[10pt]{article}\n"
           + BS + "input{preamble}\n"
           + BS + "input{" + os.path.splitext(os.path.basename(figfile))[0] + "}\n"
           + BS + "pagestyle{empty}\n"
           + BS + "begin{document}\n"
           + BS + "begin{minipage}{12cm}" + BS + "centering " + BS + name + BS + "end{minipage}\n"
           + BS + "end{document}\n")
    stem = "_tikz_" + name
    with open(os.path.join(work, stem + ".tex"), "w", encoding="utf8") as fh:
        fh.write(tex)
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                        "-output-directory", work, os.path.join(work, stem + ".tex")],
                       cwd=HERE, capture_output=True, text=True,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    pdf = os.path.join(work, stem + ".pdf")
    if r.returncode or not os.path.exists(pdf):
        err = [l for l in r.stdout.splitlines() if l.startswith("!")]
        sys.exit(f"{name}: pdflatex failed {err[:3]}")
    pix = fitz.open(pdf)[0].get_pixmap(dpi=200)
    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    box = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 12 else 0).getbbox()
    if not box:
        sys.exit(f"{name}: rendered blank")
    pad = 12
    box = (max(0, box[0] - pad), max(0, box[1] - pad),
           min(im.width, box[2] + pad), min(im.height, box[3] + pad))
    out = os.path.join(FIGS, name + ".png")
    im.crop(box).save(out)
    print(f"{name:22} {box[2]-box[0]:5d}x{box[3]-box[1]:<5d} <- {os.path.basename(figfile)}")


def main():
    os.makedirs(FIGS, exist_ok=True)
    want = sys.argv[1:]
    files = sorted(glob.glob(os.path.join(HERE, "ch*-figs.tex")))
    if want:
        files = [f for f in files if os.path.basename(f).split("-")[0] in want]
    work = tempfile.mkdtemp(prefix="tikz_")
    try:
        for f in files:
            for name in DEF_RE.findall(open(f, encoding="utf8").read()):
                render(f, name, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
