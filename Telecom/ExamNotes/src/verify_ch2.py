# -*- coding: utf-8 -*-
"""Independently recompute every published numerical answer in Ch1 and Ch2.

Run from src\\:  python verify_ch2.py
Nothing is read from the notes; each answer is recomputed from the problem
statement and asserted against the value printed in ch2-num.tex / ch1.tex.
"""
import math
import sys

N_OK = 0
FAIL = []


def chk(label, got, want, tol=None, rel=2e-3):
    """Assert a recomputed value matches the value printed in the notes."""
    global N_OK
    if tol is None:
        tol = abs(want) * rel if want else 1e-9
    if abs(got - want) <= tol:
        N_OK += 1
    else:
        FAIL.append(f"{label}: recomputed {got!r} but notes print {want!r} (tol {tol:.3g})")


def dbm(mw):
    return 10 * math.log10(mw)


# ---- ch2-num Problem 1 (80 Ba Q1b): SNR of amplified line
Ps = dbm(10)
chk("P1 Ps dBm", Ps, 10)
loss = 100 * 2
chk("P1 total loss", loss, 200)
n = loss / 50
chk("P1 amplifiers", n, 4)
chk("P1 section length km", 50 / 2, 25)
Sin = Ps - 50
chk("P1 S_in", Sin, -40)
Neff = -138 + 7
chk("P1 N_eff", Neff, -131)
snr1 = Sin - Neff
chk("P1 SNR one stage", snr1, 91)
chk("P1 10log4", 10 * math.log10(4), 6.02, tol=0.005)
snr = snr1 - 10 * math.log10(n)
chk("P1 SNR", snr, 84.98, tol=0.005)
chk("P1 SNR rounded", round(snr), 85)

# ---- ch2-num Problem 2 (80 Ba Q1c): echo
BRL, S, two_w_loss, two_w_delay, rt = 3, 3, 6, 1, 20
L = S / 2 - BRL
chk("P2 L", L, -1.5)
AT = 2 * two_w_loss + 2 * L + BRL
chk("P2 talker echo att", AT, 12)
DT = rt + 2 * two_w_delay
chk("P2 talker echo delay", DT, 22)
AL = 2 * (BRL + L)
chk("P2 listener echo att", AL, 3)

# ---- ch1 old-course numerical (79 Bh Q1b): rotary dial time
digits = [0, 1, 1, 9, 1, 4, 4, 4, 1, 4, 6, 3, 0]
pulses = sum(10 if d == 0 else d for d in digits)
chk("dial pulses", pulses, 58)
chk("dial digits", len(digits), 13)
rot = len(digits) * 0.6
chk("dial rotation", rot, 7.8)
gaps = (len(digits) - 1) * 0.2
chk("dial gaps", gaps, 2.4)
chk("dial pulsing nominal", pulses * 0.1, 5.8)
chk("dial pulsing 11pps", pulses / 11, 5.27, tol=0.005)
chk("dial pulsing 9pps", pulses / 9, 6.44, tol=0.005)
chk("dial total nominal", rot + gaps + pulses * 0.1, 16.0)
chk("dial total fast", rot + gaps + pulses / 11, 15.47, tol=0.005)
chk("dial total slow", rot + gaps + pulses / 9, 16.64, tol=0.005)
# fully connected network links quoted in ch1
chk("n(n-1)/2 n=5", 5 * 4 / 2, 10)
chk("n(n-1)/2 n=50", 50 * 49 / 2, 1225)

print(f"{N_OK} ok, {len(FAIL)} failed")
for f in FAIL:
    print("  FAIL", f)
sys.exit(1 if FAIL else 0)
