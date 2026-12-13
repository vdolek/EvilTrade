"""Low-risk sleeve for a CZK investor: CZK cash (Eurostat CZ 1m) vs EUR money market (1m Euribor, held in CZK),
alone and in a 70/30 mix with the unhedged index (monthly rebalanced, no costs, no tax). Own calculation."""
import sys, runpy, io, contextlib, math, statistics as st
sys.argv = ["hedge.py", sys.argv[1], "0.6"]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("hedge.py")
rows, iEU, iCZ = g["rows"], g["iEU"], g["iCZ"]
prev = {}
ms = [r["m"] for r in rows]
for r, a in zip(rows, [None] + ms[:-1]):
    pass
def series(sub):
    out = []
    keys = sorted(iEU)
    for r in sub:
        # rate known at start of month = previous month key
        k = max(x for x in keys if x < r["m"])
        eur_mm = (1 + iEU[k] / 12 - 0.0010 / 12) * (1 + r["fx_e"]) - 1   # Amundi EUR Overnight Return OCF 0.10 %
        czk_c = r["cash"]
        out.append((r["unh"], czk_c, eur_mm))
    return out
def st_(v):
    w = 1; pk = 1; dd = 0
    for x in v: w *= 1 + x; pk = max(pk, w); dd = max(dd, 1 - w / pk)
    return (w ** (12 / len(v)) - 1) * 100, st.pstdev(v) * math.sqrt(12) * 100, dd * 100
for a, label in [("200101", "Full sample"), ("200907", "After mid-2009"), ("201612", "Last 10 years")]:
    s = series([r for r in rows if r["m"] >= a])
    eq, cz, eu = zip(*s)
    print(f"\n{label} ({len(s)} months)          CAGR    vol   maxDD")
    for name, v in [("CZK cash (CZ 1m rate)", cz), ("EUR money market in CZK", eu),
                    ("70/30 equity + CZK cash", [0.7*e + 0.3*c for e, c in zip(eq, cz)]),
                    ("70/30 equity + EUR MMF", [0.7*e + 0.3*x for e, x in zip(eq, eu)]),
                    ("100 % equity unhedged", eq)]:
        c, v_, d = st_(list(v)); print(f"  {name:28s} {c:6.2f} {v_:6.2f} {d:6.2f}")
    print(f"  corr(equity, EUR MMF in CZK) = {st.correlation(eq, eu):+.2f}")
