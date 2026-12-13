"""Decompose CZK-hedged minus unhedged: average carry (i_CZK - i_foreign) vs currency return of the basket in CZK."""
import sys, runpy
sys.argv = ["hedge.py", sys.argv[1], "0.6"]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("hedge.py")
rows = g["rows"]; iCZ, iEU, iUS = g["iCZ"], g["iEU"], g["iUS"]
def ann(xs): 
    w = 1
    for x in xs: w *= 1 + x
    return (w ** (12 / len(xs)) - 1) * 100
for a, label in [("200101", "Full sample"), ("200907", "After mid-2009"), ("201612", "Last 10 years")]:
    sub = [r for r in rows if r["m"] >= a]
    carry = sum(r["hczk"] - r["loc"] + 0.0040 / 12 for r in sub) / len(sub) * 1200
    fxbasket = ann([(1 + r["unh"] + 0.0014 / 12) / (1 + r["loc"]) - 1 for r in sub])
    print(f"{label:16s} avg carry i_CZK - i_foreign {carry:+.2f} pp/yr; currency return of the index basket in CZK {fxbasket:+.2f} %/yr")
m = rows[-1]["m"]; prev = sorted(iCZ)[-1]
print(f"Latest rates ({prev}): CZ 1m {iCZ[prev]*100:.2f} %, Euribor 1m {iEU[prev]*100:.2f} %, US 3m T-bill {iUS[prev]*100:.2f} %; "
      f"carry at w_usd 0.6 = {(iCZ[prev] - 0.6*iUS[prev] - 0.4*iEU[prev])*100:+.2f} pp; CZK minus EUR {(iCZ[prev]-iEU[prev])*100:+.2f} pp")
