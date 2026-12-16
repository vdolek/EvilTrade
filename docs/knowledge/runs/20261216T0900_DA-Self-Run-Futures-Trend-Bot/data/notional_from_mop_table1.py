"""Own estimate of the gross notional (leverage) implied by the Moskowitz, Ooi and Pedersen
(2012) TSMOM factor: each position is sized to 40 % ex-ante volatility, positions are averaged
with equal weight (MOP 2012, s. 4.1). Gross notional per unit of equity = mean(40 % / sigma_s).
Input: Table 1 of MOP 2012 (annualised volatility 1965-2009), pasted as text (layout).
Usage: python3 -I notional_from_mop_table1.py table1.txt
"""
import re, sys
cls = None; rows = []
for line in open(sys.argv[1], encoding="utf8"):
    s = line.strip()
    for c in ("Commodity futures", "Equity index futures", "Bond futures", "Currency forwards"):
        if s.startswith(c):
            cls = c
    m = re.match(r"^(.+?)\s+([A-Z][a-z]{2}-\d\d)\s+(?:\x02 ?|-)?([\d.]+)%\s+([\d.]+)%", s)
    if m and cls:
        rows.append((cls, m.group(1).strip(), float(m.group(4)) / 100))
def show(sel, label):
    lev = [0.40 / v for _, _, v in sel]
    print(f"{label:34s} n={len(sel):2d}  mean sigma={sum(v for *_, v in sel)/len(sel):6.2%}  "
          f"gross notional mean(40%/sigma)={sum(lev)/len(lev):5.2f}x  min={min(lev):5.2f}x  max={max(lev):5.2f}x")
show(rows, "All instruments")
for c in ("Commodity futures", "Equity index futures", "Bond futures", "Currency forwards"):
    show([r for r in rows if r[0] == c], c)
show([r for r in rows if r[0] in ("Commodity futures", "Equity index futures")], "Equity + commodity only")
