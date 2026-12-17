"""Own calculation (run 20261217T0900): yearly levy on a futures bot's profit under
ITA s. 10 (other income) versus s. 7 (self-employment), Monte Carlo, 10 years.

Inputs (statutes read 2026-12-17, see README Key findings):
- s. 10: 15 % on the yearly net gain of the derivatives kind, a loss is ignored, no carry-forward.
- s. 7: 15 % income tax on the yearly profit minus losses carried forward (5 years, ITA s. 34);
  social insurance 29.2 % of 55 % of the yearly s. 7 profit (Act 589/1992 s. 7, s. 5b);
  health insurance 13.5 % of 50 % of the yearly s. 7 profit (Act 592/1992 s. 2, s. 3a).
  Insurance is charged on the yearly partial tax base; a loss carry-forward reduces only the tax.
  Secondary activity next to employment: no health minimum (592/1992 s. 3a(3)(b)); social
  insurance only if the yearly base exceeds a threshold ("rozhodna castka"), modelled as a
  parameter (0 = always charged, the pessimistic case).
- Gross return = return net of trading costs, normal, vol 20 %. Benchmark not modelled here
  (tax-free after the 3-year test; compare with benchmark_grid.txt).
Simplifications: 15 % rate only (23 % band ignored), no deductible expenses beyond costs, no
pension value of social contributions, no minimum advances, sale of whole account not modelled.
"""
import random, statistics, sys

def run(mu, vol, years, account, regime, threshold, n=20000, seed=1):
    rnd = random.Random(seed)
    finals = []
    for _ in range(n):
        v = account
        carry = []  # list of [loss, years_left]
        for _y in range(years):
            r = rnd.gauss(mu, vol)
            r = max(r, -0.95)
            gain = v * r
            if regime == "s10":
                levy = 0.15 * max(0.0, gain)
            else:
                if gain > 0:
                    base = gain
                    for c in carry:
                        use = min(c[0], base); c[0] -= use; base -= use
                    tax = 0.15 * base
                    health = 0.135 * 0.5 * gain
                    social = 0.292 * 0.55 * gain if gain > threshold else 0.0
                    levy = tax + health + social
                else:
                    levy = 0.0
                    carry.append([-gain, 5])
                carry = [[c[0], c[1] - 1] for c in carry if c[1] - 1 > 0 and c[0] > 0]
            v = v + gain - levy
        finals.append(v)
    med = statistics.median(finals)
    mean = statistics.fmean(finals)
    return (mean / account) ** (1 / years) - 1, (med / account) ** (1 / years) - 1

if __name__ == "__main__":
    years = 10
    print("Net CAGR after levy, 10 years, vol 20 %, 20 000 paths (mean-based / median-based)")
    print(f"{'account':>9} {'mu net':>7} {'s.10':>16} {'s.7 thr 0':>16} {'s.7 thr 111736':>16} {'gap s.7(0)-s.10':>16}")
    for account in (250_000, 500_000, 1_000_000):
        for mu in (0.0, 0.04, 0.07, 0.10, 0.15):
            a = run(mu, 0.20, years, account, "s10", 0)
            b = run(mu, 0.20, years, account, "s7", 0)
            c = run(mu, 0.20, years, account, "s7", 111_736)
            print(f"{account:>9} {mu:>7.0%} {a[0]:>7.2%}/{a[1]:>7.2%} {b[0]:>7.2%}/{b[1]:>7.2%} {c[0]:>7.2%}/{c[1]:>7.2%} {b[0]-a[0]:>16.2%}")
    print()
    print("Deterministic (vol 0): yearly levy as share of profit: s.10 = 15.00 %, s.7 = 15 % + 16.06 % + 6.75 % = 37.81 %")
