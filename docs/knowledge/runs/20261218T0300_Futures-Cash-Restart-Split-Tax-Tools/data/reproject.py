"""Own calculation (type `own`): re-projection of three earlier futures designs with the new
tools (futures_account.FuturesCashModel, cz_tax.split_account_projection, benchmark.py).
Run from anywhere: python3 -I reproject.py

Dated inputs (sources in the run README): ESTR 2.443 % (ECB, 16 Dec 2026); IBKR EUR credit
2.058 % = BM - 0.5 % (IBKR Ireland, 18 Dec 2026), so BM - ESTR = 0.115 points; EURCZK 24.495,
EURUSD 1.0711 (ECB, 17 Dec 2026); FSXE 6008.30 points x EUR 1, overnight initial margin EUR 579.146
(runs 20261216T1800 / 20261217T1200). Futures costs as those runs: fee 0.00666 % + half spread
0.00416 % of notional per side (2.16 bps per round trip). Benchmark: VWCE, benchmark.py defaults,
no 100 000 CZK exemption (U-14), held 10 years (exempt).
Financing inside the future = ESTR + spread; spread 0 here (Q-149 is run 20261218T1200's question),
sensitivity 0.3 and 0.6 points for the held future.
"""
import sys
from pathlib import Path

T = Path(__file__).resolve().parents[3] / "tools"
sys.path.insert(0, str(T))
sys.path.insert(0, str(T / "backtest"))
import benchmark as bm  # noqa: E402
import cz_tax  # noqa: E402
import futures_account as fa  # noqa: E402

RF = fa.ESTR
SIZES = (250_000, 500_000, 1_000_000)
CONTRACT = fa.FSXE_POINTS * fa.EURCZK
SIDE = 0.0000666 + 0.0000416
P_FUT = bm.Params(fee_fixed=0, fee_pct=0.0000666, half_spread_pct=0.0000416,
                  small_sales_exemption=0, active_small_sales_exemption=0)
BH10 = {a: bm.buy_and_hold(a, 10, P_FUT)["final"] for a in SIZES}


def act(acc, gross, trips, pf, years=10):
    return bm.active(acc, years, gross, trips, P_FUT, pf)["final"]


def cash(mode, buffer=0.10, margin_rate=fa.FSXE_INITIAL_MARGIN / fa.FSXE_POINTS):
    return fa.FuturesCashModel(mode, buffer=buffer, margin_rate=margin_rate)


print(f"FSXE contract {CONTRACT:,.0f} CZK; ESTR {RF:.3%}; IBKR BM - ESTR {fa.IBKR_EUR_BM - RF:.3%}")
print(f"Benchmark 10y final (7 %): " + ", ".join(f"{a:,}: {BH10[a]:,.0f}" for a in SIZES))

# ------------------------------------------------------------------------------------------
print("\n## A. Held index future at <= 1x, whole FSXE contracts (run 20261216T1800, first candidate)")
print("   old = run 20261216T1800 size_projection.txt (financing BM 2.574 %, B: 90 % idle in an MMF ETF)")
OLD_A = {250_000: ((0.0261, 309_170), (0.0483, 371_314)), 500_000: ((0.0414, 700_236), (0.0614, 823_925)),
         1_000_000: ((0.0460, 1_453_478), (0.0614, 1_647_850))}
print("  account  exp   old A gross/10y      old B gross/10y      | new ibkr   new split10  new split20 | split10 +0.3 / +0.6 spread | 10y finals ibkr / split10 / split20 | bench")
for acc in SIZES:
    exp = fa.whole_contract_exposure(acc, 1.0, CONTRACT)
    g = {}
    for k, cm, s in (("ibkr", cash("ibkr"), 0), ("s10", cash("split", 0.10), 0), ("s20", cash("split", 0.20), 0),
                     ("s10_03", cash("split", 0.10), 0.003), ("s10_06", cash("split", 0.10), 0.006)):
        g[k] = fa.futures_gross_return(acc, 0.07, exp, RF, cm, s)
    fin = {k: act(acc, g[k], 4, exp) for k in ("ibkr", "s10", "s20")}
    (oa, oaf), (ob, obf) = OLD_A[acc]
    print(f"  {acc:>9,} {exp:.3f} {oa:6.2%} {oaf:>10,} {ob:6.2%} {obf:>10,}  | {g['ibkr']:6.2%}   {g['s10']:6.2%}      {g['s20']:6.2%}"
          f"      | {g['s10_03']:6.2%} / {g['s10_06']:6.2%}       | {fin['ibkr']:>10,.0f} / {fin['s10']:>10,.0f} / {fin['s20']:>10,.0f} | {BH10[acc]:,.0f}")

# ------------------------------------------------------------------------------------------
print("\n## B. Diversified trend book at 1x notional (run 20261216T0900; excess over financing 0 / 1.3 / 4.3 %)")
print("   old = run 20261216T1800 re-projection (A: IBKR cash; B: 90 % idle at BM - TER = 2.47 %)")
OLD_B = {250_000: (274_273, 330_151), 500_000: (559_120, 660_302), 1_000_000: (1_161_446, 1_320_605)}
print("  account  margin  cash ibkr / split10 / split20 | gross base ibkr / split10 | 10y finals p/b/o ibkr | 10y p/b/o split10 | old base A / B | bench")
for acc in SIZES:
    for mr in (0.096, 0.05):
        cy = {k: cash(m, b, mr).yearly_yield(acc, 1.0, RF) for k, m, b in
              (("ibkr", "ibkr", 0.1), ("s10", "split", 0.10), ("s20", "split", 0.20))}
        fi = [act(acc, x + cy["ibkr"], 8, 1.0) for x in (0.0, 0.013, 0.043)]
        fs = [act(acc, x + cy["s10"], 8, 1.0) for x in (0.0, 0.013, 0.043)]
        print(f"  {acc:>9,}  {mr:4.1%}   {cy['ibkr']:6.2%} / {cy['s10']:6.2%} / {cy['s20']:6.2%}   | {0.013 + cy['ibkr']:6.2%} / {0.013 + cy['s10']:6.2%}"
              f"     | {' / '.join(f'{x:,.0f}' for x in fi)} | {' / '.join(f'{x:,.0f}' for x in fs)} | {OLD_B[acc][0]:,} / {OLD_B[acc][1]:,} | {BH10[acc]:,.0f}")

# ------------------------------------------------------------------------------------------
print("\n## C. Equity 1x + trend overlay at 2x notional (L4b, run 20261217T0600)")
print("   old: gross 6.2 / 7.4 / 8.4 % taxed in full every year as futures, 4 round trips on the account")
OV = (0.0, 0.004, 0.014)   # overlay excess over financing (share of equity): 2016-26 ~0, base with stop + restart, hold-out
for acc in SIZES:
    old = [act(acc, g, 4, 1.0) for g in (0.062, 0.074, 0.084)]
    print(f"  {acc:>9,} old 10y finals p/b/o: {' / '.join(f'{x:,.0f}' for x in old)}  bench {BH10[acc]:,.0f}")
nav_eur = {a: a / fa.EURCZK for a in SIZES}
mr = fa.FSXE_INITIAL_MARGIN / fa.FSXE_POINTS
print("  Split account: ETF share e, futures part c = 1 - e holds margin + buffer for (c + 2) notional")
print("  account  buffer  e      c      cash yield(c) | 10y finals p/b/o split tax | same economics, all taxed yearly | ETF tax saved (base) | bench")
for acc in SIZES:
    for buf in (0.05, 0.10, 0.20):
        c = 2 * (mr + buf) / (1 - (mr + buf))
        e = 1 - c
        notional_eur = (c + 2) * nav_eur[acc]
        im = mr * notional_eur
        cash_eur = c * nav_eur[acc]
        intr = fa.IBKRInterest().yearly_amount(cash_eur - im, nav_eur[acc], RF + fa.IBKR_EUR_BM - RF)
        cy = intr / cash_eur  # share of the futures part
        fcost = 4 * 2 * SIDE * (c + 2)
        res, allf = [], []
        for ov in OV:
            r = cz_tax.split_account_projection(acc, 10, 0.07, e, c, RF, cy, overlay_excess=ov,
                                                futures_cost=fcost)
            res.append(r)
            # identical economics, but the ETF leg taxed like futures (every year, as run 0600's model)
            g_all = e * (0.07 * (1 - 0.0014)) + c * (0.07 - RF) + ov + c * cy
            allf.append(act(acc, g_all, 4, c + 2))   # costs = 4 round trips on (c + 2) notional = fcost
        saved = res[1]["final"] - allf[1]
        print(f"  {acc:>9,}  {buf:4.0%}  {e:5.3f}  {c:5.3f}  {cy:6.2%}     | {' / '.join(f'{r['final']:,.0f}' for r in res)} | "
              f"{' / '.join(f'{x:,.0f}' for x in allf)} | {saved:,.0f} | {BH10[acc]:,.0f}")

print("\n  Break-even overlay excess (share of equity a year) for the split account to match the benchmark after 10 years:")
for acc in SIZES:
    for buf in (0.10,):
        c = 2 * (mr + buf) / (1 - (mr + buf)); e = 1 - c
        notional_eur = (c + 2) * nav_eur[acc]; im = mr * notional_eur; cash_eur = c * nav_eur[acc]
        cy = fa.IBKRInterest().yearly_amount(cash_eur - im, nav_eur[acc], fa.IBKR_EUR_BM) / cash_eur
        fcost = 4 * 2 * SIDE * (c + 2)
        lo, hi = -0.05, 0.10
        for _ in range(60):
            mid = (lo + hi) / 2
            f = cz_tax.split_account_projection(acc, 10, 0.07, e, c, RF, cy, overlay_excess=mid, futures_cost=fcost)["final"]
            lo, hi = (mid, hi) if f < BH10[acc] else (lo, mid)
        print(f"  {acc:>9,} buffer 10 %: {hi:+.2%} a year (overlay at 2x notional; before this run's split-tax model the all-futures model needed gross 7.4 % -> see grid)")
