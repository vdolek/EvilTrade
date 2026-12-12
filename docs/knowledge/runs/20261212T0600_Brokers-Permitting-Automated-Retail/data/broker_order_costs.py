#!/usr/bin/env python3
"""One-way explicit cost of a UCITS ETF order (EUR-traded, Xetra or German venue) at brokers
whose terms permit automated API trading. Run 20261212T0600. Standard library only.
Fees as read on 2026-12-12 (see ../README.md, Key findings). Spread is excluded here
(Xetra VWCE about 1 to 2 bps per side, run 20261211T1500) and added in the benchmark grid.
EUR/CZK 24.470 = CNB fixing of 10 Dec 2026 as used in reviewed run 20261210T1800 (CNB site not
reachable from this container on 2026-12-12)."""
EURCZK = 24.470
SIZES = [2000, 5000, 50000, 100000]

def ibkr_tiered(v, exch_min=0.50, exch_pct=0.00004):
    comm = min(max(1.25, 0.0005 * v), 29.0)
    exch = max(exch_min, exch_pct * v)          # Xetra ETF, standard order (retail 0.0040 % min 0.50; non-retail 0.0072 % min 0.90)
    clear = min(0.02 + 0.000008 * v, 4.02)      # fixed EUR 0.02 + variable 0.0008 %
    reg = 0.01
    return comm + exch + clear + reg

def ibkr_tiered_hi(v):
    return ibkr_tiered(v, exch_min=0.90, exch_pct=0.000072)

def ibkr_fixed(v):
    return max(3.00, 0.0005 * v)                # third-party fees included in Fixed

def lynx_gettex(v):
    return min(1.00 + 0.0015 * v, 99.0)         # Gettex/Tradegate "1,00 EUR + 0,15 %", max 99 EUR (Tradegate adds third-party fees)

def saxo_classic(v):
    return max(3.00, 0.0008 * v)                # Xetra Classic 0.08 % min 3 EUR

def freedom24_smart(v, price=None):
    # 0.02 EUR per share + 2 EUR per order. Per-share part depends on unit price (not verified);
    # shown as the 2 EUR floor only (lower bound).
    return 2.00

def etoro(v):
    return 0.0                                   # zero commission on ETFs; 1 % CZK conversion on deposit (USD account)

def t212(v):
    return 0.0                                   # reference only: terms forbid algorithmic trading

BROKERS = [
    ("Trading 212 (reference, automation forbidden)", t212, 0.15),
    ("IBKR Tiered, retail exchange fee (low)", ibkr_tiered, 0.03),
    ("IBKR Tiered, standard exchange fee (high)", ibkr_tiered_hi, 0.03),
    ("IBKR Fixed", ibkr_fixed, 0.03),
    ("Lynx (IBKR), gettex/Tradegate", lynx_gettex, None),
    ("Saxo Classic, Xetra", saxo_classic, 0.25),
    ("Freedom24 Smart (lower bound)", freedom24_smart, None),
    ("eToro (commission only)", etoro, None),
]

def main():
    print("One-way explicit commission+exchange cost, % of order (account already in EUR)")
    print(f"{'Broker':48s}" + "".join(f"{s:>10,d}" for s in SIZES) + "   per-trade FX if CZK account")
    for name, f, fx in BROKERS:
        row = []
        for s in SIZES:
            v = s / EURCZK
            row.append(100 * f(v) / v)
        fxs = "n/a (not verified)" if fx is None else f"+{fx:.2f} %"
        print(f"{name:48s}" + "".join(f"{x:9.2f}%" for x in row) + "   " + fxs)
    print()
    print("Fixed EUR per order (for --fee-fixed in benchmark.py, CZK):")
    for name, f, fx in BROKERS[1:4]:
        v = 2000 / EURCZK
        print(f"  {name}: {f(v):.2f} EUR = {f(v)*EURCZK:.2f} CZK at 2 000 CZK order")
    print()
    print("Saxo custody 0.15 % p.a. + 25 % Danish VAT = 0.1875 % p.a. of holdings (waived with securities lending)")
    print("Lynx FX conversion: 0.005 %, minimum 125 CZK (or 5 EUR) per conversion")
    for s in SIZES:
        print(f"  conversion of {s:>7,d} CZK: {max(125, 0.00005*s)/s*100:.2f} %")
    print("IBKR manual FX: 0.20 bp, minimum USD 2 per order; auto-conversion about 0.03 %")
    print("eToro CZK deposit by bank transfer to USD account: 1 % (fee table); CZK has no local account")

if __name__ == "__main__":
    main()
