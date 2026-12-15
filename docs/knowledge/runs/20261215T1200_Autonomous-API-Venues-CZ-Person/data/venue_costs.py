"""Cost per round trip by venue, instrument family and account size (run 20261215T1200).
Inputs are the fee figures read on 2026-12-15 (see ../README.md Key findings and sources.md).
FX: CNB fixing 14 Dec 2026, EUR 24.510 CZK, USD 22.789 CZK. Index levels 15 Dec 2026 are
approximate (FSXE level 6075.15 from run 20261215T0300; DAX 25188 and SPY 697.43 from a public
quote feed, own lookup, low confidence) and only used for contract sizes."""
EUR, USD = 24.510, 22.789
ACCOUNTS = [2000, 5000, 50000, 100000]

print("1) Index futures, one Eurex Micro-EURO STOXX 50 (FSXE), EUR 1 per point, tick EUR 0.50")
fsxe_notional_eur = 6075.15 * 1.0
print(f"   notional {fsxe_notional_eur:.0f} EUR = {fsxe_notional_eur*EUR:,.0f} CZK")
venues = {
    "IBKR fixed (EUR 0.40/side, exch. incl.)": 2 * 0.40,
    "IBKR tiered (EUR 0.25 + 0.12 exch + 0.01 reg /side)": 2 * 0.38,
    "Saxo Classic (EUR 3/side + ~0.12 exch/side, exch. assumed as IBKR example)": 2 * (3.0 + 0.12),
}
for name, comm in venues.items():
    for ticks in (1, 2):
        rt = comm + ticks * 0.50
        print(f"   {name}: {ticks}-tick spread -> EUR {rt:.2f} per round trip = {rt/fsxe_notional_eur*1e4:.2f} bps")

print("\n2) Index options, contract size versus the account")
odxs = 25188 * 1.0
print(f"   Micro-DAX option (ODXS) EUR 1/point: underlying {odxs:,.0f} EUR = {odxs*EUR:,.0f} CZK")
spy = 697.43 * 100
print(f"   SPY option 100 shares: {spy:,.0f} USD = {spy*USD:,.0f} CZK")
for a in ACCOUNTS:
    print(f"   account {a:>7} CZK: ODXS cash-secured cover {a/(odxs*EUR):.2f}x, SPY {a/(spy*USD):.2f}x")

print("\n3) Spot crypto, one order of the whole account (one side), fee only (no spread)")
def ibkr_crypto(order_czk):
    usd = order_czk / USD
    fee = max(1.75, 0.0018 * usd)
    fee = min(fee, 0.01 * usd)            # minimum capped at 1 % of trade value
    return fee / usd
kraken = {"Kraken Pro tier 1 maker": 0.0040, "Kraken Pro tier 1 taker": 0.0080,
          "Kraken Pro tier 3 maker ($10K+ 30-day vol.)": 0.0022, "eToro flat (Bronze-Gold)": 0.01}
for a in ACCOUNTS:
    row = f"   {a:>7} CZK: IBKR/zerohash {ibkr_crypto(a)*100:.2f} %"
    for k, v in kraken.items():
        row += f" | {k} {v*100:.2f} %"
    print(row)
print(f"   IBKR minimum stops binding at {1.75/0.0018:.0f} USD = {1.75/0.0018*USD:,.0f} CZK per order")

print("\n4) Fixed monthly data cost at IBKR (non-professional, read 2026-12-15) as % of account a year")
data = {"Eurex Core L1": 0.0, "CME Real-Time L1": 1.55 * USD, "OPRA L1": 1.50 * USD}
for k, v in data.items():
    print("   " + k + ": " + ", ".join(f"{a}: {12*v/a*100:.2f} %" for a in ACCOUNTS))
print(f"   IBKR turns market data off below USD 500 equity = {500*USD:,.0f} CZK")
