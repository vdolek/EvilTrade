# Does a low-turnover rule beat buy and hold of a global equity ETF? (devil's advocate)

- Run: 20261211T0300_Low-Turnover-Rule-vs-BuyHold
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-046, Q-011, Q-014, Q-031   Decisions: D1, D3, D5
- Research question: Is there credible peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or fewer round trips a year) on one or a few broad equity ETFs or indices beats buy and hold by 1 to 5 percentage points a year, in return or in risk-adjusted terms that matter for this user?
- Devil's advocate: yes (negative direction; target: D1/D3 lean "the default is passive investing; an active strategy is unlikely to beat the benchmark for this user")
- Length: about 3 100 words from TL;DR to Open questions, mostly the 19-row Key findings table; not split because the three rule families (moving average, time-series momentum, volatility targeting) answer one question and share the same backtest.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The passive lean survives. Low-turnover timing rules on a
  single broad equity index (10-month / 200-day moving-average timing, time-series momentum
  on the index itself, volatility targeting) do **not** beat buy and hold in raw return net
  of costs and Czech tax by 1 to 5 points a year. Their documented benefit is mainly lower
  volatility and smaller maximum drawdown (risk-adjusted improvement of perhaps 0.1 to 0.3
  Sharpe in long backtests), which shrinks or disappears out of sample and after publication,
  and which comes at the cost of lower return in strong bull markets and of tax drag (every
  exit realises a gain and loses the 3-year time test). Diversified multi-asset trend
  following (futures, 50+ markets) has stronger evidence but is not accessible to this user.
- Why this prior: Run 1800 found position-frequency rules cost-feasible but needing a
  1 to 5 point edge; the general literature on market timing (e.g. Goyal-Welch on predictors)
  is pessimistic; volatility-managed portfolio gains were challenged (Cederburg et al. 2020);
  TSMOM evidence is strongest in diversified futures, and critiques (Huang et al. 2020)
  question even that at single-asset level.
- What would refute or change it: (a) a peer-reviewed study with out-of-sample or
  post-publication data showing that a single-index trend or volatility rule beats buy and
  hold in **return** after realistic costs by 1 point or more a year; (b) several independent
  studies showing robust Sharpe or drawdown improvement net of costs, which combined with a
  CZK investor's goals (e.g. a lower drawdown allowing a higher equity share) would make a
  low-turnover rule worth a capped experiment; (c) evidence that the tax effect in CZ is
  small (for example because accounts stay under the 100 000 CZK gross-proceeds exemption),
  which would make the rule's net-of-tax result close to its gross result.
- Search plan:
  - Kinds of sources: peer-reviewed journals (JFE, JF, RFS, JFQA, JPM, FAJ, Journal of
    Empirical Finance), NBER / SSRN / arXiv working papers, AQR / Man research only as working
    papers, index provider data for the benchmark.
  - Key terms: "time series momentum" single equity index; Moskowitz Ooi Pedersen 2012;
    Hurst Ooi Pedersen century trend following; Huang Li Wang Zhou "time-series momentum: is
    it there?"; Faber "quantitative approach to tactical asset allocation"; "moving average"
    market timing transaction costs out-of-sample (Zakamulin; Han Yang Zhou; Glabadanidis);
    "volatility-managed portfolios" Moreira Muir; Cederburg O'Doherty Wang Yan "on the
    performance of volatility-managed portfolios"; Liu Tang Zhou; "volatility targeting"
    Harvey et al. 2018; tax and trend following.
  - Searches for the opposite answer (this run's main job, devil's advocate against the
    passive lean): "trend following beats buy and hold equity index after costs",
    "moving average rule outperforms buy and hold out of sample", "volatility targeting
    improves Sharpe ratio equity out of sample", "time series momentum crisis alpha
    retail ETF". And for the confirming side: "moving average timing fails out of sample",
    "data snooping technical trading rules" (Sullivan Timmermann White; Bajgrowicz Scaillet).
  - Benchmark comparison: `tools/benchmark.py --grid` at 2 to 12 round trips with
    `--position-fraction 1`, break-even in bps per round trip, and `--project` with
    pessimistic / base / optimistic gross returns derived from the evidence.

## TL;DR
The passive lean survives this devil's-advocate run. No peer-reviewed, post-publication,
net-of-cost evidence was found that a low-turnover rule on a single broad equity index beats
buy and hold by 1 to 5 points a year in **return**; the best-documented rules (10-month moving
average, 12-month time-series momentum, volatility targeting) give up about 0.4 to 0.7 points a
year over a century of US data and 1.8 to 4.8 points a year after their publication (own
backtest, #16). What they do deliver, fairly consistently, is a roughly halved maximum drawdown
and a Sharpe ratio that is equal or slightly higher, mostly thanks to two crashes (1929 to 1932
and 2008); in real-time tests even that gain is not significant (#2, #13). For this user the rule
is cheap to run (cost drag about 0.1 % a year at Trading 212) but is a risk-reduction choice, not
a source of edge, and it breaks the Czech 3-year tax exemption.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Across 103 equity strategies, volatility-managed portfolios "do not systematically outperform their corresponding unmanaged portfolios in direct comparisons"; real-time versions "generally earn lower certainty equivalent returns and Sharpe ratios" than the unmanaged portfolios. | [1] | Abstract, p. 95 | peer-reviewed | medium |
| 2 | For the US market factor 1926 to 2016, the volatility-managed version had Sharpe 0.51 vs 0.42 (difference 0.09, p-value 0.30); in the real-time out-of-sample combination the Sharpe ratio was 0.42 vs 0.46 (difference −0.04, p 0.64) and CER −0.19 % a year. | [1] | Table 1 (p. 99), Table 5 Panel A col. MKT (p. 106) | peer-reviewed | medium |
| 3 | In-sample, volatility scaling of US equities 1927 to 2017 raised the Sharpe ratio "from 0.40 (unscaled) to between 0.48 and 0.51", with daily rebalancing, futures-style leverage and an assumed cost of "1.0 bp" of notional traded. | [11] | p. 19 (PDF p. 7); costs PDF p. 5 | peer-reviewed | medium (conflicts with #2 out of sample) |
| 4 | Time-series momentum was documented "in equity index, currency, commodity, and bond futures for each of the 58 liquid instruments"; the profitable form is a diversified, long-short, volatility-scaled futures portfolio. | [2] | Abstract, p. 228 | peer-reviewed | medium |
| 5 | A century-long trend-following backtest (67 markets, 1880 to 2016) earned positive average returns in each market, "with an average Sharpe ratio of approximately 0.4" per market, gross of fees and costs; the authors treat the pre-1985 decades as out-of-sample evidence. | [3] | PDF pp. 4–5, Exhibit 3 note | copy (third-party copy of a peer-reviewed article) | medium |
| 6 | Asset-by-asset regressions "reveal little evidence of TSM, both in- and out-of-sample"; the TSM strategy's performance is "virtually the same" as a strategy based on the historical sample mean that needs no predictability. | [4] | Abstract | abstract | medium |
| 7 | "Without scaling by volatility, time series momentum and a buy-and-hold strategy offer similar cumulative returns, and their alphas are not significantly different." | [15] | Abstract | abstract | medium |
| 8 | Faber's 10-month moving-average rule on the S&P 500 1901 to 2012: compounded 10.18 % vs 9.32 % for buy and hold, invested about 70 % of the time, "less than one round-trip trade per year", maximum drawdown 42.24 % vs 83.66 %; taxes, commissions and slippage excluded. | [5] | PDF pp. 22–24 | working-paper | low |
| 9 | Long-history moving-average rules on the DJIA (1896 to 2018) had Sharpe 0.42 to 0.53 vs 0.25 for buy and hold and maximum drawdown about 40 % to 46 % vs 89.19 %; with 0.05 % per trade the MA results are "virtually identical"; results survive a reality-check bootstrap. | [9] | Table 1 (PDF p. 26), section 6.1 (p. 15) | working-paper | medium (with #8, #10, #12 rows: several consistent working papers) |
| 10 | Weekly DJIA, 120 years: buy-and-hold Sharpe "≈ 0.26", trend rule 0.35 to 0.45 "if transaction costs are ignored"; the first-lag autocorrelation of weekly returns changed from 0.05 before 1975 to −0.04 after. | [10] | Section 3.1.2 (PDF p. 10), conclusion (PDF p. 18) | working-paper | low |
| 11 | Reported performance of moving-average and time-series momentum timing "contains a considerable data-mining bias and ignores important market frictions"; out of sample with realistic costs it is "highly overstated". | [6] | Abstract | abstract | medium |
| 12 | Glabadanidis's reported 3–7 % a year after costs for MA timing was due to look-ahead bias; without it the MA strategy is "statistically indistinguishable" from buy and hold. | [7], [8] | Abstracts | abstract | medium |
| 13 | On DJIA 1897 to 2011 an investor "would never have been able to select ex ante the future best-performing rules"; even in-sample the performance "is completely offset by the introduction of low transaction costs"; rules did poorly in 1997 to 2011. | [13] | Abstract (PDF p. 3), p. 20 | peer-reviewed | medium |
| 14 | Equity premium predictors published after 2008: "More than one-third ... no longer have empirical significance even in-sample. Of those that do, half have poor out-of-sample performance." | [14] | Abstract, p. 3490 | peer-reviewed | high (with #1, #13 rows: independent out-of-sample evidence that market-timing signals decay) |
| 15 | Trend-following overlays on multi-asset portfolios (1994 to 2015) gave higher Sharpe ratios and much lower drawdowns than equally weighted buy and hold; "no transactions costs are deducted". | [12] | Abstract; section 3 (Table 1 discussion) | peer-reviewed (accepted manuscript) | medium |
| 16 | Own backtest, US market (CRSP value-weighted, USD, before tax, 10 bps per switch): 1927 to 2026-10 SMA10 9.60 % vs 10.25 % a year (Sharpe 0.54 vs 0.45, max DD 43.1 % vs 83.7 %, 1.47 switches a year); after publication 2007 to 2026-10: 9.18 % vs 10.94 % (Sharpe 0.73 vs 0.64, max DD 18.1 % vs 50.3 %); 2009-07 to 2026-10: 10.10 % vs 14.94 % (Sharpe 0.79 vs 0.92). TSMOM12 is similar. | [16] | `data/timing_backtest_cost10bp.txt` | own | low |
| 17 | At equal volatility, SMA10 beat a static equity/T-bill mix by 1.2 points a year 1927 to 2026 and 1.0 point 2007 to 2026, but lost 1.7 points 2009-07 to 2026-10: its value is crash protection, concentrated in a few episodes. | [16] | `data/static_mix.txt` | own | low |
| 18 | SMA10 positions last a median of 8 months and only 7 % last more than 36 months; in 2007 to 2026 three of 20 years had two exits. The Czech exemptions need either more than 3 years of holding or yearly gross proceeds of at most 100 000 CZK. | [16], [17] | `data/exits_per_year.txt`; Act 586/1992 s. 4(1)(t), (u), version 157 | own (holding periods); primary (law) | low (holding periods), high (law) |
| 19 | Trading 212 Invest: "Trading commission: Free", FX fee 0.15 %; at 1 to 2 round trips a year the cost drag in `benchmark.py` is 0.10 % to 0.20 % a year and at 1 round trip the break-even gross return is 6.84 % (1 year) and 6.91 % (3 years) against the 7 % scenario for 2 000 to 50 000 CZK; at 2 round trips and 50 000 CZK over 3 years it is 7.77 % (tax cliff). | [18], own | Fees article; `data/grid_t212_eur.txt` | primary (fees); own (model) | high (fees), low (model) |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the devil's advocate had to find, and what turned up
The target was the lean "passive default; an active strategy is unlikely to beat the benchmark".
To overturn it, the run needed credible evidence that a rule with 12 or fewer round trips a year
on one broad equity index adds 1 to 5 points a year net. The strongest candidates were:

1. **Moving-average timing (Faber 10-month SMA, 200-day rules).** The best pro evidence is a
   century of US data with higher Sharpe ratios and halved drawdowns (#8, #9, #10), and one
   peer-reviewed claim of 3–7 % risk-adjusted a year after costs (Glabadanidis), which a later
   peer-reviewed note traced to look-ahead bias (#12). The pro studies are in-sample over the
   full history, mostly exclude costs and taxes, and none shows a **return** edge after the
   rule's publication. Data-snooping studies find that the best rules could not be picked in
   advance and that short-window rules die with costs (#11, #13); the weekly autocorrelation
   that short rules feed on changed sign after 1975 (#10).
2. **Time-series momentum.** The famous evidence (#4, #5) is for diversified long-short
   futures portfolios with volatility scaling. Applied to one asset without scaling, it is close
   to buy and hold (#6, #7). The futures version is not open to this user (run 1200: futures and
   CFDs out of the test phase).
3. **Volatility targeting.** It raises the in-sample Sharpe ratio of US equities (#3) but needs
   leverage and daily trading; in real time the market-factor version did not beat the plain
   market (#2). With 12 or fewer round trips and no leverage it cannot be implemented as tested.

My own replication with Ken French data (#16) fits the pessimistic side: in every period the
rules earned less than buy and hold, by 0.4 to 0.7 points over the full century, about 2 points
after 2007 and about 5 points after mid-2009, while their drawdowns were much smaller. Faber's
reported return advantage (#8) did not appear in the CRSP total-return data over 1927 to 2026
(differences: index, start date, cash proxy); I did not try to reconcile it.

**Verdict on the target: it survives.** There is no credible evidence for a 1 to 5 point return
edge. There is medium evidence for a risk benefit (drawdown about halved, Sharpe equal or up to
about 0.1 higher), which is the right frame for any such rule.

### Does the risk benefit matter for this user?
The benchmark is 100 % equity, and D1 compares final money after costs and tax. On that measure
the rule loses in expectation. It wins only for an investor who would otherwise hold less equity
or sell in a crash: at equal volatility it beat a static equity/cash mix by about 1 point a year
in samples that include 1929 or 2008, and lost 1.7 points in the 2009 to 2026 bull market (#17).
Whether Martin values a smaller drawdown more than about 1 point a year of expected return is a
preference, not a research question (see Questions for the user).

### Czech tax
Buy and hold of VWCE becomes tax-free after more than 3 years (s. 4(1)(u)). A timing rule
almost never holds that long (median 8 months, #18), so gains are tax-free only while the year's
gross sale proceeds stay at or below 100 000 CZK (s. 4(1)(t)). At 2 000 to 50 000 CZK with one
exit a year that holds; at 50 000 CZK a two-exit year, or at 100 000 CZK any exit after a gain,
makes all that year's gains taxable at 15 %. `benchmark.py` shows the effect: at 100 000 CZK
over 3 years the break-even rises from 6.91 % to 7.67 % at one round trip (`data/grid_t212_eur.txt`).

### Strategy evidence checklist (PROTOCOL 4.4) for "trend timing of one equity index ETF"
1. Sample: US indices 1880s to 2026 (S&P 500, DJIA, CRSP), multi-asset 1994 to 2015; almost
   nothing on a global index in EUR or CZK.
2. Out-of-sample: yes in [6], [7], [1], [13] and my post-2007 split; all negative or neutral for
   return.
3. Costs: excluded in [5], [10], [12]; 0.05 % in [9]; 1 bp in [11]; 10 bps per switch in #16.
   At Trading 212 the cost is negligible at 1 round trip a year (#19).
4. After publication (Faber 2007, MOP 2012): 2007 to 2026 −1.8 to −2.0 points a year in return,
   Sharpe +0.09 (SMA10) or −0.01 (TSMOM12) (#16).
5. Replication: yes, many; the replications agree on lower drawdown and disagree on return.
6. Data snooping: addressed in [9] (reality check, supports risk benefit) and [13], [6], [7]
   (against profitability).
7. EU retail access: yes, long/cash on a UCITS ETF needs no leverage or shorting; daily data
   only (end-of-month signals).
8. Account sizes: feasible at all four sizes at Trading 212 (no minimum fee); the fixed costs of
   run 1800 (server, data) are avoidable with an end-of-month rule run by hand or a cheap job.
9. Net against the benchmark: below it in expectation (see 10); the tax cliff hurts at
   100 000 CZK.
10. Return over time. Gross return relative to a 7 % benchmark scenario: pessimistic 5.0 %
    (post-publication shortfall of about 2 points), base 6.4 % (century shortfall of about
    0.6 points), optimistic 7.5 % (Faber-like +0.5, not seen in my data), volatility 11 % (about
    two thirds of the market's), 1 round trip a year, position fraction 1, max drawdown about
    half of the index (18 % to 43 % in #16). `--project` (`data/projection_trend_timing.txt`):
    after 10 years 2 000 CZK becomes 3 217 / 3 673 / 4 072 CZK against 3 864 CZK for the
    benchmark; 50 000 CZK becomes 80 431 / 91 833 / 101 791 against 96 602; 100 000 CZK becomes
    150 997 / 169 483 / 185 410 against 193 204 (the tax cliff makes even the optimistic case
    trail). Share of simulated paths above the benchmark after 10 years: 25 % / 40 % / 52 %
    (2 000 to 50 000 CZK) and 15 % / 27 % / 40 % (100 000 CZK). Confidence low. The tool does not
    model the benchmark's volatility, so it does not show the rule's one real benefit.

### Counter-arguments and limitations
- The strongest case for the rule is crash protection: a 2008-type crash early in the scaled
  phase would cost the benchmark 50 % or more; the rule would likely have lost 18 % (#16). One
  or two such episodes decide the whole comparison, so the historical evidence is statistically
  thin in either direction.
- My backtest is US market data in USD, not VWCE in CZK. CZK appreciation and the global mix
  could change levels, though not the post-publication pattern, which shows up in every study.
- `benchmark.py` does not charge TER on the active strategy and treats the benchmark as
  riskless; both favour the active side slightly in the return comparison and hide its risk benefit.
- Pro sources [9], [10] are working papers; [3] is a third-party copy; four sources were
  abstract only, so no claim here exceeds medium except #14 and the fee and law facts.

### Deviations from the pre-registration
- The prior is confirmed, including the expected shape (risk benefit, no return edge).
- Added, not planned: own backtest on Ken French data, a static-mix comparison and an exit-count
  calculation for the tax rules, because no study tested the post-publication period or the
  Czech tax setting directly.
- Not opened: Moreira and Muir (2017), Sullivan, Timmermann and White (1999), Rink et al. (2023,
  the publisher's page needs JavaScript) and SSRN copies (403). Their content enters only through
  the citing papers above.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 market factor Sharpe 0.51 vs 0.42, p 0.30; real time 0.42 vs 0.46 | [1] PDF downloaded again, Table 1 Panel C and Table 5 Panel A rows | "0.09" and "−0.04" identical to `data/sources.md` | None |
| #13 rules offset by low costs, not selectable ex ante | [13] accepted version downloaded again, abstract | Wording identical | None |
| #16 own backtest | Re-ran `timing_backtest.py` with 0 and 10 bps cost | Same figures; without costs SMA10 still trails buy and hold in every period (−0.49 points 1927 to 2026, −1.60 points 2007 to 2026, `data/timing_backtest_nocost.txt`) | None |
| Caps (4.3) | All rows | Abstract and copy rows at most medium; working-paper rows low alone, #9 medium only with three consistent rows; #14 high names independent rows #1 and #13 | None |

Extra counter-evidence search after drafting: "trend following timing equity index outperforms
buy and hold after costs post-publication evidence 2020 2024 journal". It returned the AQR
"Trends Everywhere" paper (multi-asset futures, not single-index), a PLOS ONE 2022 study of four
indices (snippet: trend rules help avoid downside risk but trail buy and hold in persistent
uptrends; its page could not be parsed, so it is not cited), Rink et al. 2023 (already a lead;
snippet says past-best rules do significantly worse than buy and hold out of sample) and arXiv
replications of industry-trend strategies. Nothing supports a return edge; the verdict stands.

## Implications for EvilTrade
- **D1 (go / no-go):** the passive default survives its first negative-direction challenge.
  A low-turnover timing rule on the benchmark ETF should be framed as an optional
  **risk overlay** (smaller crashes for about 0.5 to 2 points a year less expected return), not as
  the "active strategy with documented edge" that D1 asks for. No candidate for the active
  branch was found here.
- **D3 (horizon):** position frequency remains the only cost-feasible active horizon; this run
  adds that, at that frequency, the documented single-index rules do not beat buy and hold in
  return.
- **D5 (strategy type):** if an overlay is ever built, a simple rule (end-of-month SMA10 or
  12-month momentum, long/cash) is as good as any documented one; complexity is not supported.
- **D7 (tax):** any timing overlay forfeits the 3-year exemption; keep yearly gross proceeds at or
  below 100 000 CZK.
- Benchmark comparison: break-even at 1 round trip is within about 0.2 points of the benchmark
  for 2 000 to 50 000 CZK, but the evidence points to a 0.5 to 2 point shortfall.

**Questions for the user:** Would you accept about 0.5 to 2 percentage points a year lower
expected return in exchange for roughly halving the worst loss (for example about −20 % to
−45 % instead of −50 % to −58 %)? If yes, a once-a-month trend overlay on the benchmark ETF is
a sensible "bot"; if no, plain buy and hold remains the default.

## Open questions
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Strategies | D1, D5 | P2 | Does a long/cash 10-month SMA or 12-month momentum rule on a global index (MSCI ACWI or FTSE All-World, in EUR and CZK, 1999 to 2026) show the same pattern as the US (lower return, about half the drawdown), using official index provider month-end levels?
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Backtesting and data | D1, D6 | P3 | Should `benchmark.py` charge the fund TER on the active strategy while invested and model the benchmark's volatility, so that risk overlays can be compared on drawdown and not only on mean return (adds to user question U-3)?
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Risk management | D1 | P3 | Is there peer-reviewed evidence that rule-based de-risking reduces retail investors' behaviour gap (selling after crashes), which would be the main argument for a trend overlay for this user?

## Sources
1. Cederburg, S., O'Doherty, M. S., Wang, F., Yan, X. S., "On the performance of volatility-managed portfolios", Journal of Financial Economics 138 (2020) 95–117, https://www.lehigh.edu/~xuy219/research/COWY.pdf (co-author's page, publisher layout), accessed 2026-12-11, full text.
2. Moskowitz, T. J., Ooi, Y. H., Pedersen, L. H., "Time series momentum", Journal of Financial Economics 104 (2012) 228–250, https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf (co-author's page, publisher layout), accessed 2026-12-11, full text.
3. Hurst, B., Ooi, Y. H., Pedersen, L. H., "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1), Fall 2017, https://fairmodel.econ.yale.edu/ec439/hurst.pdf, accessed 2026-12-11, third-party copy (original: https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing). Exhibit tables are images; only text was used.
4. Huang, D., Li, J., Wang, L., Zhou, G., "Time series momentum: Is it there?", Journal of Financial Economics 135(3) (2020) 774–794, https://ideas.repec.org/a/eee/jfinec/v135y2020i3p774-794.html, accessed 2026-12-11, abstract only (core.ac.uk and SMU copies returned 403 / bot challenge).
5. Faber, M. T., "A Quantitative Approach to Tactical Asset Allocation", Journal of Wealth Management (2007), 2013 update, https://mebfaber.com/wp-content/uploads/2016/05/SSRN-id962461.pdf (author's site), accessed 2026-12-11, full text (working-paper update).
6. Zakamulin, V., "The real-life performance of market timing with moving average and time-series momentum rules", Journal of Asset Management 15(4) (2014) 261–278, https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html, accessed 2026-12-11, abstract only.
7. Zakamulin, V., "Revisiting the Profitability of Market Timing with Moving Averages", International Review of Finance 18(2) (2018) 317–327, https://econpapers.repec.org/RePEc:bla:irvfin:v:18:y:2018:i:2:p:317-327, accessed 2026-12-11, abstract only.
8. Glabadanidis, P., "Market Timing With Moving Averages", International Review of Finance 15(3) (2015) 387–425, https://econpapers.repec.org/RePEc:bla:irvfin:v:15:y:2015:i:3:p:387-425, accessed 2026-12-11, abstract only.
9. Ergun, L. M., Molchanov, A., Stork, P. A., "Risk-Adjusted Returns and Loss Avoidance in Technical Trading Rules", working paper, September 2019, https://lerbyergun.github.io/Files/Papers/TechTradingStrategy.pdf (author's page), accessed 2026-12-11, full text.
10. Ferreira, F. F., Silva, A. C., Yen, J.-Y., "Detailed study of a moving average trading rule", arXiv:1907.00212 (2019), https://arxiv.org/pdf/1907.00212, accessed 2026-12-11, full text.
11. Harvey, C. R., Hoyle, E., Korgaonkar, R., Rattray, S., Sargaison, M., Van Hemert, O., "The Impact of Volatility Targeting", Journal of Portfolio Management 45(1) (2018) 14–33, https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf (author's page, publisher layout), accessed 2026-12-11, full text.
12. Clare, A., Seaton, J., Smith, P. N., Thomas, S., "The Trend is Our Friend: Risk Parity, Momentum and Trend Following in Global Asset Allocation", Journal of Behavioral and Experimental Finance 9 (2016) 63–80, https://eprints.whiterose.ac.uk/id/eprint/94215/1/Multi_Asset_Paper_v11.2.docx (University of York repository, version December 2015), accessed 2026-12-11, full text (accepted manuscript).
13. Bajgrowicz, P., Scaillet, O., "Technical trading revisited: False discoveries, persistence tests, and transaction costs", Journal of Financial Economics 106(3) (2012) 473–491, https://archive-ouverte.unige.ch/unige:79889 (accepted version), accessed 2026-12-11, full text.
14. Goyal, A., Welch, I., Zafirov, A., "A Comprehensive 2022 Look at the Empirical Performance of Equity Premium Prediction", Review of Financial Studies 37 (2024) 3490–3557, https://www.ivo-welch.org/research/journalcopy/goyal2024comprehensive.pdf (author's site, open-access journal copy), accessed 2026-12-11, full text.
15. Kim, A. Y., Tse, Y., Wald, J. K., "Time series momentum and volatility scaling", Journal of Financial Markets 30 (2016) 103–124, https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124, accessed 2026-12-11, abstract only.
16. Kenneth R. French Data Library, "Fama/French 3 Factors" monthly (file created from the 202610 CRSP database), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-11, official page (data; raw file not stored in the repository).
17. Act No. 586/1992 Coll., on Income Taxes, s. 4(1)(t) and (u), version 157 (valid 2026-08-01 to 2026-12-31), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-11, official page (law text).
18. Trading 212, "What are the fees in the Invest, ISAs, and SIPP?", https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs, accessed 2026-12-11, official page.

Leads not accessed: Rink, K. et al. (2023), Financial Markets and Portfolio Management, https://link.springer.com/article/10.1007/s11408-023-00433-2 (JavaScript challenge); Moreira, A., Muir, T., "Volatility-Managed Portfolios", Journal of Finance 72(4) 2017; Sullivan, Timmermann, White, Journal of Finance 54(5) 1999; Zakamulin, SSRN 2677212 (403); core.ac.uk copy of [4] (403); SG Trend Index history (multi-asset futures, not accessible to the user).

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #2, #13, #16 (backtest re-run on the same Ken French file: identical output) and, at random, #12 and #19: four confirmed, #19 partly. The fee facts of #19 are confirmed, but its break-even figures (6.84 %, 6.91 %, 7.77 %) come from `tools/benchmark.py` before the benchmark/strategy cost split of 2026-12-11; with the tool as of this review's start they are 6.91 % (1 year), 6.94 % (3 years) and 7.80 % (2 round trips, 50 000 CZK, 3 years), and with the verified spreads adopted tonight 6.87 % at 1 round trip (`../20261211T2100_Daily-Review/data/benchmark_rerun.txt`). No conclusion changes. The question for the user is carried into DECISIONS.md as U-6.
