"""DSR of M1's hold-out active return (M1 minus Developed market, monthly, simple difference), with the
register's trial count and the variance proxy of run 20261218T1800 (0.0055, variance of its four
variants' monthly SRs) because Q-137 (honest trial variance) is not yet answered.
Usage: python3 -I m1_dsr.py <dir with French CSVs> <repo docs/knowledge>"""
import sys, os, io, contextlib, statistics as st
D, K = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(K, "tools"))
from backtest.harness import dsr, expected_max_sr, trial_count  # noqa: E402
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "m1_test.py")).read().split("def stats")[0]
ns = {"__name__": "lib"}
sys.argv = [sys.argv[0], D]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
ho = [m for m in ns["months"] if m >= 201001]
a = [ns["M1"][m] - ns["DEV"][m] for m in ho]
mu, sd = st.mean(a), st.stdev(a); n = len(a)
sk = sum(((x - mu) / sd) ** 3 for x in a) / n
ku = sum(((x - mu) / sd) ** 4 for x in a) / n
N = trial_count(os.path.join(K, "trials.md"))
V = 0.0055
print(f"M1 hold-out active: monthly SR {mu/sd:.4f} (annual {mu/sd*12**0.5:.2f}), T={n}, skew {sk:.2f}, kurt {ku:.2f}")
print(f"trials in register: {N}; variance proxy {V}; expected max SR {expected_max_sr(N, V):.4f}")
print(f"PSR(0)={dsr(mu/sd, n, sk, ku, 1, V):.3f}  DSR={dsr(mu/sd, n, sk, ku, N, V):.3f}")
