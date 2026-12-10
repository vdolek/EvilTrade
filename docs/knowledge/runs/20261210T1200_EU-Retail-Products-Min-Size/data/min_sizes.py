"""Minimum position sizes of EU-retail products against the standard account sizes.

Own calculation (PROTOCOL 4.3 evidence type `own`). Inputs and their sources:
- FX: CNB fixing of 9 Dec 2026 (daily.txt, #236): EUR 24.450 CZK, USD 22.460 CZK.  [src 11]
- Micro-DAX future (FDXS): EUR 1 per index point; Dec 2026 daily settlement 26,029.00
  (Eurex page, 15-min delayed snapshot read 10 Dec 2026 about 11:05 CET).          [src 6]
- Micro-DAX option (ODXS): EUR 1 per index point; Dec 2026 (18/12/2026) call quotes,
  same snapshot: strike 25,850 bid 223.50 / ask 228.00; strike 26,200 bid 89.00 / ask 92.50. [src 7]
- CFD initial margin per CNB measure, Annex I: 3.33 % major FX, 5 % major indices and gold,
  10 % other indices and commodities, 20 % shares, 50 % crypto.                   [src 3]
- E-nano S&P 500 future: one tenth of the Micro E-mini (CME press release, src 9). The Micro
  E-mini multiplier (USD 5) and the S&P 500 level are ASSUMPTIONS, not verified in this run
  (CME site not reachable); the S&P 500 level is varied 6 000 to 7 000.
- Fractional shares / ETFs: Trading 212 has no stated minimum value; quantity precision depends
  on price (src 10). Kraken "Buy Crypto" minimum 1 EUR/USD (src 12).
"""
EUR, USD = 24.450, 22.460
ACCOUNTS = [2_000, 5_000, 50_000, 100_000]

rows = []
def add(name, notional_czk, cash_needed_czk, note):
    rows.append((name, notional_czk, cash_needed_czk, note))

add("Fractional UCITS ETF / share (Trading 212)", 1 * EUR, 1 * EUR, "about EUR 1; no leverage")
add("Crypto spot, Kraken Buy Crypto", 1 * EUR, 1 * EUR, "minimum 1 EUR; no leverage")
fdxs = 26_029.00 * 1 * EUR
add("Micro-DAX future FDXS, 1 contract", fdxs, None, "margin not verified in this run")
for strike, bid, ask in [(25_850, 223.50, 228.00), (26_200, 89.00, 92.50)]:
    add(f"Micro-DAX call {strike} Dec-26, buy 1", ask * EUR, ask * EUR,
        f"premium at ask; bid-ask = {100*(ask-bid)/((ask+bid)/2):.1f} % of mid")
for spx in (6_000, 7_000):
    n = spx * 5 / 10 * USD
    add(f"E-nano S&P 500 future (assumed index {spx})", n, None, "assumptions, see docstring")

print("FX: EUR %.3f, USD %.3f CZK (CNB 9 Dec 2026)\n" % (EUR, USD))
print(f"{'Product':48s} {'notional CZK':>13s} {'cash CZK':>10s}  " + "  ".join(f"x/{a//1000}k" for a in ACCOUNTS))
for name, n, c, note in rows:
    lev = "  ".join(f"{n/a:6.2f}" for a in ACCOUNTS)
    print(f"{name:48s} {n:13,.0f} {('%10s' % f'{c:,.0f}') if c else '         -'}  {lev}   {note}")
print("\nColumns x/2k ... x/100k: notional of ONE minimum unit divided by the account size "
      "(1.00 = whole account unleveraged; >1 = leverage needed for a single unit).")

print("\nCFD: notional that a given cash margin opens (max leverage under CNB Annex I)")
for label, m in [("major FX 3.33 %", .0333), ("major index / gold 5 %", .05),
                 ("other index / commodity 10 %", .10), ("single share 20 %", .20), ("crypto 50 %", .50)]:
    print(f"  {label:30s} 2 000 CZK margin opens {2000/m:9,.0f} CZK notional (x{1/m:.0f}); "
          f"close-out when equity < {0.5*2000:,.0f} CZK of that margin")
