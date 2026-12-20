"""Descriptive control added after the results (deviation, see README Analysis): static mixes with the
same average equity share as S20 / S10 (M90: 90/10, M95: 95/5, yearly January rebalance).
Usage: python3 -I m90_check.py <input dir>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sleeve as S

def static(R, RF, mo, w):
    E, C = w * (1 - S.COST), 1 - w
    for i in range(len(R)):
        E *= 1 + R[i]; C *= 1 + RF[i]
        if mo[i] == 1:
            d = E - w * (E + C)
            if d > 0: E -= d; C += d * (1 - S.COST)
            else: C += d; E += -d * (1 - S.COST)
    return E + C

d = sys.argv[1]
us = S.french_daily_to_monthly(os.path.join(d, "F-F_Research_Data_Factors_daily.csv"))
dev = S.french_monthly(os.path.join(d, "Developed_3_Factors.csv"))
cz = S.acwi_czk(os.path.join(d, "msci_892400_CZK_m.json"), os.path.join(d, "cnb_repo.txt"))
for name, D in [("US", us), ("US hold-out", us.loc["2010-01-01":]), ("Developed", dev), ("ACWI CZK", cz)]:
    R, RF, mo = D.R.to_numpy(), D.RF.to_numpy(), D.index.month.to_numpy(); n = len(R)
    bh = S.cagr(S.simulate(R, RF, mo, "BH")["W"], n)
    out = [f"{name}: BH {bh:.2%}"]
    for lab, w in [("M90", 0.9), ("M95", 0.95)]:
        out.append(f"{lab} {100*(S.cagr(static(R, RF, mo, w), n)-bh):+.2f} pp")
    for r in ("S20", "S10"):
        out.append(f"{r} {100*(S.cagr(S.simulate(R, RF, mo, r)['W'], n)-bh):+.2f} pp")
    print(" | ".join(out))
