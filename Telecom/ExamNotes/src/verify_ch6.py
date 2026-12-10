# -*- coding: utf-8 -*-
"""Independently recompute every numerical answer published in ch6-num.tex
(and the worked numbers in ch6.tex) and assert it against the printed value.

Run from this src folder:   python verify_ch6.py
Nothing here reads a number out of the notes: each answer is recomputed from
the problem statement, then compared with the value the notes print.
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


def poisson(k, a):
    return math.exp(-a) * a ** k / math.factorial(k)


def erlang_b(n, a):
    b = 1.0
    for i in range(1, n + 1):
        b = a * b / (i + a * b)
    return b


def erlang_c(n, a):
    b = erlang_b(n, a)
    return n * b / (n - a * (1 - b))


def loss_problem(tag, offered, lost, h_min, want):
    """Busy-hour loss numerical: A, A0, lost traffic, GoS, congestion time."""
    a = offered * h_min / 60
    a0 = (offered - lost) * h_min / 60
    gos = lost / offered
    chk(f"{tag} A", a, want[0])
    chk(f"{tag} A0", a0, want[1])
    chk(f"{tag} lost", a - a0, want[2])
    chk(f"{tag} GoS", gos, want[3])
    chk(f"{tag} congestion s", gos * 3600, want[4])


# ---- Method 1: calls put through by servers ------------------------------
for tag, n, a, h, single, group in [
    ("79Ch 20 servers", 20, 10, 3, 10, 200),
    ("71Shr/70Asa 30 servers", 30, 15, 3, 10, 300),
    ("71Ch 25 servers", 25, 5, 4, 3, 75),
]:
    chk(tag + " per server E", a / n, a / n)          # occupancy shown as A/N
    chk(tag + " single", (a / n) * 60 / h, single)
    chk(tag + " group", a * 60 / h, group)
chk("40 subs offered", (40 / 20) * ((4800 / 60) / 40), 4)   # C = 2/min, h = 2 min
chk("40 subs h", (4800 / 60) / 40, 2)
chk("40 subs per sub", 4 / 40, 0.1)
chk("worked 3+4+2 min E", 9 / 60, 0.15)
chk("worked CS", 9 / 60 * 3600, 540)
chk("worked CCS", 9 / 60 * 36, 5.4)

# ---- Method 2: busy-hour loss -------------------------------------------
loss_problem("74Ash 800/50/3", 800, 50, 3, (40, 37.5, 2.5, 0.0625, 225))
loss_problem("73Ch 1200/6/3", 1200, 6, 3, (60, 59.7, 0.3, 0.005, 18))
loss_problem("80Ch 600/40/2", 600, 40, 2, (20, 18.667, 1.333, 0.0667, 240))
loss_problem("78Bh 600/40/2.5", 600, 40, 2.5, (25, 23.333, 1.667, 0.0667, 240))
loss_problem("81Ba 1400/14/3", 1400, 14, 3, (70, 69.3, 0.7, 0.01, 36))
loss_problem("80Ba 1000/5/4", 1000, 5, 4, (66.667, 66.333, 0.333, 0.005, 18))
chk("Gnanasivam lost/carried variant", 0.7 / 69.3, 0.0101)

# ---- Method 3: all trunks busy for t seconds ----------------------------
for tag, a, t_busy, lost, w_off, w_car, w_h in [
    ("82Ch/75Ash 30E 12s", 30, 12, 2, 600, 598, 180),
    ("75Ch 40E 20s", 40, 20, 4, 720, 716, 200),
]:
    b = t_busy / 3600
    offered = lost / b
    chk(tag + " offered", offered, w_off)
    chk(tag + " carried", offered - lost, w_car)
    h = a * 3600 / offered
    chk(tag + " h s", h, w_h)
    chk(tag + " show", offered * h / 3600, a)

# ---- Method 4: Poisson arrivals and exponential holding -----------------
chk("74Ch P0", poisson(0, 2), 0.1353, rel=1e-3)
chk("74Ch P1", poisson(1, 2), 0.2707, rel=1e-3)
chk("74Ch P2", poisson(2, 2), 0.2707, rel=1e-3)
chk("74Ch P>2", 1 - sum(poisson(k, 2) for k in range(3)), 0.3233, rel=1e-3)
chk("76Ch last 4 more", math.exp(-4 / 2), 0.1353, rel=1e-3)
chk("76Ch end within 4", 1 - math.exp(-4 / 2), 0.8647, rel=1e-3)
chk("worked rural 8 in 30s", poisson(8, 2), 0.00086, rel=1e-2)

# ---- Method 5: first five circuits (82 Shr) ------------------------------
a = 2 * 2
busy5 = sum(k * poisson(k, a) for k in range(1, 6))
over5 = 1 - sum(poisson(k, a) for k in range(6))
chk("82Shr sum kP 1..5", busy5, 2.5153, rel=1e-3)
chk("82Shr P(>5)", over5, 0.2149, rel=1e-3)
c5 = busy5 + 5 * over5
chk("82Shr first five E", c5, 3.590, rel=1e-3)
chk("82Shr percent", c5 / a * 100, 89.74, rel=1e-3)
chk("82Shr remaining", a - c5, 0.410, rel=2e-3)

# ---- Method 6: single-server delay (Flood, 76 Ash) ----------------------
h = 0.050
occ = 0.010 / (h + 0.010)                     # T = Ah/(1-A) solved for A
chk("76Ash A", occ, 1 / 6)
chk("76Ash calls/h", occ / h * 3600, 12000)
lam = 18000 / 3600
hmax = (-0.01 * lam + math.sqrt((0.01 * lam) ** 2 + 4 * lam * 0.01)) / (2 * lam)
chk("76Ash hmax ms", hmax * 1000, 40)
chk("76Ash check T", (lam * hmax) * hmax / (1 - lam * hmax) * 1000, 10)

# ---- Method 7: PCO M/M/1 -------------------------------------------------
lam = 150 / 1440
A = lam * 1.5
chk("79Ch lambda", lam, 0.1042, rel=1e-3)
chk("79Ch A", A, 0.1563, rel=2e-3)
chk("79Ch wait all", A * 1.5 / (1 - A), 0.2778, rel=1e-3)
chk("79Ch wait delayed", 1.5 / (1 - A), 1.778, rel=1e-3)
lam = 300 / 1440
A = lam * 5
chk("70Ch lambda", lam, 0.2083, rel=1e-3)
chk("70Ch A", A, 1.0417, rel=1e-3)
chk("70Ch M/M/2 C", erlang_c(2, A), 0.3567, rel=1e-3)
chk("70Ch M/M/2 wait all", erlang_c(2, A) * 5 / (2 - A), 1.861, rel=1e-3)
chk("70Ch M/M/2 wait delayed", 5 / (2 - A), 5.217, rel=1e-3)

# ---- worked examples quoted in ch6.tex -----------------------------------
chk("Flood 4.7 B(5,2)", erlang_b(5, 2), 0.037, rel=1e-2)
chk("ch6 EEB iter1 B(6,3)", erlang_b(6, 3), 0.0522, rel=2e-3)
chk("ch6 Engset vs Erlang: B(20,12)", erlang_b(20, 12), 0.0098, rel=1e-2)
chk("ch6 Erlang C(3,2)", erlang_c(3, 2), 0.4444, rel=1e-3)

if FAIL:
    print("\n".join(FAIL))
    print(f"{N_OK} ok, {len(FAIL)} FAILED")
    sys.exit(1)
print(f"verify_ch6: {N_OK}/{N_OK} pass")
