# -*- coding: utf-8 -*-
"""Independently recompute every numerical answer published in ch4-num.tex
(and the worked figures in ch4.tex) and assert it against the printed value.

    python verify_ch4.py          # exit 0 = all pass

A check, not a source: every value is recomputed here from the problem data
in plain Python; the second argument of chk() is what the .tex prints.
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


# ------------------------------------------------------------ helpers
def three_stage(N, n, k):
    """Crosspoints of a symmetric three-stage N x N switch (Bellamy eq 5.1).
    Returns (stage1, stage2, stage3, total)."""
    m = N // n                     # number of first-stage (and third-stage) arrays
    s1 = m * (n * k)               # m arrays of n x k
    s2 = k * (m * m)               # k arrays of m x m
    s3 = m * (k * n)               # m arrays of k x n
    return s1, s2, s3, s1 + s2 + s3


def lee_3stage(p, n, k):
    """Lee-graph blocking of a three-stage (or STS) switch: B = (1 - q'^2)^k."""
    pp = p * n / k
    return (1 - (1 - pp) ** 2) ** k


def lee_tst(p, c, l):
    """Lee-graph blocking of a TST switch (Bellamy eq 5.16): B = (1 - q1^2)^l,
    q1 = 1 - p/alpha, alpha = l/c."""
    p1 = p * c / l
    return (1 - (1 - p1) ** 2) ** l


# ------------------------------------------------------------ Problem 1: 72 Ch
s = three_stage(16, 4, 4)
chk("P1 stage1", s[0], 64)
chk("P1 stage2", s[1], 64)
chk("P1 stage3", s[2], 64)
chk("P1 total", s[3], 192)
chk("P1 single-stage", 16 * 16, 256)
chk("P1 saving %", 100 * (256 - s[3]) / 256, 25.0)

# ------------------------------------------------------------ Problem 2: 79 Ch, 73 Shr
s = three_stage(16, 4, 5)
chk("P2 stage1", s[0], 80)
chk("P2 stage2", s[1], 80)
chk("P2 total", s[3], 240)
chk("P2 saving %", 100 * (256 - s[3]) / 256, 6.25)
chk("P2 Clos k", 2 * 4 - 1, 7)
chk("P2 Clos total", three_stage(16, 4, 7)[3], 336)

# ------------------------------------------------------------ Problem 3: 75 Ch
s = three_stage(20, 5, 6)
chk("P3 N", 4 * 5, 20)
chk("P3 stage1", s[0], 120)
chk("P3 stage2", s[1], 96)
chk("P3 stage3", s[2], 120)
chk("P3 total", s[3], 336)
chk("P3 single", 20 * 20, 400)
chk("P3 saving %", 100 * (400 - s[3]) / 400, 16.0)

# ------------------------------------------------------------ Problem 4: 78 Bh
s = three_stage(200, 20, 4)
chk("P4 arrays", 200 // 20, 10)
chk("P4 stage1", s[0], 800)
chk("P4 stage2", s[1], 400)
chk("P4 total", s[3], 2000)
chk("P4 single", 200 * 200, 40000)
chk("P4 Clos k (n=20)", 2 * 20 - 1, 39)
chk("P4 Clos total (n=20)", three_stage(200, 20, 39)[3], 19500)
n_opt = math.sqrt(200 / 2)
chk("P4 n_opt", n_opt, 10)
chk("P4 k_opt", 2 * 10 - 1, 19)
chk("P4 arrays_opt", 200 // 10, 20)
s = three_stage(200, 10, 19)
chk("P4 opt stage1", s[0], 3800)
chk("P4 opt stage2", s[1], 7600)
chk("P4 opt total", s[3], 15200)
chk("P4 Nx(min) formula", 4 * 200 * (math.sqrt(2 * 200) - 1), 15200)
chk("P4 saving vs single %", 100 * (40000 - 15200) / 40000, 62.0)

# ------------------------------------------------------------ Problem 5: 74 Ash
# Connection memory, bit j (left to right) = input trunk I(j+1).
cm = {
    0: ["00100", "01000", "10000", "00010"],
    1: ["10000", "00100", "01000", "00001"],
    2: ["00001", "00010", "00100", "10000"],
    3: ["01000", "10000", "00010", "00100"],
}
letters = "ABCDE"
# channel in slot t_k of trunk I_j is <letter j><k+1>  (A1 arrives first)
printed = {   # output trunk -> channels in t0..t3, as printed in the table
    1: ["C1", "A2", "E3", "B4"],
    2: ["B1", "C2", "D3", "A4"],
    3: ["A1", "B2", "C3", "D4"],
    4: ["D1", "E2", "A3", "C4"],
}
paths = 0
for t in range(4):
    for o in range(4):
        word = cm[t][o]
        assert word.count("1") == 1
        j = word.index("1")
        got = f"{letters[j]}{t + 1}"
        paths += 1
        if got != printed[o + 1][t]:
            FAIL.append(f"P5 O{o+1} t{t}: recomputed {got} but notes print {printed[o+1][t]}")
        else:
            N_OK += 1
chk("P5 virtual paths", paths, 16)
chk("P5 crosspoints", 5 * 4, 20)
idle = []
for t in range(4):
    used = {cm[t][o].index("1") for o in range(4)}
    idle.append([j for j in range(5) if j not in used][0] + 1)
for t, want in enumerate([5, 4, 2, 5]):
    chk(f"P5 idle input t{t}", idle[t], want)

# ------------------------------------------------------------ Problem 6: 80 Ba (b)
c = 120
chk("P6 nonblocking l", 2 * c - 1, 239)
p = 0.9   # assumed loading (Bellamy Problem 5.11 uses 0.9 E per channel)
chk("P6 B(120)", lee_tst(p, c, 120), 0.2994, rel=2e-3)
chk("P6 B(150)", lee_tst(p, c, 150), 4.80e-6, rel=5e-3)
chk("P6 B(200)", lee_tst(p, c, 200), 2.24e-21, rel=5e-3)
chk("P6 p1(150)", p * c / 150, 0.72)
chk("P6 p1(200)", p * c / 200, 0.54)

# ------------------------------------------------------------ Problem 7: 80 Bh (worked example)
# 3-stage 16 x 16, n = 4: nonblocking k = 7; with k = 4 a call can block
chk("P7 k", 2 * 4 - 1, 7)
chk("P7 Lee B k=5 p=0.1", lee_3stage(0.1, 4, 5), 8.55e-5, rel=5e-3)

# ------------------------------------------------------------ ch4.tex: STS vs TST illustration, p' = 0.5
chk("ch4 STS k=8 p'=0.5", (1 - 0.5 ** 2) ** 8, 0.100, rel=5e-3)
chk("ch4 TST l=32 p1=0.5", (1 - 0.5 ** 2) ** 32, 1.00e-4, rel=5e-3)
# Bellamy Examples 5.3 / 5.4 (p = 0.1, 16 links x 128 channels): STS k = 7, TST l = 25
chk("ch4 STS ex5.3 B", lee_3stage(0.1, 16, 7), 0.0018, rel=3e-2)
chk("ch4 TST ex5.4 B", lee_tst(0.1, 128, 25), 0.0011, rel=3e-2)

# ------------------------------------------------------------ Bellamy Example 5.4 / table 5.1 spot checks (ch4.tex)
chk("Table 5.1 N=128", 4 * 128 * (math.sqrt(256) - 1), 7680)
chk("E1 slot time us", 125 / 32, 3.9, rel=2e-2)

# ------------------------------------------------------------ ch3.tex: T1 / E1 frame and hierarchy arithmetic
chk("ch3 T1 frame bits", 24 * 8 + 1, 193)
chk("ch3 T1 rate Mbps", 193 * 8000 / 1e6, 1.544)
chk("ch3 T1 bit time us", 1 / 1.544, 0.648, rel=2e-3)
chk("ch3 T1 channel slot us", 125 / 24 * 192 / 193, 5.18, rel=2e-3)
chk("ch3 E1 frame bits", 32 * 8, 256)
chk("ch3 E1 rate Mbps", 256 * 8000 / 1e6, 2.048)
chk("ch3 E1 bit time ns", 1e3 / 2.048, 488, rel=2e-3)
chk("ch3 DS0 kbps", 8 * 8000 / 1e3, 64)
chk("ch3 T2 overhead kbps", (6.312 - 4 * 1.544) * 1e3, 136)
chk("ch3 T3 overhead kbps", (44.736 - 7 * 6.312) * 1e3, 552)
chk("ch3 T4 overhead kbps", (274.176 - 6 * 44.736) * 1e3, 5760)
for got, want in ((24 * 4, 96), (96 * 7, 672), (672 * 6, 4032), (30 * 4, 120), (120 * 4, 480), (480 * 4, 1920)):
    chk(f"ch3 channels {want}", got, want)
chk("ch3 E2 overhead kbps", (8.448 - 4 * 2.048) * 1e3, 256)
chk("ch3 E3 overhead kbps", (34.368 - 4 * 8.448) * 1e3, 576)
chk("ch3 E4 overhead kbps", (139.264 - 4 * 34.368) * 1e3, 1792)
chk("ch3 FDM group kHz", 12 * 4, 48)
chk("ch3 FDM supergroup kHz", 5 * 48, 240)
chk("ch3 T1 signalling kbps (bit 8 every 6th frame)", 8000 / 6 / 1e3, 1.333, rel=2e-3)

if __name__ == "__main__":
    if "--show" in sys.argv:
        print("P6", lee_tst(0.9, 120, 120), lee_tst(0.9, 120, 150), lee_tst(0.9, 120, 200))
        print("P7", lee_3stage(0.1, 4, 5))
    for f in FAIL:
        print("FAIL", f)
    print(f"{N_OK} pass, {len(FAIL)} fail")
    sys.exit(1 if FAIL else 0)
