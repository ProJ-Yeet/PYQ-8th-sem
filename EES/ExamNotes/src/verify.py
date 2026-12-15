# -*- coding: utf-8 -*-
"""Independently recompute every published numerical answer in ch3-num.tex and ch4-num.tex.

Run from src\\:  python verify.py
Each answer is recomputed from the problem statement and the stated
assumptions, compared with the value the notes print, and that printed
string is also looked up in those files so the page and this check cannot
drift apart.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = "".join(open(os.path.join(HERE, f), encoding="utf8").read()
              for f in ("ch3-num.tex", "ch4-num.tex"))

N_OK = 0
FAIL = []


def chk(label, got, printed, tol=None):
    """printed: the string as it appears in the notes."""
    global N_OK
    want = float(printed)
    if tol is None:
        tol = 0.006 if abs(want) < 1e4 else abs(want) * 1e-6 + 0.006
    if abs(got - want) > tol:
        FAIL.append(f"{label}: recomputed {got:.6f} but notes print {printed}")
    elif printed not in TEX:
        FAIL.append(f"{label}: value {printed} not found in ch3-num.tex / ch4-num.tex")
    else:
        N_OK += 1


def ceil(x):
    return math.ceil(x - 1e-9)


# shared conventions (stated in the notes)
FD, ETA_C = 0.9, 0.95
MOD_A = dict(imp=5.62, isc=6.07, vnom=12, wp=100)
MOD_B = dict(imp=8.78, isc=9.33, vnom=24, wp=330)


def array(ah, psh, mod, vsys):
    i = ah / (psh * FD * ETA_C)
    return i, i / mod["imp"], ceil(i / mod["imp"]), ceil(vsys / mod["vnom"])


def battery(e, na, vsys, dod, eta):
    return e * na / (vsys * dod * eta)


chk("factor 4.5", 4.5 * FD * ETA_C, "3.8475")
chk("factor 4", 4 * FD * ETA_C, "3.42")

# ---- slide correction (Ch4 deck 950 W example)
chk("slide 8906.25", 22800 * 3 / (12 * 0.8 * 0.8), "8906.25")
chk("slide quotient", 8906.25 / 300, "29.6875")
chk("slide at 48 V", 22800 * 3 / (48 * 0.64), "2226.56")

# ---- P1 (82 Ch): rooftop 48 V with AC output
loads = [(5, 1, 24), (11, 2, 3 + 4), (13, 1, 24), (33, 1, 2), (1200, 1, 24)]
e_ac = sum(w * q * h for w, q, h in loads)
chk("P1 AC Wh", e_ac, "29452")
chk("P1 peak", 5 + 2 * 11 + 13 + 33 + 1200, "1273")
e_dc = e_ac / 0.93
chk("P1 DC Wh", e_dc, "31668.82")
ah = e_dc / 48
chk("P1 Ah", ah, "659.77")
i, np_raw, np_, ns = array(ah, 4.5, MOD_B, 48)
chk("P1 Iarray", i, "171.48")
chk("P1 Np raw", np_raw, "19.53")
assert (np_, ns) == (20, 2), (np_, ns)
chk("P1 Wp", np_ * ns * 330, "13200")
c = battery(e_dc, 2, 48, 0.7, 0.85)
chk("P1 numerator", e_dc * 2, "63337.63")
chk("P1 denominator", 48 * 0.7 * 0.85, "28.56")
chk("P1 CB", c, "2217.70")
chk("P1 batt parallel raw", c / 200, "11.09")
assert ceil(c / 200) * 4 == 48
chk("P1 inverter VA", 1273 / (0.8 * 0.93), "1711.02")
chk("P1 MPPT check", e_dc / (4.5 * 0.855 * 330), "24.94")

# ---- P2 (81 Ch): 12 V household
loads = [(7, 2, 10), (40, 1, 4), (65, 1, 4), (12, 1, 24), (25, 2, 2)]
e = sum(w * q * h for w, q, h in loads)
chk("P2 Wh", e, "948")
chk("P2 Ah", e / 12, "79")
i, np_raw, np_, ns = array(e / 12, 4.5, MOD_A, 12)
chk("P2 Iarray", i, "20.53")
chk("P2 Np raw", np_raw, "3.65")
assert (np_, ns) == (4, 1)
c = battery(e, 2, 12, 0.8, 0.9)
chk("P2 CB", c, "219.44")
assert ceil(c / 100) == 3
pt = sum(w * q for w, q, _ in loads)
chk("P2 ILmax", pt / 12, "15.08")
chk("P2 load side", 2 * pt / 12, "30.17")
chk("P2 array side", 2 * 4 * 6.07, "48.56")

# ---- P3 (80 Ch): 1000 W, 48 V DC, PSH 4
e = 1000 * 24
chk("P3 Wh", e, "24000")
chk("P3 Ah", e / 48, "500")
i, np_raw, np_, ns = array(e / 48, 4, MOD_B, 48)
chk("P3 Iarray", i, "146.20")
chk("P3 Np raw", np_raw, "16.65")
assert (np_, ns) == (17, 2)
chk("P3 kWp", np_ * ns * 330 / 1000, "11.22")
chk("P3 Np module A raw", i / 5.62, "26.01")
assert ceil(i / 5.62) == 27
c = battery(e, 2, 48, 0.8, 0.8)
chk("P3 CB", c, "1562.5")
chk("P3 batt raw", c / 200, "7.81")
assert ceil(c / 200) * 4 == 32
chk("P3 ILmax", 1000 / 48, "20.83")
chk("P3 load side", 2 * 1000 / 48, "41.67")
chk("P3 array side", 2 * 17 * 9.33, "317.22")

# ---- P4 (82 Shr): router + LEDs, 12 V
e = 10 * 24 + 4 * 5 * 9
chk("P4 Wh", e, "420")
chk("P4 Ah", e / 12, "35")
i, np_raw, np_, ns = array(e / 12, 4.5, MOD_A, 12)
chk("P4 Iarray", i, "9.10")
chk("P4 Np raw", np_raw, "1.62")
assert (np_, ns) == (2, 1)
c = battery(e, 2, 12, 0.8, 0.8)
chk("P4 CB", c, "109.38", tol=0.006)
assert ceil(c / 100) == 2
chk("P4 ILmax", 30 / 12, "2.5")
chk("P4 array side", 2 * 2 * 6.07, "24.28")

# ---- P5 (79 Ch): 15 laptops, 24 V
e_ac = 15 * 50 * 6
chk("P5 AC Wh", e_ac, "4500")
e_dc = e_ac / 0.9
chk("P5 DC Wh", e_dc, "5000")
chk("P5 Ah", e_dc / 24, "208.33")
i, np_raw, np_, ns = array(e_dc / 24, 4.5, MOD_A, 24)
chk("P5 Iarray", i, "54.15")
chk("P5 Np raw", np_raw, "9.63")
assert (np_, ns) == (10, 2)
c = battery(e_dc, 2, 24, 0.8, 0.8)
chk("P5 CB", c, "651.04")
assert ceil(c / 200) * 2 == 8
chk("P5 inverter", 750 / (0.8 * 0.9), "1041.67")
chk("P5 ILmax", 750 / 0.9 / 24, "34.72")
chk("P5 load side", 2 * 750 / 0.9 / 24, "69.44")
chk("P5 array side", 2 * 10 * 6.07, "121.4")

# ---- P6 (79 Ch): 200 W BTS 20 h, 48 V
e = 200 * 20
chk("P6 Wh", e, "4000")
chk("P6 Ah", e / 48, "83.33")
i, np_raw, np_, ns = array(e / 48, 4.5, MOD_A, 48)
chk("P6 Iarray", i, "21.66")
chk("P6 Np raw", np_raw, "3.85")
assert (np_, ns) == (4, 4)
c = battery(e, 2, 48, 0.8, 0.8)
chk("P6 CB", c, "260.42")
assert ceil(c / 100) == 3
chk("P6 ILmax", 200 / 48, "4.17")
chk("P6 load side", 2 * 200 / 48, "8.33")
chk("P6 array side", 2 * 4 * 6.07, "48.56")

# ---- P7 (81 Ba): 24 desktops, 48 V
e_ac = 24 * 200 * 6
chk("P7 AC Wh", e_ac, "28800")
e_dc = e_ac / 0.9
chk("P7 DC Wh", e_dc, "32000")
chk("P7 Ah", e_dc / 48, "666.67")
i, np_raw, np_, ns = array(e_dc / 48, 4.5, MOD_B, 48)
chk("P7 Iarray", i, "173.27")
chk("P7 Np raw", np_raw, "19.73")
assert (np_, ns) == (20, 2)
c = battery(e_dc, 2, 48, 0.8, 0.8)
chk("P7 CB", c, "2083.33")
chk("P7 batt raw", c / 200, "10.42")
assert ceil(c / 200) * 4 == 44
chk("P7 inverter", 4800 / (0.8 * 0.9), "6666.67")
chk("P7 NA=1 bank", c / 2, "1041.67")

# ---- hydropower
RHO_W, G = 1000, 9.81
chk("Ch3 P1 power W", RHO_W * G * 0.2 * 100 * 0.5, "98100")
p9 = RHO_W * G * 0.6 * 75 * 0.75
chk("Ch3 P2 power W", p9, "331087.5")
chk("Ch3 P2 energy kWh", p9 / 1000 * 300 * 24, "2383830")
chk("Ch3 P3 head", 2525 - 2500, "25")
p10 = RHO_W * G * 0.1 * 25
chk("Ch3 P3 power W", p10, "24525")
chk("Ch3 P3 at 70%", 0.7 * p10 / 1000, "17.17")

# ---- wind
a11 = math.pi * 49 ** 2
chk("Ch3 P4 area", a11, "7542.96")
chk("Ch3 P4 power", 0.45 * 0.5 * 1.23 * a11 * 10 ** 3, "2087515.28")
chk("Ch3 P4 wind power", 0.5 * 1.23 * a11 * 1000, "4638922.84")
a12 = math.pi * 62 ** 2
chk("Ch3 P5 area", a12, "12076.28")
chk("Ch3 P5 v3", 24 ** 3, "13824")
chk("Ch3 P5 power", 0.6 * 0.5 * 1.50 * a12 * 24 ** 3, "75124136.06")
chk("Ch3 P5 Betz", 16 / 27, "0.593", tol=0.0005)
a13 = math.pi * 3.5 ** 2
chk("Ch3 P6 area", a13, "38.48")
pw = 0.5 * 1.225 * a13 * 9 ** 3
chk("Ch3 P6 wind power", pw, "17183.81")
chk("Ch3 P6 generated", 0.85 * pw, "14606.24")
chk("Ch3 P6 farm", 200 * 0.85 * pw, "2921248.51")
chk("Ch3 P6 energy MWh", 200 * 0.85 * pw * 8760 / 1e6, "25590.14", tol=0.05)
chk("Ch3 P6 energy GWh", 200 * 0.85 * pw * 8760 / 1e9, "25.59")

# ---- alternative method (EES Chapter 4 class notes)
e_alt = 18 * 4 + 60 * 2 + 75 * 12
chk("ALT load", e_alt, "1092")
chk("ALT panels Wh", e_alt * 1.3, "1419.6")
chk("ALT Wp", e_alt * 1.3 / 3.43, "413.88")
chk("ALT modules", e_alt * 1.3 / 3.43 / 110, "3.76")
chk("ALT inverter", (18 + 60 + 75) * 1.3, "198.9")
chk("ALT battery", e_alt * 3 / (0.85 * 0.6 * 12), "535.29")
chk("ALT controller", 4 * 7.5 * 1.3, "39")
chk("ALT2 load", (2 * 18 + 2 * 60) * 6, "936")
chk("ALT2 panel W", 40 * 0.75 * 0.81, "24.3")
chk("ALT2 panel Wh", 40 * 0.75 * 0.81 * 8, "194.4")
chk("ALT2 panels", 936 / 194.4, "4.81")

if FAIL:
    print("\n".join(FAIL))
    sys.exit(f"{len(FAIL)} FAILED, {N_OK} ok")
print(f"all {N_OK} checks pass")
