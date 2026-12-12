"""Explicit cost of holding the benchmark (global equity UCITS ETF) at different homes.

Run 20261212T0900_DA-Trading212-As-Passive-Home. Python standard library only.

    python3 passive_home_costs.py > passive_home_costs.txt

Compares the final CZK value of a lump sum (and of a 12-month monthly plan) after holding
1, 3 and 10 years, at 7 % gross a year, for each set-up. Tax is ignored because it is the same
for all homes as long as the holding is a security (see README on fractions). Fund TER is the
same 0.14 % (VWCE) for all, except where noted, so only platform costs differ.

Parameters and where they come from (all read 2026-12-12 unless noted):
- EUR/CZK 24.47: CNB fixing used by reviewed run 20261210T1800 (own assumption that it is
  still about right).
- USD 2 minimum IBKR FX commission ~ 42 CZK: own assumption USD/CZK about 21 (not sourced).
- Trading 212: FX 0.15 % per conversion (help centre 360018909758); no commission
  (360008557377); bank-transfer deposits free (360007139838); pies use the primary currency
  and pay 0.15 % (11669719976093).
- Revolut Standard plan: ETF Investment Plan buys commission-free; sale EUR 1.00 per order
  outside the allowance (Standard allowance 0); FX limit EUR 1 000 a month, 1 % above it
  (RSEUAB ex-ante disclosures). "Basic FX fee" within the limit assumed 0 (not quantified in
  the sources: assumption).
- IBKR Ireland: recurring-investment buys of listed iShares ETFs commission-free for Czech
  residents (iShares no-fee page); sale Tiered min EUR 1.25 + Xetra fees, EUR 1.78 to 2.18
  all-in (unreviewed run 20261212T0600, #2); FX 0.2 bp, min USD 2 (same run, #6).
- XTB on a CZK account: 0 commission, 0.5 % FX per conversion (xtb.com/cz/ucet-a-poplatky).
- Portu Bronze (< 0.5 mil. CZK): 1.00 % a year of invested assets (price list from 1.9.2026);
  underlying fund TER not added (favours Portu).
- Fio e-Broker: Xetra EUR 3.95 per order up to EUR 1 400; FX about 2.93 % per conversion
  (reviewed run 20261210T0900, #13, #14).
- Half spread 0.01 % per side for all exchange-traded set-ups (BENCHMARK.md).
"""

EURCZK = 24.47
USD2_CZK = 42.0
G = 0.07
TER = 0.0014
HS = 0.0001  # half spread per side


def grow(v, years, extra_fee=0.0):
    return v * ((1 + G) * (1 - TER) * (1 - extra_fee)) ** years


def t212(s, years):
    v = s * (1 - 0.0015) * (1 - HS)
    v = grow(v, years)
    return v * (1 - HS) * (1 - 0.0015)


def revolut(s, years, staged=True):
    eur_limit_czk = 1000 * EURCZK
    def fx(x):
        if staged:
            return x
        excess = max(0.0, x - eur_limit_czk)
        return x - 0.01 * excess
    v = fx(s) * (1 - HS)
    v = grow(v, years)
    v = v * (1 - HS) - 1.00 * EURCZK
    return fx(v)


def ibkr(s, years, sell_eur=2.18):
    v = (s - USD2_CZK) * (1 - HS)
    v = grow(v, years)
    v = v * (1 - HS) - sell_eur * EURCZK
    return v - USD2_CZK


def xtb_czk(s, years):
    v = s * (1 - 0.005) * (1 - HS)
    v = grow(v, years)
    return v * (1 - HS) * (1 - 0.005)


def portu(s, years):
    return grow(s, years, extra_fee=0.01)


def fio(s, years):
    fx = 0.0293
    order = s * (1 - fx)
    fee_buy = 3.95 * EURCZK if order / EURCZK <= 1400 else (4.95 * EURCZK if order / EURCZK <= 3000 else max(0.0015 * order, 6.95 * EURCZK))
    v = (order - fee_buy) * (1 - HS)
    v = grow(v, years)
    fee_sell = 3.95 * EURCZK if v / EURCZK <= 1400 else (4.95 * EURCZK if v / EURCZK <= 3000 else max(0.0015 * v, 6.95 * EURCZK))
    return (v * (1 - HS) - fee_sell) * (1 - fx)


def frictionless(s, years):
    return grow(s, years)


HOMES = [
    ("Trading 212 (CZK account, AutoInvest or EUR wallet)", t212),
    ("Revolut Standard, ETF plan (FX within EUR 1 000/month)", revolut),
    ("Revolut Standard, ETF plan (one conversion, 1 % above limit)", lambda s, y: revolut(s, y, staged=False)),
    ("IBKR Ireland, recurring iShares buy (sale EUR 2.18)", ibkr),
    ("XTB, CZK account (0.5 % FX each way)", xtb_czk),
    ("Portu Bronze (1.00 % a year, fund TER not added)", portu),
    ("Fio e-Broker, Xetra (FX about 2.93 %)", fio),
]


def main():
    sizes = [2_000, 5_000, 50_000, 100_000]
    for years in (1, 3, 10):
        print(f"\n== Lump sum, {years} year(s), 7 % gross, TER 0.14 %: explicit platform cost as % of start (final value shortfall vs frictionless) ==")
        print(f"{'Set-up':62s}" + "".join(f"{s:>12,d}" for s in sizes))
        for name, fn in HOMES:
            row = []
            for s in sizes:
                ref = frictionless(s, years)
                cost = (ref - fn(s, years)) / s * 100
                row.append(f"{cost:11.2f}%")
            print(f"{name:62s}" + "".join(row))
    # Break-even sizes: one-off cost equal to Trading 212's 0.30 %
    print("\n== Size at which a fixed-cost home matches Trading 212 (1 year, own calc) ==")
    # (the unstaged Revolut row is not monotonic: cheaper only between about 7 600 and
    # about 30 000 CZK, dearer above, so it is left out of the bisection)
    for name, fn in (HOMES[1], HOMES[3]):
        lo, hi = 500.0, 1_000_000.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if fn(mid, 1) > t212(mid, 1):
                hi = mid
            else:
                lo = mid
        print(f"{name:62s} {hi:12,.0f} CZK")
    # Monthly plan: 12 equal contributions in year 1, then hold to year 10
    print("\n== Monthly plan: 12 contributions of size/12 in year 1, hold to year 10 (cost % of total contributed) ==")
    print(f"{'Set-up':62s}" + "".join(f"{s:>12,d}" for s in sizes))
    plans = [
        ("Trading 212 AutoInvest (0.15 % per contribution, 0.15 % at sale)", "t212"),
        ("Revolut ETF plan (free buys, EUR 1 sale)", "rev"),
        ("IBKR recurring (USD 2 FX per monthly conversion, EUR 2.18 sale)", "ibkr"),
        ("XTB investment plan, CZK account (0.5 % each way)", "xtb"),
    ]
    for name, kind in plans:
        row = []
        for s in sizes:
            c = s / 12
            ref = sum(frictionless(c, 10 - m / 12) for m in range(12))
            if kind == "t212":
                v = sum(grow(c * (1 - 0.0015) * (1 - HS), 10 - m / 12) for m in range(12))
                v = v * (1 - HS) * (1 - 0.0015)
            elif kind == "rev":
                v = sum(grow(c * (1 - HS), 10 - m / 12) for m in range(12))
                v = v * (1 - HS) - EURCZK
            elif kind == "ibkr":
                v = sum(grow(max(c - USD2_CZK, 0) * (1 - HS), 10 - m / 12) for m in range(12))
                v = v * (1 - HS) - 2.18 * EURCZK - USD2_CZK
            else:
                v = sum(grow(c * (1 - 0.005) * (1 - HS), 10 - m / 12) for m in range(12))
                v = v * (1 - HS) * (1 - 0.005)
            row.append(f"{(ref - v) / s * 100:11.2f}%")
        print(f"{name:62s}" + "".join(row))


if __name__ == "__main__":
    main()
