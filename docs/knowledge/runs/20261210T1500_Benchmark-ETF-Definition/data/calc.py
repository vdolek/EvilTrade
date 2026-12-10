"""Own calculations for run 20261210T1500_Benchmark-ETF-Definition.
Inputs are copied from the sources named below (see ../README.md, Sources).
Run: python3 calc.py
"""
from math import prod

# [1] iShares Core MSCI World UCITS ETF (IE00B4L5Y983), calendar-year NAV total return (USD)
# and benchmark MSCI World Index (Net), product page read 2026-12-10.
years = list(range(2016, 2026))
fund = [7.7, 22.4, -8.6, 27.8, 15.9, 21.9, -18.0, 23.9, 18.7, 21.2]
bench = [7.5, 22.4, -8.7, 27.7, 15.9, 21.8, -18.1, 23.8, 18.7, 21.1]
print("IWDA calendar-year tracking difference (fund - index, pp):")
for y, f, b in zip(years, fund, bench):
    print(f"  {y}: {f - b:+.1f}")
gf = prod(1 + x / 100 for x in fund) ** (1 / len(fund)) - 1
gb = prod(1 + x / 100 for x in bench) ** (1 / len(bench)) - 1
print(f"  10y annualised fund {gf*100:.2f} %, index {gb*100:.2f} %, difference {(gf-gb)*100:+.2f} pp/yr "
      "(inputs rounded to 0.1 pp, so +-0.05 pp)")
print("  TER 0.20 %: fund return before TER exceeded the net index by about "
      f"{(gf-gb)*100+0.20:.2f} pp/yr (securities lending, withholding-tax advantage vs the Net index)")

# [2] Vanguard FTSE All-World UCITS ETF (USD) Acc (IE00BK5BQT80), factsheet 31 Oct 2026.
print("\nVWCE annualised fund vs benchmark (factsheet 31 Oct 2026):")
for label, f, b in [("1y", 12.29, 12.21), ("3y", 22.19, 22.19), ("5y", 10.10, 10.10),
                    ("since inception", 12.50, 12.51)]:
    print(f"  {label}: fund {f} %, index {b} %, difference {f-b:+.2f} pp/yr; OCF 0.14 %")

# [5] MSCI ACWI factsheet, net returns USD, annualised to 30 Nov 2026.
# [9] CNB fixing USD/CZK: 29.12.2000 37.813; 30.11.2016 25.455; 30.11.2026 22.404.
def to_czk(r_usd, fx_start, fx_end, years):
    fx = (fx_end / fx_start) ** (1 / years) - 1
    return (1 + r_usd) * (1 + fx) - 1, fx
yrs_since_2000 = 25 + 11 / 12  # 29 Dec 2000 to 30 Nov 2026
for label, r, f0, f1, n in [("ACWI 10y", 0.1195, 25.455, 22.404, 10),
                            ("ACWI since 29 Dec 2000", 0.0716, 37.813, 22.404, yrs_since_2000),
                            ("World 10y", 0.1242, 25.455, 22.404, 10),
                            ("World since 29 Dec 2000", 0.0724, 37.813, 22.404, yrs_since_2000)]:
    rc, fx = to_czk(r, f0, f1, n)
    print(f"\n{label}: USD {r*100:.2f} %/yr, USD/CZK change {fx*100:+.2f} %/yr, "
          f"approx. CZK return {rc*100:.2f} %/yr (unhedged, own calculation)")

# One-off holding costs of the benchmark at Trading 212 for each account size, EUR-listed fund
# bought with CZK converted once (0.15 % FX in, 0.15 % FX out, [3]); half spread 0.02 % from
# Xetra XLM 3.9 bps round trip for EUR 100k (2025 average, 20 most liquid equity ETFs, [6]).
print("\nBenchmark holding cost over N years at Trading 212 (FX 0.15 % in and out, half spread 0.02 %"
      " per side, TER 0.14 % or 0.20 %), as total % of start value, ignoring growth:")
for ter in (0.0014, 0.0020):
    for n in (1, 3, 5, 10):
        one_off = 2 * 0.0015 + 2 * 0.0002
        print(f"  TER {ter*100:.2f} %, {n:2d} y: one-off {one_off*100:.2f} % + TER {ter*n*100:.2f} % "
              f"= {(one_off + ter*n)*100:.2f} % ({(one_off/n + ter)*100:.3f} %/yr)")
