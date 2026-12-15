# -*- coding: utf-8 -*-
"""Build the Energy, Environment and Society exam-notes PDFs.

Run from inside this src\\ folder:   python build.py [ch2] [ch3-num] ...
With no args it builds everything. Finished PDFs land one level up, in
ExamNotes\\, under their display names; everything else stays in here.

Needs tectonic.exe on PATH or in this folder. See the "PYQ LaTeX project
layout" memory for where to find a copy.

Before building a numerical target, run verify.py: it recomputes every
published answer independently and asserts it against the printed value.
"""
import os
import shutil
import subprocess
import sys
import glob

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)

TARGETS = {
    "ch1": ("ch1-standalone", "Ch1 - Technology and Development.pdf"),
    "ch2": ("ch2-standalone", "Ch2 - Energy Basics.pdf"),
    "ch3": ("ch3-standalone", "Ch3 - Renewable Energy Sources.pdf"),
    "ch3-num": ("ch3-num-standalone", "Ch3 - Renewable Energy Sources - Numerical Problems & Solutions.pdf"),
    "ch4": ("ch4-standalone", "Ch4 - Application of RE Sources to Power Electronic Equipment.pdf"),
    "ch4-num": ("ch4-num-standalone", "Ch4 - Application of RE Sources to Power Electronic Equipment - Numerical Problems & Solutions.pdf"),
    "ch5": ("ch5-standalone", "Ch5 - Solar Electricity for Better Livelihood.pdf"),
    "ch6": ("ch6-standalone", "Ch6 - Energy Storage.pdf"),
    "ch7": ("ch7-standalone", "Ch7 - Environmental Impact of Energy Sources.pdf"),
    "ch8": ("ch8-standalone", "Ch8 - Extra (old EX 701 topics).pdf"),
    # masters last: thin wrappers over the same chapter files
    "master": ("master", "Energy, Environment and Society - Complete Exam Notes.pdf"),
    "master-num": ("master-num", "Energy, Environment and Society - Complete Numerical Problems & Solutions.pdf"),
}


def tectonic():
    if shutil.which("tectonic"):
        return "tectonic"
    local = os.path.join(HERE, "tectonic.exe")
    if os.path.exists(local):
        return local
    # fall back to the Data Mining copy, or any left in a session scratchpad
    sibling = os.path.normpath(os.path.join(
        HERE, "..", "..", "..", "Data Mining", "ExamNotes", "src", "tectonic.exe"))
    if os.path.exists(sibling):
        return sibling
    pat = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Temp", "claude",
                       "D--College-PYQ", "*", "scratchpad", "tectonic.exe")
    hits = glob.glob(pat)
    if hits:
        return hits[0]
    return None   # fall back to pdflatex


def main():
    tex = tectonic()
    names = sys.argv[1:] or list(TARGETS)
    stale = []
    for n in names:
        if n not in TARGETS:
            print("unknown target:", n)
            continue
        stem, pretty = TARGETS[n]
        print(f"--- building {n}")
        if tex:
            r = subprocess.run([tex, "--print", stem + ".tex"], cwd=HERE,
                               capture_output=True, text=True)
            out = (r.stdout or "") + (r.stderr or "")
            err = [l for l in out.splitlines() if l.lower().startswith("error")]
        else:
            out = ""
            for _ in range(2):   # second pass resolves references
                r = subprocess.run(["pdflatex", "-interaction=nonstopmode",
                                    "-halt-on-error", stem + ".tex"], cwd=HERE,
                                   capture_output=True, text=True,
                                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
                out = (r.stdout or "") + (r.stderr or "")
            err = [l for l in out.splitlines() if l.startswith("!")]
            if r.returncode and not err:
                err = ["pdflatex exit %d" % r.returncode]
        if err:
            print("\n".join(err))
            sys.exit(f"{n} FAILED")
        # a \sbs pair taller than \sbsmax cannot fit under its own heading on
        # any page. \Q glues the two together, so such a pair has nowhere to
        # break and prints past the bottom margin. Split it into two pairs at
        # a \lead boundary. See the keeping-a-topic-whole note in preamble.tex.
        tall = sorted(set(l for l in out.splitlines()
                          if l.startswith("@SBS-TOO-TALL")))
        if tall:
            print("\n".join("   " + t for t in tall))
            sys.exit(f"{n}: over-tall \\sbs pair, split it at a \\lead boundary")
        src = os.path.join(HERE, stem + ".pdf")
        dst = os.path.join(OUT, pretty)
        try:
            shutil.move(src, dst)
            print("   ->", pretty)
        except OSError as e:
            # a PDF open in a viewer locks the file on Windows
            stale.append((pretty, stem, e))
            print(f"   !! could not replace {pretty}: {e}")
            print(f"      the fresh build is left as src\\{stem}.pdf")
    if stale:
        print("\nClose these in your PDF viewer and rerun the target:")
        for pretty, stem, _ in stale:
            print(f"  {pretty}")
        sys.exit(1)
    print("done")


if __name__ == "__main__":
    main()
