"""Own calculation: would the 20 % drawdown-from-peak stop (PROTOCOL 4.6) have triggered for the
1x-scaled trend books, on total return = cash (French RF) + scaled TSMOM excess, gross of costs?
Monthly data, so intramonth drawdowns are understated. Same inputs as tsmom_vs_equity.py."""
import sys
import pandas as pd
sys.argv += []
exec(open("tsmom_vs_equity.py").read().split("def stats")[0])
for c in ["ALL_1x", "EQCM_1x", "EQ", "DEV_MKT"]:
    tr = (1 + d[c] + d["RF"]).cumprod()
    dd = tr / tr.cummax() - 1
    hits = dd[dd <= -0.20]
    first = hits.index[0] if len(hits) else None
    print(f"{c:8s} max DD (total return, monthly) {dd.min():7.1%}; first month at or below -20 %: {first}; "
          f"months at or below -20 %: {len(hits)}")
