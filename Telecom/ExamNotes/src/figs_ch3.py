# -*- coding: utf-8 -*-
"""Crop every Chapter 3 figure from its source PDF into figs/ (never redrawn).

    python figs_ch3.py            # writes figs/ch3_*.png

Uses the caption-anchored cropper from figs_ch4.py (Gnanasivam is a vector
textbook, so the box is found from the text layer alone).
"""
import os

from figs_ch4 import FIGS, GN, cap


def main():
    os.makedirs(FIGS, exist_ok=True)
    cap("ch3_fdm_principle", GN, 59, r"Fig\. 3\.22\.")
    cap("ch3_t1_carrier", GN, 60, r"Fig\. 3\.24\.")
    cap("ch3_ds1_frame", GN, 166, r"Fig\. 7\.5\.")
    cap("ch3_e1_frame", GN, 167, r"Fig\. 7\.6\.")
    cap("ch3_sync_tdm", GN, 239, r"Fig\. 10\.2\.")
    cap("ch3_stdm", GN, 240, r"Fig\. 10\.3\.")
    cap("ch3_wdm", GN, 241, r"Fig\. 10\.5\.")


if __name__ == "__main__":
    main()
