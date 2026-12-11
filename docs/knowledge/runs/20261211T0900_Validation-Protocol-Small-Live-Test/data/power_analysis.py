"""Power analysis for a live test of a low-frequency strategy against the benchmark.

Own calculation (run 20261211T0900). Standard library only.

Model: yearly excess return of the strategy over the benchmark, e_t, is IID with mean `edge`
and standard deviation `te` (tracking error). After T years the t-statistic of the mean is
edge / (te / sqrt(T)). Years needed for a one-sided test at level alpha with power 1-beta:
    T = ((z_alpha + z_beta) * te / edge) ** 2
Information ratio IR = edge / te; T = ((z_a + z_b) / IR) ** 2.
The number of round trips does not appear: with a fixed position frequency the noise of the
yearly excess return is driven by calendar time (market moves while the rule is in or out),
not by the count of trades.

Also: minimum track record length (Bailey and Lopez de Prado 2012, eq. 13) for monthly
observations, normal returns (skew 0, kurtosis 3):
    MinTRL = 1 + (1 - g3*SR + (g4-1)/4*SR^2) * (z / (SR - SR*))^2   [observations]
with SR in per-period units. Reproduces their Figure 10 (monthly, observed 0.5 vs 0: 11.02 y)
as a check.

Also: what the micro live test CAN measure: mean slippage per fill vs a reference quote.
"""
from statistics import NormalDist
import math

N = NormalDist()


def years_needed(edge, te, alpha=0.05, power=0.8):
    za = N.inv_cdf(1 - alpha)
    zb = N.inv_cdf(power) if power > 0.5 else N.inv_cdf(power)  # 0.5 -> 0
    return ((za + zb) * te / edge) ** 2


def min_trl_years(sr_annual, sr_star_annual=0.0, periods=12, conf=0.95, g3=0.0, g4=3.0):
    sr = sr_annual / math.sqrt(periods)
    srs = sr_star_annual / math.sqrt(periods)
    z = N.inv_cdf(conf)
    n = 1 + (1 - g3 * sr + (g4 - 1) / 4 * sr ** 2) * (z / (sr - srs)) ** 2
    return n / periods


def main():
    print("Check against Bailey & Lopez de Prado (2012) Figure 10 (monthly IID normal):")
    for obs, star, paper in [(0.5, 0, 11.02), (1.0, 0, 2.90), (2.0, 1.0, 3.24)]:
        print(f"  observed SR {obs}, threshold {star}: {min_trl_years(obs, star):.2f} y (paper {paper})")
    print()
    print("Years of live record needed to detect an edge over the benchmark")
    print("(one-sided alpha 5 %; columns: power 50 % = 'expected t-stat reaches 1.645', power 80 %)")
    print(f"{'edge pp/yr':>10} {'TE %':>6} {'IR':>5} {'T @50%':>8} {'T @80%':>8}")
    for te in (0.04, 0.08, 0.12, 0.15):
        for edge in (0.01, 0.02, 0.03, 0.05):
            print(f"{edge*100:>10.0f} {te*100:>6.0f} {edge/te:>5.2f} "
                  f"{years_needed(edge, te, power=0.5):>8.1f} {years_needed(edge, te):>8.1f}")
    print()
    print("Probability that a strategy with ZERO edge shows a positive excess return after T years")
    print("(always 50 %), and probability that it beats the benchmark by >= 2 pp/yr on average:")
    for te in (0.08, 0.12):
        for T in (1, 2, 3, 5):
            p = 1 - N.cdf(0.02 / (te / math.sqrt(T)))
            print(f"  TE {te*100:.0f} %, T {T} y: P(mean excess >= 2 pp | edge 0) = {p*100:.0f} %")
    print()
    print("Probability that a strategy with a TRUE +2 pp edge trails the benchmark after T years:")
    for te in (0.08, 0.12):
        for T in (1, 3, 5, 10):
            p = N.cdf(-0.02 / (te / math.sqrt(T)))
            print(f"  TE {te*100:.0f} %, T {T} y: P(mean excess < 0 | edge +2 pp) = {p*100:.0f} %")
    print()
    print("What a micro live test CAN estimate: mean slippage per fill vs reference quote")
    print("(fills per year = 2 x round trips; assumed SD of slippage per fill 5, 10, 20 bps)")
    for rt in (4, 12):
        fills = 2 * rt
        for sd in (5, 10, 20):
            half = 1.96 * sd / math.sqrt(fills)
            print(f"  {rt:>2} round trips/yr, {fills} fills, SD {sd:>2} bps: 95 % CI half-width after 1 y = +/- {half:.1f} bps")
    print()
    print("Monthly benchmark-tracking orders (passive default, 12 buys a year) give 12 fills a year;")
    print("adding a deliberate test schedule of weekly small buys gives 52 fills a year:")
    for fills in (12, 52):
        for sd in (5, 10):
            print(f"  {fills} fills, SD {sd} bps: +/- {1.96*sd/math.sqrt(fills):.1f} bps")


if __name__ == "__main__":
    main()
