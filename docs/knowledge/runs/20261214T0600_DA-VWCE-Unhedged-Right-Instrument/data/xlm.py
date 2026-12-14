# Run 20261214T0600: Xetra Liquidity Measure and AuM per all-world ETF from Deutsche Boerse "ETF & ETP Statistic" monthly xlsx files (Jan-Oct 2026).
# Usage: python3 -I xlm.py <dir>/2026*-ETF-ETP-Statistic.xlsx   (files from https://www.cashmarket.deutsche-boerse.com/cash-en/Data-Tech/statistics/etf-etp-statistics)
import sys, openpyxl, statistics
want = {("IE00BK5BQT80","VWCE"):"Vanguard FTSE All-World Acc (VWCE)",("IE00B3RBWM25","VGWL"):"Vanguard FTSE All-World Dist (VGWL)",
 ("IE0003XJA0J9","WEBN"):"Amundi Prime All Country World Acc (WEBN)",("IE0009HF1MK9","WEBG"):"Amundi Prime All Country World Dist (WEBG)",
 ("IE00B3YLTY66","SPYI"):"SPDR MSCI ACWI IMI Acc (SPYI)",("IE00B6R52259","IUSQ"):"iShares MSCI ACWI Acc (IUSQ)",
 ("IE00BGHQ0G80","XMAW"):"Xtrackers MSCI AC World Screened 1C (XMAW)",("IE000716YHJ7","FWIA"):"Invesco FTSE All-World Acc (FWIA)",
 ("IE00B4L5Y983","EUNL"):"iShares Core MSCI World (EUNL)",("IE00B44Z5B48","SPYY"):"SPDR MSCI ACWI Acc (SPYY)"}
res={k:[] for k in want}
for fn in sorted(sys.argv[1:]):
    wb=openpyxl.load_workbook(fn,read_only=True,data_only=True); ws=wb["Exchange Traded Funds"]
    hdr=None
    for row in ws.iter_rows(values_only=True):
        cells=list(row)
        if hdr is None:
            if "ISIN" in [str(c) for c in cells]: hdr=[str(c) for c in cells]
            continue
        s=[str(c) for c in cells]
        try: i=s.index("ISIN")
        except: pass
        for (isin,tk) in want:
            if isin in s and tk in s:
                vals=[c for c in cells if c is not None]
                res[(isin,tk)].append((fn[:8], vals[-3], vals[-2], vals[-1]))
print("month-by-month: (file, Xetra order-book turnover EUR m, AuM EUR m, XLM bps per round trip at EUR 100k)")
for k,v in res.items():
    if not v: print(want[k], "not found"); continue
    xl=[float(x[3]) for x in v if x[3] not in (None,"")]
    print(f"\n{want[k]}  ISIN {k[0]}")
    for x in v: print("  ",x[0], f"turnover {float(x[1]):.1f}", f"AuM {float(x[2]):.0f}", f"XLM {float(x[3]):.2f}")
    print(f"   mean XLM {statistics.mean(xl):.2f}  min {min(xl):.2f}  max {max(xl):.2f}  n={len(xl)}")
