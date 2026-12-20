# Forward paper test power: what 12 to 24 months of paper trading can detect, and which fresh evidence should replace it

- Run: 20261220T1200_Forward-Paper-Test-Power
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-179, Q-183   Decisions: D6, U-24 (direction B), D1
- Research question: What can a 12 to 24 month forward paper test of the two closest candidates (EU mid-cap momentum, trend overlay) detect, and which fresh out-of-sample evidence should any new candidate have to pass before live money?
- Devil's advocate: no
- Length: about 3 300 words of text without the Sources list, above the soft limit because the power analysis, the fresh-evidence test and the forward protocol answer one question (what evidence direction B can produce); splitting would separate the protocol from the reason it carries little weight.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Power.* The two candidates have an active (versus buy and hold) tracking error of about
     9.4 to 9.6 points a year (M1: TE 9.4 %, run 20261219T0600; overlay V1: active vol 9.55 pp,
     run 20261218T1500). With a true edge δ of 1, 2 or 3 points a year, a 12-month forward test
     shows a positive excess with probability of only about 54 %, 58 % and 62 % (24 months: 56 %,
     62 %, 67 %), against 50 % for a zero edge. The chance that the forward result alone is
     significant at 5 % one-sided is below 15 % even at δ = 3. Minimum track record length
     (Bailey and López de Prado) for an active Sharpe ratio of 0.1 to 0.3 is decades, not months.
  2. *Combined with history.* Appending 12 to 24 forward months to the 202-month hold-out moves
     the honest DSR (convention of run 20261219T1200: V = 0.0838 a year, N = 7) of M1 (0.49) or
     the overlay (0.19) to 0.95 with a probability below 5 %, even if the hold-out Sharpe ratio
     were the true one. A forward paper test therefore cannot pass the D6 gate within 2 years;
     it can mostly falsify gross mistakes (implementation, data, costs), not establish an edge.
  3. *Fresh evidence.* Cheaper and stronger evidence than waiting exists: (a) other regions in
     free data never used by EvilTrade trials (French North America, Japan, Asia Pacific ex
     Japan size x momentum portfolios, 1990+), (b) long histories in the literature (two
     centuries of momentum, a century of trend), (c) multi-country factor databases (JKP). Their
     weakness is that momentum and trend are already published everywhere, so they test
     generality, not freshness. I expect the cross-region test of the M1 rule (below) to show a
     positive but weaker gross edge outside Europe and near zero or negative in Japan, and,
     after a cost haircut, no region with t ≥ 2 over 2010+.
  4. *Protocol.* A minimal forward protocol for direction B is still useful for engineering and
     cost measurement (fills, slippage, data errors), with fixed universe, rebalance day, log
     fields and end rules; its evidential weight is small and must be stated to the user.
- **Why this prior:** the standard error of a mean active return over T years is TE/√T, about
  9.5 / √2 ≈ 6.7 points a year for 24 months, three times the edges in question. Run
  20261219T1200 found that a 17-year hold-out needs an active Sharpe ratio of about 0.8 to pass,
  and the cross-trial spread is mostly noise. Asness, Moskowitz and Pedersen (2013) report weak
  momentum in Japan; momentum decays after publication.
- **What would refute or change it:** (1) a correct power calculation showing at least 50 %
  chance of crossing DSR 0.95 within 24 forward months at δ ≤ 3 points (would make B a real
  test); (2) literature showing that short out-of-sample or paper periods predict live
  performance well (e.g. high correlation of out-of-sample with later live Sharpe ratios);
  (3) a sequential or Bayesian design that reaches a decision in 24 months with acceptable error
  rates; (4) the cross-region test showing a net (after haircut) edge with t ≥ 2 in the pooled
  region average over 2010+, which would make M1 a stronger candidate than D1 now assumes.
- **Own test (pre-registered, PROTOCOL 4.7), trial X1:**
  - Rule: exactly the M1 rule, no parameters changed: equal mix of `ME2 PRIOR5` and `ME3 PRIOR5`
    from Kenneth French's regional `25_Portfolios_ME_Prior_12_2` files (value-weighted, monthly
    reformation, gross USD), applied separately to **North America, Japan and Asia Pacific ex
    Japan**. Benchmark: the Developed market (Mkt-RF + RF of `Developed_3_Factors`), as for M1;
    secondary: each region's own market.
  - Sample: each file's start (expected 1990-11) to the latest month; periods "full" and
    "2010-01 onward" (the hold-out window, here on regions never used).
  - Primary statistic: pooled equal-weight average of the three regional active log returns vs
    Developed, minus a cost haircut of **1.7 points a year** (base costs of run 20261219T0600:
    3 round trips x 2 sides x (0.10 % half-spread + 0.186 % fee) ≈ 1.72 %), with its t-statistic.
  - Success (M1's edge is general): pooled net active mean > 0 with t ≥ 2.0 over the full
    sample **and** > 0 over 2010+, and at least 2 of 3 regions net positive over 2010+.
    Failure: pooled net 2010+ ≤ 0 or t < 1 over the full sample. Anything between: inconclusive.
  - Registered in `trials.md` as one trial of family F7 (small-cap momentum). No tuning, no
    other variant; any added variant is reported as descriptive.
  - Evidence type: own (low). Not a live candidate (non-EUR stocks, different tax and costs);
    it tests whether the European result is part of a general pattern.
- **Power calculations:** own script in `data/` using `tools/backtest/dsr_honest.py`:
  analytic normal power for δ ∈ {0, 1, 2, 3} points, TE ∈ {9.4, 9.55}, T ∈ {1, 2, 3, 5, 10}
  years; Monte Carlo of the DSR after appending forward months to the hold-out; minimum track
  record length; posterior update of the JKP-style shrinkage after T forward years.
- **Search plan:** Bailey and López de Prado, "The Sharpe Ratio Efficient Frontier" (minimum
  track record length); the DSR paper; Harvey and Liu "Backtesting"; Wiecki et al. "All that
  glitters is not gold" (backtest vs out-of-sample on Quantopian algorithms); Asness,
  Moskowitz and Pedersen (2013); Geczy and Samonov (two centuries of momentum); Hurst, Ooi and
  Pedersen (century of trend); Jensen, Kelly and Pedersen (global factor data); Kenneth French
  data library pages for the regional files; IBKR paper trading and Trading 212 demo official
  pages for the protocol; a licence-clean daily price source for EU mid caps. **Opposite
  answer:** "short out-of-sample period predicts live performance", "paper trading results
  predictive", "sequential test strategy evaluation early stopping", "Bayesian updating short
  track record manager selection" (evidence that months can be informative).

## TL;DR

A 12 to 24 month forward paper test of the two closest candidates cannot tell a real edge from
luck. With an active tracking error of about 9.5 points a year, a true edge of 2 points shows up as
a positive excess after 24 months only 62 % of the time (50 % for no edge), and 80 % power at the
5 % level would take 61 to 564 years for edges of 3 to 1 points (#2, #3); in 4 000 simulated
paths per case, appending 12 or 24 forward months never lifted the honest DSR of M1 or the trend
overlay to 0.95 (#4), and the forward months carry only 2 to 5 % of the weight in a Bayesian
update (#5). The literature agrees that short out-of-sample periods are weak tests (#6, #7). A
cheaper source of fresh evidence is data the register has not used: the pre-registered test of the
unchanged M1 rule on North America, Japan and Asia Pacific ex Japan **failed** (pooled 2010 to 2026
gross +0.01, after costs −1.69 points a year; full 1990 to 2026 net −0.43, t = −0.23) (#10),
which further weakens the closest miss. Direction B is therefore a learning and engineering
project with almost no evidential value, and the D6 gate should ask for pre-registered tests on
untouched data rather than paper months.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The minimum track record length (MinTRL) needed to be confident that a Sharpe ratio exceeds a threshold grows "the smaller" the Sharpe ratio, the more negative the skew and the fatter the tails; implemented as MinTRL = 1 + (1 − γ3·SR + (γ4 − 1)/4·SR²)·(z/(SR − SR*))², in observations. | [1] | section 4 after eq. (13); appendix code `set_TRL` | peer-reviewed | medium |
| 2 | With TE 9.4 % and a true edge of 1 / 2 / 3 points a year, the probability that the forward excess is positive is 0.542 / 0.584 / 0.625 after 1 year and 0.560 / 0.618 / 0.674 after 2 years (0.500 for no edge); the probability of a one-sided 5 % significant result is 0.068 / 0.089 / 0.116 after 2 years. The standard error of the mean excess is 9.40 points (1 year) and 6.65 points (2 years). | [10] | `power.txt` section 1 | own | low |
| 3 | 80 % power at one-sided 5 % needs 546 / 137 / 61 years for edges of 1 / 2 / 3 points (TE 9.4 %); MinTRL (95 %, SR* = 0, monthly, normal) is 271 / 68 / 30 / 17 / 11 years for active Sharpe ratios of 0.1 / 0.2 / 0.3 / 0.4 / 0.5. A Wald SPRT for 0 versus 2 points (α = β = 10 %) needs about 1 165 months on average either way. | [10], [1] | `power.txt` sections 2, 3, 6 | own (formula from [1]) | low |
| 4 | Appending 12 or 24 simulated forward months to the 202-month hold-out (V 0.0838 a year, N = 7) gave P(DSR ≥ 0.95) = 0.000 in 4 000 paths for every true edge from 0 to the hold-out's own 3.73 points (M1) and 1.81 points (overlay); M1's median DSR stays 0.42 to 0.50 (90th percentile at most 0.656), the overlay's 0.16 to 0.20. | [10] | `power.txt` section 4 | own | low |
| 5 | In a normal-normal update with the register's measured true dispersion (τ² = 0.0234), one or two forward years get a weight of 0.023 / 0.045; even an observed active Sharpe ratio of +1.0 over 2 years moves M1's expected active Sharpe from +0.11 to +0.15. | [10] | `power.txt` section 5 | own | low |
| 6 | t-statistic = Sharpe ratio × √years; OOS periods are often not really out of sample because the researcher knows what happened; "with only 60 monthly observations in the OOS period, a true strategy will have a good chance to fail the OOS test". | [2] | p. 108 (equation); p. 114 "In-sample and out-of-sample" | peer-reviewed | medium |
| 7 | On 888 Quantopian algorithms with at least 6 months of out-of-sample trading, the backtest Sharpe ratio offered "little value in predicting out of sample performance (R² < 0.025)", while volatility (R² 0.67) and maximum drawdown (R² 0.34) carried over; the out-of-sample window was June 2015 to February 2016. | [3] | abstract; results; discussion | working-paper, third-party copy | low |
| 8 | Momentum premia are positive in every market studied "but are statistically insignificant in Japan". | [4] | p. 945, Table I discussion | peer-reviewed | medium |
| 9 | Kenneth French publishes free regional 25 size × prior(12-2) portfolios for North America, Japan and Asia Pacific ex Japan, monthly from 1990-11, in USD with dividends, built from the Bloomberg database (file of 202610). | [5] | CSV header; description page | primary | high |
| 10 | Pre-registered trial X1 (M1 rule unchanged, three regions, versus Developed market): pooled gross +1.27 points a year 1990-11 to 2026-10 (t 0.69, TE 10.99 %) and +0.01 from 2010 (TE 8.92 %); after a 1.7-point cost haircut −0.43 (t −0.23) and −1.69; 2010+ gross by region: North America +1.93, Japan −2.11, Asia Pacific ex Japan +0.22; only 1 of 3 regions net positive since 2010. Verdict by the pre-registered rule: failure. | [9] | `x1_cross_region.txt` | own | low |
| 11 | Long histories outside the usual samples exist and have been used for out-of-sample momentum tests (US security prices 1801 to 1926). | [6] | abstract | abstract (peer-reviewed) | medium |
| 12 | A free multi-country factor database covers 153 factors in 93 countries, updated through December 2025, under a CC BY-NC 4.0 licence. | [7] | home page, news, footer | primary | high |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Why a forward paper test cannot detect the edges in question

The arithmetic is simple and does not depend on any model detail: the uncertainty of a mean active
return over T years is TE/√T (equivalently t = SR × √years, #6). Both candidates have a tracking
error of about 9.5 points a year (M1 9.4 %, run 20261219T0600; overlay V1 9.55 points, run
20261218T1500), so 24 months leave a standard error of 6.65 points, two to seven times the edges
that could plausibly exist after publication decay and costs (#2). A two-year paper result is
therefore close to a coin flip with a slight bias: 62 % chance of looking good with a real 2-point
edge, 50 % with none. To reach conventional power one would need 61 to 564 years (#3); a
sequential design does not rescue it, because the expected sample size of a Wald test at these
signal-to-noise ratios is about 97 years (#3), and no published sequential method that detects
small alpha quickly was found (search log #15).

Combining forward months with history is no better. The DSR gate (D6) needs about 0.8 active
Sharpe on a 17-year hold-out (run 20261219T1200, reviewed); M1 sits at 0.40 and the overlay at
0.19. Adding 24 months at even the hold-out's own edge cannot close that gap: in every simulation
the probability of reaching 0.95 was zero (#4). In Bayesian terms the forward months carry 2 to 5 %
of the weight (#5); the expected edge after a spectacular paper result would barely move.

What a paper test *can* measure precisely is everything except the edge: whether signals are
computed as designed, how fills compare with mid prices, what spread and commission the bot
pays, data errors, and the operational chain. Wiecki et al. found that volatility and drawdown
carry over from backtest to out-of-sample (R² 0.67 and 0.34) while Sharpe ratios do not (#7); the
same split applies here: 24 months will confirm the candidates' risk and costs, not their return.

### 2. Fresh evidence that is cheaper than waiting (Q-179)

Fresh evidence is data on which no rule of the register has been tuned or tested. Ranked by
information per unit of time:

1. **Untouched regions in free data** (#9). The M1 rule could be tested on three regions in
   minutes, giving 36 years × 3 regions of data never used by EvilTrade. The result (#10) is a
   failure: pooled, the rule earned nothing over the Developed market since 2010 even before costs,
   Japan was negative throughout (consistent with #8), and North America's pre-2010 edge (+8.87
   gross) faded to +1.93 after 2010. Against each region's own market the picture is mixed
   (Asia Pacific ex Japan +4.88 gross since 2010, North America −0.37), but the benchmark the user
   holds is the developed world. These regions are now used for family F7 and recorded in
   `trials.md`.
2. **Multi-country factor data** (#12): 93 countries and 153 factors, free for non-commercial use
   (CC BY-NC 4.0, fine for private research; committing derived results to a public repository
   needs attribution and stays non-commercial). This is the natural next source for any new idea;
   its weakness is that the factors are the published ones, so it tests generality, not novelty.
3. **Long histories** (#11 and the century of trend evidence already cited by run 19/1800):
   pre-1926 US momentum and 1880+ trend data are out of sample for the modern rules, but are
   mostly available only through the papers, not as free raw data.
4. **Forward paper months**: the weakest per unit of time (section 1), but the only source that is
   genuinely unknown to the researcher (#6: the "OOS period is not really out-of-sample because
   the researcher knows what has happened").

Proposed gate for any new candidate (for the review to consider under D6): a pre-registered test on
data not yet listed for its family in `trials.md` (other regions or countries, or pre-1990 data),
net of the venue's costs, with a pooled t ≥ 2 and a positive result in the most recent 10 years,
**before** the DSR on the combined record is computed; forward paper months are recorded but are
not a gate.

### 3. Minimal forward protocol if the user chooses direction B (Q-183)

Purpose stated up front: engineering and cost measurement, not proof of an edge.

- **Frozen rules:** M1 (equal mix of the size-quintile 2 and 3 winner portfolios, monthly) and the
  5-market overlay V1 exactly as registered; code committed with a hash before the first month.
- **Two tracks for M1.** (a) *Academic track at zero effort:* record the French
  `Europe_25_Portfolios_ME_Prior_12_2` ME2/ME3 PRIOR5 returns as each monthly file appears (about
  two months' lag, #9); this is the cleanest forward test of the rule itself and needs no bot.
  (b) *Bot track:* a 25-name stock-level book rebuilt on the first trading day of each month from
  month-end signals, simulated in a broker paper account (IBKR offers one, #8; its data terms
  were not accessible, leads); its value is the gap between (a) and (b), i.e. the implementation
  shortfall and the realised cost against the assumed 0.286 % per side (run 19/0600).
- **Overlay:** daily signal check, monthly rebalance, simulated micro futures fills at the next
  open with the BENCHMARK spreads.
- **Log per order:** signal time, target weight, order time, quoted bid and ask at order time,
  simulated fill, commission per the price list, FX rate; daily NAV of each book and of VWCE (the
  benchmark) in CZK.
- **End rules:** fixed length 24 months, no early stop for good results; stop early only on an
  operational failure; the user's 20 % stop with one restart is simulated as a drill (U-23).
- **Report:** active return with its 95 % interval (expected width about ±13 points a year after
  24 months), realised costs versus model, tracking difference (a) − (b), and the DSR with the
  forward months appended, labelled "not a test of the edge".
- **What would justify live money:** nothing from the paper months alone. Only a candidate that
  first passes the fresh-data gate above.

### 4. Counter-arguments and limitations

- *A paper test is not useless.* Agreed for operations and costs; the claim here is only about
  the edge. A real implementation gap (Perold's "implementation shortfall", not opened) can only be
  measured live or semi-live; paper fills ignore market impact, so even the cost measurement is an
  upper bound on quality.
- *Regime-specific evidence.* Wiecki et al.'s low R² may partly reflect one regime change in a
  9-month window (#7), and their copy is third-party; the point does not rest on it, but on the
  arithmetic in #2 to #4, which uses only the standard error.
- *X1 is not a test of the European book itself.* Different markets, USD, no tax, a flat
  1.7-point haircut. It tests whether M1's hold-out result is part of a general pattern; it is not.
  A defender can argue that momentum is weak in Japan for known reasons (#8); dropping Japan, the
  2010+ pooled gross of the other two regions is about +1.1 points (own arithmetic from #10), still
  below the 1.7-point haircut.
- *Prior too harsh?* The Bayesian update used the register's τ² as the prior variance; using the
  tighter posterior after history would give the forward months even less weight, so #5 is
  generous to the paper test.
- *Simulation simplification.* The DSR simulation approximates the combined standard deviation by
  the hold-out TE and keeps the hold-out's skew and kurtosis; small changes there cannot move a
  DSR from about 0.5 to 0.95.

### 5. Deviations from the pre-registration

Hypotheses 1 and 2 confirmed (P(positive) 0.54 to 0.67 as expected; P(DSR ≥ 0.95) = 0 rather than
"below 5 %"). Hypothesis 3: the cross-region test was worse than expected: I expected a positive
but weaker gross edge outside Europe; the pooled 2010+ gross edge was zero. Hypothesis 4 holds. Not
done: the IBKR paper-account data terms and a licence-clean daily price source for EU mid caps
(pages 403/404); Perold (1988), Pástor-Stambaugh and Hurst-Ooi-Pedersen were not opened. The
PROTOCOL 4.4 checklist and `benchmark.py` grid are not applied: no strategy is assessed for
return here (X1 is a generality test with a pre-registered cost haircut, and it failed before tax;
the cost-and-tax break-even of M1 is in run 20261219T1800, 9.77 % gross at 1 000 000 CZK).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #6 OOS quotes and t = SR × √years | [2] PDF text, searched each archived string | confirmed word for word; page locators were wrong in the first draft (109/115) | locators corrected to p. 108 and p. 114 |
| #1 MinTRL formula | [1] PDF text, appendix code line and section 4 sentence | confirmed word for word; my `power.py` uses the same expression (γ3 = 0, γ4 = 3) | none |
| #10 X1 result | re-ran `x1_cross_region.py` on the same inputs (checksums in `inputs.sha256`) | identical output | none |
| #7 Wiecki R² figures | [3] copy text | "R² < 0.025", "R² = 0.67", "R² = 0.34" found verbatim | confidence kept low (working paper, third-party copy) |

Extra counter-evidence search (search log #20, "short out-of-sample track record predicts future
performance ..."): no study shows that a short live or paper record predicts later performance for
low-Sharpe strategies. The only quantitative hint (a Quantopian slide, not a trusted source, not
used) says 6 months at a Sharpe ratio of 1.0 give about 75 % confidence of a positive Sharpe, which
is the same √T arithmetic and confirms that only strategies with Sharpe ratios near 1 can be judged
in months. Conclusion unchanged. Confidence caps: own rows
low; single peer-reviewed rows medium; the abstract-only row #11 medium; primary facts of record
#9 and #12 high (read on the day).

## Implications for EvilTrade

- **U-24, direction B:** the summary to the user should say plainly that a 12 to 24 month paper
  test cannot show whether the bot beats buy and hold (#2 to #5); B is a learning and engineering
  project whose measurable outputs are costs, fills, data quality and operations. If chosen, use
  the protocol in Analysis 3, with the free academic track for the rule itself.
- **D6 (gate):** keep "DSR > 0.95", and add a fresh-data gate (pre-registered test on untouched
  regions, countries or periods, net of costs, t ≥ 2, positive in the latest 10 years) before
  any live money; forward paper months do not count as a gate.
- **D1:** unchanged, slightly firmer. The closest miss (M1) failed its first test on untouched
  regions (#10); its European hold-out edge looks regional or lucky.
- Questions for the user: none.

## Open questions

- 2026-12-20 | 20261220T1200_Forward-Paper-Test-Power | Backtesting and data | D6 | P2 | Should D6 add a fresh-data gate (pre-registered test on regions, countries or periods not yet used by the family in `trials.md`, net of costs, pooled t ≥ 2 and positive in the latest 10 years) before any live money, and state that forward paper months are recorded but are not a gate (a 24-month paper test has P(DSR ≥ 0.95) ≈ 0)?
- 2026-12-20 | 20261220T1200_Forward-Paper-Test-Power | Backtesting and data | U-24, D6 | P3 | Only if B is chosen: are the IBKR paper account's market-data terms (shared live data versus delayed, EU stock coverage) good enough for the bot track of the forward protocol, or should the bot track use a free end-of-day source with a recorded licence?
- 2026-12-20 | 20261220T1200_Forward-Paper-Test-Power | Backtesting and data | D1 | P3 | Does the JKP global factor data (93 countries, CC BY-NC 4.0) confirm or refute the trend-overlay and small/mid momentum families out of sample in countries never used, and may derived results be committed to the public repository under that licence?

## Sources

1. Bailey, D. H., López de Prado, M., "The Sharpe Ratio Efficient Frontier", Journal of Risk, author's version, https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf, accessed 2026-12-20, full text.
2. Harvey, C. R., Liu, Y., "Evaluating Trading Strategies", Journal of Portfolio Management 40(5), 2014, pp. 108-118, published layout on the author's site, https://people.duke.edu/~charvey/Research/Published_Papers/P116_Evaluating_trading_strategies.pdf, accessed 2026-12-20, full text.
3. Wiecki, T., Campbell, A., Lent, J., Stauth, J., "All that glitters is not gold: Comparing backtest and out-of-sample performance on a large cohort of trading algorithms", Quantopian, 2016, original https://ssrn.com/abstract=2745220 (403), third-party copy https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf, accessed 2026-12-20, third-party copy.
4. Asness, C. S., Moskowitz, T. J., Pedersen, L. H., "Value and Momentum Everywhere", Journal of Finance 68(3), 2013, published version on the author's page, https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf, accessed 2026-12-20, full text.
5. French, K. R., Data Library: North America, Japan and Asia Pacific ex Japan 25 Portfolios formed on Size and Prior (12-2) Return; Developed 3 Factors; description of Developed momentum factors, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-20, official page (data; checksums in `data/inputs.sha256`).
6. Geczy, C. C., Samonov, M., "Two Centuries of Price-Return Momentum", Financial Analysts Journal 72(5), 2016, https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/two-centuries-of-price-return-momentum, accessed 2026-12-20, abstract only.
7. Jensen, T. I., Kelly, B., Pedersen, L. H., Global Factor Data, https://jkpfactors.com/, accessed 2026-12-20, official page.
8. Interactive Brokers, free trial / platform page, https://www.interactivebrokers.com/en/trading/free-trial.php, accessed 2026-12-20, official page.
9. Own: `data/x1_cross_region.py`, `data/x1_cross_region.txt`.
10. Own: `data/power.py`, `data/power.txt` (uses `tools/backtest/dsr_honest.py`).

Leads not accessed: IBKR knowledge base article 1719 "Market Data Considerations for the Paper
Trading Account" (404) and IBKR campus "Request paper trading account" (403); SSRN 2745220 and
2292544 (403); Perold, "The Implementation Shortfall: Paper versus Reality", JPM 1988 (paywall);
Pástor, Stambaugh and Taylor, "Scale and Skill in Active Management" (NBER w19891); Hurst, Ooi and
Pedersen, "A Century of Evidence on Trend-Following Investing" (AQR).
