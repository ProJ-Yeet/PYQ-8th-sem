# -*- coding: utf-8 -*-
"""Figure crops for Telecom Ch5 (shared cropper lives in figs_ch1.py)."""
from figs_ch1 import cap, box, GNAN, BELL

if __name__ == "__main__":
    cap("ch5_outband", GNAN, 164, r"7\.4")
    cap("ch5_ccs_modes", GNAN, 170, r"7\.10")
    cap("ch5_ss7_network", GNAN, 175, r"7\.12")
    cap("ch5_link_types", GNAN, 176, r"7\.13\. Signalling link")
    cap("ch5_ss7_stack", GNAN, 177, r"7\.14")
    cap("ch5_signal_units", GNAN, 180, r"7\.15", pad=8)
