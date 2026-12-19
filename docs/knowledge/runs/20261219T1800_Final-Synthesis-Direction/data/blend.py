"""Direction C blend: 80 % benchmark + 20 % momentum sleeve at 1 000 000 CZK, 10 years.
Inputs are rows of calc.txt (benchmark.py --project). The 200 000 CZK sleeve is approximated by
the 250 000 CZK rows (fee 0.41 % per side, conservative) scaled by 0.8. Own calculation."""
bench10_1m = 1933582            # calc.txt, 1 000 000 CZK, 10 y, bench final
rows250 = {7.0: 346497, 8.5: 391696, 10.5: 460203}  # calc.txt, 250 000 CZK, 10 y, active final
for g, v in rows250.items():
    total = 0.8 * bench10_1m + v * 200000 / 250000
    print(f"gross {g:4.1f} %: blend {total:,.0f} CZK vs benchmark {bench10_1m:,} CZK, diff {total - bench10_1m:,.0f} CZK "
          f"({(total / 1e6) ** 0.1 - 1:.2%} vs {(bench10_1m / 1e6) ** 0.1 - 1:.2%} a year)")
