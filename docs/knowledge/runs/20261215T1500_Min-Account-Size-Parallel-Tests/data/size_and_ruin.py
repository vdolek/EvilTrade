"""Own calculations for run 20261215T1500 (standard library only, fixed seeds).

Part 1: contract exposure versus account size (leverage of one contract).
Part 2: probability that one contract held for a year takes the account below 50 % / to zero
        (daily Student-t returns, df 4, scaled to the yearly volatility; drift 0).
Part 3: futures cost drag per year at 12 round trips including market data.
Part 4: statistics of small and parallel tests: minimum track record length (Bailey and
        Lopez de Prado 2012, normal returns), expected maximum Sharpe of K zero-skill
        strategies (Bailey and Lopez de Prado 2014, eq. 1 approximation), family-wise false
        positive rate, and fills needed to measure the mean cost per fill.
Inputs and their sources are listed in README Key findings and data/sources.md.
"""
import math, random, statistics
from statistics import NormalDist

EURCZK, USDCZK = 24.490, 22.815           # CNB fixing 15.12.2026 [S6]
ACCOUNTS = [2000, 5000, 11408, 20000, 50000, 100000]
# notional per contract: FSXE level 6075 (unreviewed run 20261215T1200, Dec 2026);
# CME levels 24 Aug 2026 (CQG news [S8]); multipliers from [S7], [S8]
CONTRACTS = {
    "FSXE Micro-EURO STOXX 50 (EUR 1 x 6075)": 6075 * 1 * EURCZK,
    "NES E-nano S&P 500 (USD 0.50 x 7652.86)": 0.5 * 7652.86 * USDCZK,
    "N2K E-nano Russell 2000 (USD 0.50 x 2995.08)": 0.5 * 2995.08 * USDCZK,
    "NDOW E-nano Dow (USD 0.05 x 53417.10)": 0.05 * 53417.10 * USDCZK,
    "MES Micro E-mini S&P 500 (USD 5 x 7652.86)": 5 * 7652.86 * USDCZK,
}
print("Part 1: notional of one contract and leverage (notional / account)")
for name, n in CONTRACTS.items():
    lev = "  ".join(f"{a}: {n/a:5.1f}x" for a in ACCOUNTS)
    print(f"  {name}: {n:,.0f} CZK | {lev}")

def ruin_prob(lev, vol, days=252, paths=20000, seed=1, df=4):
    rng = random.Random(seed)
    sd_t = math.sqrt(df / (df - 2))
    dvol = vol / math.sqrt(252)
    hit50 = hit0 = 0
    for _ in range(paths):
        s = 1.0; eq = 1.0; h50 = False
        for _ in range(days):
            z = rng.gauss(0, 1); c = sum(rng.gauss(0, 1) ** 2 for _ in range(df))
            r = dvol * (z / math.sqrt(c / df)) / sd_t
            s_new = s * (1 + r)
            eq += lev * (s_new - s)    # one fixed contract: P&L = notional0 * index change
            s = s_new
            if eq <= 0.5: h50 = True
            if eq <= 0:
                hit0 += 1; break
        hit50 += h50
    return hit50 / paths, hit0 / paths

print("\nPart 2: one contract held a year, P(equity falls below 50 %) / P(equity reaches 0)")
print("  (Student-t df 4 daily, drift 0; ruin ignores margin calls, which come earlier)")
for vol in (0.18, 0.25):
    for lev in (0.5, 1.0, 1.5, 2.0, 3.0, 7.0, 17.0):
        p50, p0 = ruin_prob(lev, vol, paths=4000, seed=int(lev * 10 + vol * 100))
        print(f"  vol {vol:.0%} leverage {lev:4.1f}x: below 50 % {p50:6.1%}  to zero {p0:6.1%}")

print("\nPart 3: futures cost drag a year, 12 round trips of one contract")
fsxe_rt = 1.30 * EURCZK      # IBKR fixed EUR 0.40/side + 1-tick spread EUR 0.50 (unreviewed run 1200)
nano_rt = (2 * (0.25 + 0.0) + 1 * 0.25 * 0.5) * USDCZK  # USD 0.25/side commission (exchange fee not verified) + 1 tick 0.25 pt x 0.5
data_cme = 1.55 * 12 * USDCZK
for a in ACCOUNTS:
    f = (12 * fsxe_rt) / a
    n = (12 * nano_rt + data_cme) / a
    print(f"  {a:>6} CZK: FSXE {f:6.2%} (Eurex data free) | E-nano {n:6.2%} (incl. CME L1 USD 1.55/month; exchange fees not included)")
print(f"  FSXE round trip {fsxe_rt:.1f} CZK; E-nano round trip >= {nano_rt:.1f} CZK; CME data {data_cme:.0f} CZK/yr")

print("\nPart 4a: minimum track record length (years) for P(true SR > 0) = 95 %, normal IID")
z = NormalDist().inv_cdf(0.95)
for sr in (0.2, 0.3, 0.5, 1.0):
    for per, label in ((252, "daily"), (12, "monthly")):
        s = sr / math.sqrt(per)
        n = 1 + (1 + 0.5 * s * s) * (z / s) ** 2
        print(f"  annual SR {sr:.1f} ({label}): {n/per:6.1f} years")

print("\nPart 4b: K zero-skill strategies run in parallel for T years")
g = 0.5772156649
for T in (1, 2, 3):
    for K in (2, 4, 6):
        sd = 1 / math.sqrt(T)          # std of an annualised SR estimate, approx
        em = sd * ((1 - g) * NormalDist().inv_cdf(1 - 1 / K) + g * NormalDist().inv_cdf(1 - 1 / (K * math.e)))
        fw = 1 - 0.95 ** K
        print(f"  T={T} y, K={K}: expected best annual Sharpe by luck {em:4.2f}; P(at least one 'significant' at 5 %) {fw:5.1%}")

print("\nPart 4c: fills needed to estimate mean cost per fill within +/- h (95 %)")
for sd, h, label in ((2, 0.5, "ETF Xetra hours, sd 2 bps"), (5, 1, "ETF incl. open/close, sd 5 bps"),
                     (10, 5, "crypto maker/taker mix, sd 10 bps"), (1, 0.5, "micro future, sd 1 bp (1 tick ~0.8 bp)")):
    n = math.ceil((1.96 * sd / h) ** 2)
    print(f"  {label}, +/-{h} bps: {n} fills")
