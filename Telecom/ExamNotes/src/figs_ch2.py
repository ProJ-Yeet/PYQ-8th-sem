# -*- coding: utf-8 -*-
"""Figure crops for Telecom Ch2 (shared cropper lives in figs_ch1.py)."""
from figs_ch1 import cap, box, GNAN, BELL

if __name__ == "__main__":
    cap("ch2_hybrid", GNAN, 44, r"3\.11", pad=12)
    cap("ch2_echo_path", GNAN, 46, r"3\.12")
