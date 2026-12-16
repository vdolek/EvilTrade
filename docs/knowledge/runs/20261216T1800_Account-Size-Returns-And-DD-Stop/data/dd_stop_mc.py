"""Own calculation (type `own`): probability that each candidate hits the user's 20 % drawdown
stop within 1, 3 and 5 years, from its pessimistic / base / optimistic gross return and its
volatility. Geometric Brownian motion, 252 daily steps a year, 10 000 paths, seed 20261216.
Normal returns have thinner tails than real markets (fat tails, volatility clustering), so these
are lower bounds compared with history (see dd_stop_history.txt for the check).
"""
import numpy as np
CANDIDATES = [  # name, (pess, base, opt) geometric gross return a year, volatility a year, source
    ("Buy and hold global equity (benchmark, held in the bot account)", (0.04, 0.07, 0.10), 0.15, "BENCHMARK.md grid; ACWI 10-y std 14.78 %"),
    ("1x index future (Micro-EURO STOXX 50) held, rolled", (0.04, 0.07, 0.10), 0.18, "index scenarios; EURO STOXX 50 vol assumed 18 %"),
    ("1x index future + last-half-hour long/flat overlay", (0.07, 0.0835, 0.1021), 0.18, "run 20261216T0300 (unreviewed)"),
    ("Momentum factor UCITS ETF tilt", (0.055, 0.07, 0.08), 0.16, "BENCHMARK.md row 2026-12-15"),
    ("Diversified trend book, 1x notional", (0.02, 0.035, 0.08), 0.034, "run 20261216T0900 (unreviewed); vol from dd_stop_history.txt"),
    ("Equity+commodity trend, 1x notional", (0.03, 0.045, 0.09), 0.094, "own: cash + 1.1 % (after 2010) / + 2.5 % / full-sample 9.0 %"),
    ("BTC long-or-cash trend rule", (-0.10, 0.05, 0.20), 0.45, "BENCHMARK.md row 2026-12-15"),
]
rng = np.random.default_rng(20261216)
N, PPY, YEARS = 10_000, 252, 5
z = rng.standard_normal((N, PPY * YEARS))  # common random numbers for all candidates
def hit_probs(g, vol, lev=1.0):
    mu = np.log1p(g) * lev - 0.0  # geometric drift of the exposure (financing ignored)
    s = vol * lev
    lr = (mu / PPY) + s / np.sqrt(PPY) * z
    w = np.cumsum(lr, axis=1)
    peak = np.maximum.accumulate(np.maximum(w, 0.0), axis=1)
    dd = w - peak
    hit_day = np.where((dd <= np.log(0.8)).any(axis=1), np.argmax(dd <= np.log(0.8), axis=1), 10**9)
    return [np.mean(hit_day < PPY * y) for y in (1, 3, 5)]
print("Probability of a 20 % drawdown from peak within 1y / 3y / 5y (pessimistic | base | optimistic)")
for name, gs, vol, src in CANDIDATES:
    cells = []
    for g in gs:
        p = hit_probs(g, vol)
        cells.append(" ".join(f"{x:4.0%}" for x in p))
    print(f"- {name} (vol {vol:.1%}; {src}):\n    " + " | ".join(cells))
print("\nCheck against history at 15 % and 7 %: ", " ".join(f"{x:.0%}" for x in hit_probs(0.07, 0.15)),
      "; at 17 % (US daily 1926-2026 realised about 17-18 %) and 9.6 %:", " ".join(f"{x:.0%}" for x in hit_probs(0.096, 0.17)))
print("Leverage sensitivity, global equity base case (7 %, 15 %), naive scaling of drift and vol:")
for L in (1, 2, 3):
    print(f"  {L}x:", " ".join(f"{x:.0%}" for x in hit_probs(0.07, 0.15, L)))
