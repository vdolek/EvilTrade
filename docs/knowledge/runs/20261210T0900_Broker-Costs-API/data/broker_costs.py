#!/usr/bin/env python3
"""All-in explicit cost per order and per year for brokers open to a Czech natural person.

Run 20261210T0900_Broker-Costs-API. Python standard library only.
    python3 docs/knowledge/runs/20261210T0900_Broker-Costs-API/data/broker_costs.py

Every fee below is taken from the official price list cited in the run README (source number
in brackets), checked 2026-12-10. What is NOT included: bid-ask spread and market impact
(Q-015), exchange/clearing pass-through fees of IBKR Tiered, IBKR Fixed regulatory fees,
market-data subscriptions, Degiro's 2.50 EUR/year per foreign exchange connection fee, taxes
(FTT, stamp duty). Spread is added only in the break-even part, at the BENCHMARK.md placeholder.

Two FX regimes:
  A "CZK account": every trade in EUR/USD is converted from CZK at the broker's per-trade FX
    charge (buy and sell side each).
  B "Convert once": the CZK deposit is converted once into EUR/USD at the broker's conversion
    charge and trades settle in that currency; FX cost only on deposit and withdrawal.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "tools")))
import benchmark as bm  # noqa: E402

EURCZK = 24.450   # CNB fixing 09.12.2026 #236 [23]
USDCZK = 22.460   # CNB fixing 09.12.2026 #236 [23]
US_SHARE_PRICE = 100.0  # USD, assumption for per-share commissions
SIZES = bm.ACCOUNT_SIZES_CZK


# ---- commission per order, in CZK, for an order of value v_czk -------------------------
def etf_xetra(broker, v):
    e = v / EURCZK
    if broker == "IBKR Fixed":            # [1] Germany, Fixed SmartRouting 0.05%, min EUR 3
        c = max(3.0, 0.0005 * e)
    elif broker == "IBKR Tiered*":        # [1] Germany, Tiered 0.05%, min 1.25, max 29 + 3rd-party fees (excluded)
        c = min(max(1.25, 0.0005 * e), 29.0)
    elif broker == "Lynx (Tradegate)":    # [4] EUR 1 + 0.15%, max EUR 99
        c = min(1.0 + 0.0015 * e, 99.0)
    elif broker == "Degiro (ETF other)":  # [13] ETF other exchanges EUR 2 + handling EUR 1
        c = 3.0
    elif broker == "Degiro (ETF Selection)":  # [13] EUR 0 + handling EUR 1 (fair-use policy applies)
        c = 1.0
    elif broker == "Fio e-Broker":        # [15] Xetra: <=1400 EUR 3.95; <=3000 4.95; >3000 0.15% min 6.95
        c = 3.95 if e <= 1400 else 4.95 if e <= 3000 else max(6.95, 0.0015 * e)
    elif broker in ("XTB", "Trading 212"):  # [5] 0% up to EUR 100k monthly turnover; [7] free
        c = 0.0
    else:
        raise KeyError(broker)
    return c * EURCZK


def us_share(broker, v):
    u = v / USDCZK
    sh = u / US_SHARE_PRICE
    if broker == "IBKR Fixed":            # [1] USD 0.005/share, min 1.00, max 1% of value
        c = min(max(1.0, 0.005 * sh), 0.01 * u)
        return c * USDCZK
    if broker == "IBKR Tiered*":          # [1] USD 0.0035/share, min 0.35, max 1% (+ exchange fees, excluded)
        c = min(max(0.35, 0.0035 * sh), 0.01 * u)
        return c * USDCZK
    if broker == "Lynx (Tradegate)":      # [4] US shares USD 0.01/share, min 5, max 2%
        c = min(max(5.0, 0.01 * sh), 0.02 * u)
        return c * USDCZK
    if broker.startswith("Degiro"):       # [13] NASDAQ/NYSE EUR 1 + handling EUR 1
        return 2.0 * EURCZK
    if broker == "Fio e-Broker":          # [15] USA: up to 100 shares USD 7.95
        return (7.95 if sh <= 100 else 9.95) * USDCZK
    if broker in ("XTB", "Trading 212"):
        return 0.0
    raise KeyError(broker)


# ---- FX: (per-trade charge in regime A, one-off conversion charge in regime B) ----------
FX = {
    "IBKR Fixed": (0.0003, 0.0003),     # [2] auto conversion +-0.03%; manual 0.2 bp min USD 2
    "IBKR Tiered*": (0.0003, 0.0003),
    "Lynx (Tradegate)": (None, None),   # not found in this run
    "Degiro (ETF other)": (0.0025, 0.0025),   # [13] AutoFX 0.25%; manual EUR 10 + 0.25%
    "Degiro (ETF Selection)": (0.0025, 0.0025),
    "Fio e-Broker": (0.0298, 0.0298),   # [16] EUR sell rate 25.18055 vs CNB 24.450 = +2.98%
    "XTB": (0.005, 0.005),              # [5] 0.5% per conversion (0.8% weekends)
    "Trading 212": (0.0015, 0.0015),    # [8] 0.15%
}
BROKERS = list(FX)


def side_cost(broker, v, market, regime):
    comm = etf_xetra(broker, v) if market == "etf" else us_share(broker, v)
    fx_a, _ = FX[broker]
    fx = (fx_a or 0.0) * v if regime == "A" else 0.0
    return comm + fx


def main():
    out = []
    for market, label in (("etf", "UCITS ETF on Xetra/Tradegate (EUR)"),
                          ("us", "US share at USD %.0f (NASDAQ/NYSE)" % US_SHARE_PRICE)):
        for regime in ("A", "B"):
            out.append("\n## One order (one side), %s, regime %s: cost as %% of order" % (label, regime))
            out.append("%-24s" % "broker" + "".join("%12s" % ("%d CZK" % s) for s in SIZES))
            for b in BROKERS:
                row = "%-24s" % b
                for s in SIZES:
                    row += "%11.2f%%" % (100 * side_cost(b, s, market, regime) / s)
                out.append(row)

    out.append("\n## Explicit cost drag per year (commission + FX), ETF, whole account per round trip")
    for regime in ("A", "B"):
        out.append("\nRegime %s" % regime)
        out.append("%-24s %6s" % ("broker", "trips") + "".join("%12s" % ("%d CZK" % s) for s in SIZES))
        for b in BROKERS:
            for n in (12, 50, 250):
                row = "%-24s %6d" % (b, n)
                for s in SIZES:
                    row += "%11.1f%%" % (100 * 2 * n * side_cost(b, s, "etf", regime) / s)
                out.append(row)

    # Break-even with tools/benchmark.py. Benchmark is held at the same broker.
    out.append("\n## Break-even gross return per year vs benchmark (tools/benchmark.py, 1 year)")
    out.append("Parameters: benchmark gross 7%, TER 0.2%, half spread 0.05%, tax 15%, "
               "time test 3 y, exemption 100 000 CZK (all BENCHMARK.md placeholders); "
               "fee_fixed=0 and fee_pct=effective side cost of this broker at this size "
               "(regime B: commission only, deposit/withdrawal FX via fx_pct).")
    out.append("%-24s %6s" % ("broker", "trips") + "".join("%12s" % ("%d CZK" % s) for s in SIZES))
    for b in ("IBKR Fixed", "IBKR Tiered*", "Degiro (ETF Selection)", "Fio e-Broker", "XTB",
              "Trading 212"):
        fx_b = FX[b][1] or 0.0
        for n in (12, 50, 250):
            row = "%-24s %6d" % (b, n)
            for s in SIZES:
                pct = side_cost(b, s, "etf", "B") / s
                p = bm.Params(fee_fixed=0.0, fee_pct=pct, fx_pct=fx_b, trade_fx_pct=0.0)
                be = bm.break_even_gross_return(s, 1, n, p)
                row += "%11.1f%%" % (100 * be)
            out.append(row)
    out.append("\n* IBKR Tiered excludes exchange/clearing pass-through fees, so it is a lower bound.")
    print("\n".join(out))


if __name__ == "__main__":
    main()
