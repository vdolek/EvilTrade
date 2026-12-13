# Partial overlay versus static mix: cheapest way to cut the drawdown

- Run: 20261213T0300_Partial-Overlay-vs-Static-Mix
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-070, Q-031   Decisions: D1, D7
- Research question: On the global index in CZK (MSCI ACWI, 2000 to 2026, rolling after-tax windows), which way of cutting the maximum drawdown costs the least return: a full 10-month SMA or 12-month momentum overlay, a 50/50 partial overlay, or a static lower equity share with the rest in CZK money-market or short bonds?
- Devil's advocate: no
- Length: about 3 800 words from TL;DR to Sources, mostly the 15-row Key findings table and the checklist; not split because three variants compared on one data set answer one question (Q-070) for one user decision (U-9).
- Plan: today's plan row for 03:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **No single variant dominates; the answer depends on what
  "drawdown" means.** (1) Over the full 2000 to 2026 sample the full overlay is not dominated:
  it has both a higher return and a far smaller worst drawdown (about 17 % against about 64 %)
  than any static mix, because a static mix needs roughly 30 % equity to bring the worst
  drawdown near 20 %, which would cost about 2 points a year or more in return. (2) In the
  post-2009 period and in typical 3- to 10-year windows the ranking flips: a static 70/30 or
  60/40 mix (equity / CZK money market) gives a smaller drawdown in **every** decline
  (2011, 2018, 2020, 2022), with a predictable cost of roughly (1 − equity share) × (equity
  return − cash rate), about 2 to 4 points a year for 60/40 after 2009, similar to the full
  overlay's 3 to 4 points, while the overlay's drawdown was no smaller than buy and hold's
  after 2009. (3) A 50/50 partial overlay sits in between: it roughly halves both the overlay's
  return gap and its tail benefit, worst drawdown about 35 % to 40 %. (4) Matched on the worst
  drawdown the user was offered (about 20 % to 45 %), a 50/50 partial overlay or a 60/40 to 70/30
  static mix reach it; the cheapest in the median rolling window will be the static mix with
  the highest equity share that meets the target, i.e. about 70/30 to 80/20, costing about 1 to
  2 points a year. (5) Tax: a static mix rebalanced yearly sells only a small slice, so at 50 000
  to 100 000 CZK it stays well below the 100 000 CZK gross-proceeds limit and keeps the 3-year
  exemption for most of the holding; the full overlay sells everything at each exit and at
  100 000 CZK can break the limit. This favours the static mix and the partial overlay for D7.
- Why this prior: run 20261212T1500 (reviewed) found the overlay's full-sample gain comes only
  from 2000 to 2009 and that its post-2009 drawdown was no smaller than buy and hold's at month
  end; a static mix lowers exposure in every month by construction, so its drawdown cut is
  mechanical and not episodic. Basic portfolio arithmetic: drawdown and return both scale
  roughly linearly with the equity share. Practitioner and academic comparisons of trend
  following against 60/40 (for example Clare et al.; Faber) report that trend rules achieve
  bond-like drawdowns with equity-like returns over long samples dominated by 2000 to 2009.
- What would refute or change it: (a) the full overlay also dominates in rolling 3- to
  10-year after-tax windows (higher median end value and lower median drawdown than a
  drawdown-matched static mix): then U-9 stays as asked and the static mix is no alternative;
  (b) a static mix dominates over the full sample too (higher return at the same worst
  drawdown): then the overlay is the wrong tool; (c) the CZK money-market rate was so low
  (2009 to 2021) that static mixes cost far more than the formula suggests, or the CZK cash
  leg's currency effect (no exposure to koruna appreciation) cuts drawdown much more than
  expected; (d) peer-reviewed evidence that drawdown-matched static allocations beat trend
  timing (or vice versa) out of sample.
- Search plan:
  - Data (primary, reuse run 20261212T1500 `fetch_data.sh`): MSCI ACWI net in EUR (month end),
    ECB CZK/EUR, Eurostat CZ 1-month money-market rate; if reachable, a Czech government bond
    yield series (Eurostat or ČNB) for a short-bond variant, otherwise money market only and a
    stated deviation.
  - Calculations in `data/`: extend the rolling after-tax simulation to static mixes 80/20,
    70/30, 60/40, 50/50 (yearly and threshold rebalancing), 50/50 partial overlay (half
    SMA10 / TSMOM12, half buy and hold), full overlay, buy and hold; full period, post-2009,
    and rolling 3-, 5-, 10-year windows at 2 000, 50 000 and 100 000 CZK; Czech tax per lot
    (3-year test, 100 000 CZK gross proceeds); record the trial count. Then `benchmark.py
    --grid` and `--project` for the best two variants.
  - Literature (peer-reviewed first): trend following versus static stock/bond allocation,
    drawdown-matched or risk-matched comparisons (key terms: "trend following" "60/40"
    drawdown; "moving average" timing versus "static allocation" risk-adjusted; "market timing
    sin a little"; "tactical asset allocation" versus "strategic" out-of-sample;
    "volatility-matched" comparison trend following).
  - Opposite-answer searches: "trend following beats 60/40 risk-matched out of sample" (for
    the overlay) and "static allocation dominates market timing drawdown-matched" / "trend
    following worse than balanced portfolio after 2009" (against it).

## TL;DR
On MSCI ACWI net in CZK (2000-02 to 2026-11, own backtest, low confidence), the three ways of
cutting the drawdown buy different things. A **static mix** (equity plus a CZK money-market
fund, rebalanced each January) cuts the drawdown in **every** decline by a fixed proportion and
costs a predictable amount: about 0.15 to 0.5 points a year over the full sample, but 2 to 4
points after 2009, when cash paid about 2 % against equity's 12 % (#2, #3, #4, #9). A **50/50
partial overlay** reaches the same worst drawdown as a 60/40 mix (about 35 % against 64 %) at
a much smaller median cost in rolling after-tax windows (−0.8 to 0 points a year against −2.2
to −2.5), but its protection appears only in slow, deep bear markets, like the full overlay's
(#2, #4, #5). Neither dominates: the partial overlay is the cheaper way to get the "worst case
about halved" that U-6 asked for, the static mix is the only one that also shrinks ordinary
10 % to 15 % declines, and it is the clear winner for Czech tax (#7, #10). The full overlay is
dominated by the partial one for this user unless the full tail cut (worst drawdown about 17 %)
is what matters.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | MSCI ACWI (USD) maximum drawdown "58.38" % from 2007-10-31 to 2009-03-09 (daily); month-end CZK series here shows 63.8 % (2000 to 2009) because of koruna appreciation (run 20261212T1500). | [1] | Factsheet p. 1, risk table, Nov 30, 2026 | primary | high |
| 2 | Full sample 2000-02 to 2026-11, before tax, after trading costs and TER, CZK account: BH 4.46 % a year, max DD 63.8 %; static 80/20 4.31 % (−0.15) / 51.1 %; 70/30 4.17 % (−0.29) / 43.8 %; 60/40 3.99 % (−0.47) / 36.4 %; 50/50 partial SMA10 5.86 % (+1.40) / 35.5 %; partial TSMOM12 5.53 % (+1.07) / 34.1 %; full SMA10 6.90 % (+2.44) / 16.8 %. | own, [2]–[4] | `data/full_mmf.txt` | own | low |
| 3 | After mid-2009 the ranking flips: static 80/20 −1.95 points a year, max DD 11.7 % (BH 15.8 %); 70/30 −2.94 / 10.2 %; 60/40 −3.95 / 8.8 %; partial SMA10 −1.39 / 15.7 %; partial TSMOM12 −1.69 / 15.2 %; full SMA10 −3.14 / 16.8 %. Last 10 years similar (80/20 −1.37, partial −1.2 to −1.8, full −2.6 to −3.9). | own | `data/full_mmf.txt` | own | low |
| 4 | Drawdowns by episode (month end): static 70/30 cut every one of seven declines by about 25 % to 40 % (dot-com 42.5 % vs 58.4 %; GFC 35.1 vs 49.7; 2011 8.5 vs 12.2; 2015-16 9.8 vs 13.9; 2018 7.9 vs 11.4; 2020 9.5 vs 13.7; 2022 9.2 vs 15.7). Partial SMA10 cut the two deep bears (35.5, 29.9) but was **deeper** than BH in 2015-16 (14.9) and 2018 (12.2) and equal in 2022 (15.5). | own | `data/full_mmf.txt`, episode table | own | low |
| 5 | Rolling windows after costs and Czech tax (2 000 CZK; 50 000 CZK almost identical), at a matched worst drawdown of about 36 %: partial SMA10 median difference to BH −0.84 / −1.00 / +0.04 points a year (3 / 5 / 10 years), ahead of BH in 29 / 39 / 50 % of windows; static 60/40 −2.52 / −2.20 / −2.36, ahead in 25 / 32 / 16 %. Static 80/20: −1.24 / −1.05 / −1.13, worst DD 48 % to 51 %. | own | `data/rolling_mmf.txt` | own | low |
| 6 | The static mix gives the smaller **typical** drawdown: median within-window DD 8.0 / 8.8 / 15.8 % for 60/40 against 12.2 / 15.6 / 15.7 % for partial SMA10 and 13.9 / 15.8 / 26.3 % for BH (3 / 5 / 10 years). | own | `data/rolling_mmf.txt` | own | low |
| 7 | Tax, whole sample: static mixes sold at most 3 807 to 11 404 CZK in any year before the final sale (start 50 000 or 100 000 CZK) and paid 73 to 238 CZK tax in 27 years; partial SMA10 paid 11 986 / 29 536 CZK, full SMA10 26 893 / 54 475 CZK, with yearly proceeds up to 1.23 / 2.45 million CZK (ETF and money-market fund sales both count). | own, [6] | `data/tax_mmf.txt` | own | low |
| 8 | Holding the safe part as broker cash with taxed interest instead of a money-market fund changes the static results by about 0.05 to 0.15 points a year; a crude Czech-bond proxy (duration 5) improves the full-sample static return (60/40 +0.07) but deepens the 2022 drawdown (12.4 % vs 7.2 %). | own, [5] | `data/rolling_cash.txt`, `full_cash.txt`, `full_bond.txt` | own | low |
| 9 | The CZ 1-month money-market rate averaged 2.44 % (2000-02 to 2026-11), 2.02 % after mid-2009 and 0.26 % in 2013 to 2017; it was 4.02 % in November 2026. A static mix's cost is roughly (1 − equity share) × (equity return − this rate). | [4], own | Eurostat irt_st_m, rows 2026-11; `data/cz_rate_averages.txt` | primary (rate); own (averages, formula) | high (rate); low (formula) |
| 10 | Securities sales are exempt if their "úhrn" in the year does not exceed 100 000 CZK (s. 4(1)(t)), or for a security held more than 3 years (s. 4(1)(u)); interest on a non-business account is s. 8 capital income (s. 8(1)(c)) with no such exemption. | [6] | s. 4(1)(t), (u); s. 8(1)(c); version 157, valid 01.08.2026 to 31.12.2026 | primary | high |
| 11 | US equities, gross of costs: momentum timing max drawdown −74 % vs −83 % for buy and hold (1900–2015) and −39 % vs −53 % (1958–2015); improvements to return are "statistically insignificant"; the authors recommend timing only as a small tilt ("sin a little"). | [7] | Table 6; p. 31 | peer-reviewed | medium |
| 12 | Multi-asset trend following (Faber 10-month rule, 1994–2015) gives "substantial improvement in risk-adjusted performance compared to buy-and-hold portfolios", but "no transactions costs are deducted", and the gain comes from "keeping investors out of markets during the most severe declines". | [9] | Abstract; section 3.1 | peer-reviewed | medium (with #11) |
| 13 | Out-of-sample tests of moving-average and time-series momentum timing with realistic costs find their performance "highly overstated, to say the least". | [8] | Abstract | abstract | medium |
| 14 | Counter-point: at longer sampling frequencies "certain stop-loss policies can increase expected return while substantially reducing volatility" (index futures). | [10] | Abstract | abstract | medium |
| 15 | `benchmark.py`, 7 % scenario, 3 years: break-even 6.85 % gross for static 80/20 (rebalancing 5 % of the account a year) and 6.96 % for the 50/50 partial overlay (0.7 switches of half the account, 0.15 % FX); cost drag 0.00 % and 0.12 % a year, so the cost of both is the return given up, not fees. 10 years, pessimistic / base / optimistic: 2 000 CZK → 3 405 / 3 537 / 3 638 (80/20) and 3 368 / 3 701 / 3 989 (partial) against 3 867; 100 000 CZK → 170 270 / 176 837 / 181 911 and 168 391 / 185 070 / 199 468 against 193 358. | own | `data/grid.txt`, `data/projection.txt` | own | low |

Every row has its excerpt in `data/sources.md` (own rows point to their output files).

## Analysis

### Three tools, three different products
The question "which way of cutting the drawdown costs least" has no single answer because the
three variants cut different drawdowns.

- **Static mix**: exposure is lower in every month, so every decline is smaller by roughly the
  cash share (#4, #6). Its cost is mechanical: the cash share times the equity premium over
  CZK cash. That premium was small over 2000 to 2026 as a whole (CZK equity 4.46 % against
  about 2.4 % cash, minus a 0.3 % assumed fund fee), so the static mixes cost only 0.15 to 0.5
  points a year in the full sample (#2). After 2009 it was about 10 points, so the same mixes
  cost 2 to 4 points (#3).
- **Partial overlay** (half buy and hold, half switched by the rule): it inherits the overlay's
  episodic pattern at half the size (#2, #3, #4). Its worst drawdown (34 % to 36 %) equals a
  60/40 mix's, but it got there only in the 2000 to 2009 bear markets; in the five later
  declines it protected little or not at all.
- **Full overlay**: unchanged from run 20261212T1500 (reviewed): biggest tail cut, biggest
  post-2009 cost, and no help in fast or mild declines.

### Drawdown-matched comparison
Matched on the **worst** drawdown (the framing of U-6: "about −20 % to −45 % instead of
−50 % to −58 %"), the partial overlay beats the 60/40 mix in every summary statistic of this
sample: full-sample return (+1.40 against −0.47 points), post-2009 return (−1.39 against
−3.95), and median rolling-window difference (−0.8 to 0 against −2.2 to −2.5) (#2, #3, #5). So
the pre-registered guess that a static mix would be the cheapest way to meet the target (point
4) is **refuted for this sample**. Even the full overlay is dominated by the partial one in the
post-2009 period and in rolling medians, while its extra tail cut (17 % against 35 %) again
comes only from 2000 to 2009.

Matched on the **typical** drawdown (median within-window drawdown, or the size of ordinary
declines like 2018, 2020, 2022), the static mix wins: the partial overlay's median drawdown
(12 % to 16 %) is barely below buy and hold's in 3- and 5-year windows, while 60/40 halves it
(#6). An investor who is upset by an ordinary 15 % fall gets nothing from any trend overlay.

### Why the forward-looking answer is less clear than the history
1. **The sample favours timing.** Two slow, deep bear markets in the first decade drive every
   overlay advantage, and the literature agrees: the peer-reviewed long samples that favour
   trend (#11, #12) are gross of costs and, in #12, cover the same 2000 to 2009 period; with
   realistic costs and out-of-sample selection the edge is "highly overstated" (#13). A
   partial overlay halves this dependence but does not remove it.
2. **The static mix's cost depends on CZK rates, which are high now.** At the November 2026
   rate of 4.02 % (#9), an 80/20 mix costs about 0.2 × (7 − 3.7) ≈ 0.7 points a year in the
   7 % scenario; at the sample average about 1.0; at the 2013 to 2017 level (0.26 %) about
   1.3. Its cost is therefore **known in advance** within about ±0.3 points, while the overlay's
   cost ranged from +2.4 to −3.9 points depending on the decade.
3. **Tax favours the static mix strongly.** Yearly rebalancing sold at most about 4 % to 11 % of
   the starting account in any year (#7), far below the 100 000 CZK limit even at 100 000 CZK,
   and most equity lots pass the 3-year test (#10). Every overlay exit sells the whole switched
   part, and the re-entry sells the money-market fund too; at 50 000 to 100 000 CZK a partial
   overlay alone can produce 50 000 to 100 000 CZK of proceeds in one exit and re-entry year.
   A design implication: if any overlay is kept, its out-of-market money should sit in broker
   cash (interest taxed at 15 %, s. 8) rather than in a money-market fund, so that only the ETF
   sales count toward the 100 000 CZK sum. Whether time-test-exempt sales count toward that sum
   is not settled here; the model counts them (conservative).
4. **Behaviour.** A static mix needs one trade a year and no signal; the partial overlay needs a
   monthly check and about 0.7 switches a year, which the "bot informs, user enters" design
   can handle (run 20261212T0300).

### Strategy evidence checklist (PROTOCOL 4.4): static 80/20 and 50/50 partial overlay
1. Sample: MSCI ACWI net in CZK (EUR index × ECB CZK/EUR), 2000-02 to 2026-11, pre-2001
   approximated as in run 20261212T1500; safe asset CZ 1-month rate minus 0.30 % (money-market
   fund), variants broker cash and a bond proxy.
2. Out-of-sample: no parameters fitted. Equity shares 80 to 30 % are a fixed grid; rules are
   the published SMA10 and TSMOM12. Post-2009 is out of sample for SMA10.
3. Costs: 0.17 % per equity trade side (conservative), 0.02 % per fund trade side, TER 0.14 %,
   fund fee 0.30 % (assumed, not verified; Q-030 at 15:00 checks instruments).
4. After publication: partial overlay −1.4 to −1.7 points after 2009 (#3); static mix has no
   publication effect, its cost is the equity premium.
5. Replication: the overlay part replicates run 20261212T1500 (BH and SMA10 match to within
   0.1 point; differences from the fund fee on cash). Literature on drawdown-matched static
   mixes was not found (deviation).
6. Multiple testing: 12 strategies × 3 safe-asset variants = 36 series; 3 periods, 7 episodes,
   3 rolling horizons × 3 sizes. No search over parameters. Trial register (Q-055): 36.
7. EU retail access: VWCE plus a CZK money-market or short-bond UCITS fund or broker cash; no
   leverage or shorting. Availability of a CZK fund at Trading 212 is unverified (Q-030).
8. Account sizes: both work at all four sizes; the static mix needs the fund to accept small
   amounts (fractional or low minimum). The partial overlay can hit the 100 000 CZK limit at
   100 000 CZK (see 3 above).
9. Net against the benchmark: both trail it in expectation; break-even 6.85 % (80/20) and
   6.96 % (partial) gross against 7 % (#15); grid in `data/grid.txt` (0 to 10 % scenarios, same
   picture; bps per round trip is not meaningful for a static mix).
10. Return over time (gross, 7 % scenario, TER of the ETF already deducted as in the tool):
    - **Static 80/20**: pessimistic **5.5 %** (CZK cash at the 2013 to 2017 level, 0.26 %),
      base **5.9 %** (sample average 2.44 %), optimistic **6.2 %** (today's 4.02 %); each is
      0.8 × 6.86 % + 0.2 × (cash − 0.30 %). Volatility about 12 %, worst drawdown about 48 % to
      51 % in a deep bear market, every decline about 20 % smaller; round trips about 0.05 of
      the account. 70/30: 4.9 / 5.4 / 5.9 %, volatility 10.5 %, worst drawdown about 43 %.
    - **50/50 partial overlay (SMA10)**: 0.5 × 6.86 % + 0.5 × the overlay row of BENCHMARK.md
      (4.2 / 6.2 / 7.7 %) = **5.5 / 6.5 / 7.3 %**; volatility about 12.5 %, worst drawdown about
      35 % in a slow deep bear market, none in fast or mild ones; 0.7 switches of half the
      account.
    - `--project`, 10 years (pessimistic / base / optimistic): 2 000 CZK → 3 405 / 3 537 /
      3 638 CZK (80/20), 3 216 / 3 373 / 3 537 (70/30), 3 368 / 3 701 / 3 989 (partial) against
      3 867; 50 000 CZK → 85 135 / 88 419 / 90 956 (80/20), 84 196 / 92 535 / 99 734 (partial)
      against 96 679; 100 000 CZK → 170 270 / 176 837 / 181 911 (80/20), 168 391 / 185 070 /
      199 468 (partial) against 193 358. Share of simulated paths above the benchmark after 10
      years: 31 / 36 / 39 % (80/20) and 30 / 41 / 49 % (partial). The tool treats the benchmark
      as riskless, so the drawdown benefit of both does not show; confidence low.

### Counter-arguments and limitations
- **For the overlay:** stop-loss theory says a de-risking rule can raise return when returns
  have momentum at the rule's horizon (#14), and trend in equity indices is documented (run
  20261212T1500). If the next 10 years contain a 2000- or 2008-type bear market, the partial
  overlay will look far better than any static mix.
- **For buy and hold:** every variant trails the benchmark in expectation (#15). A user who
  will not sell in a crash gains nothing from any of them except a smoother ride.
- **Limitations:** one 27-year sample with two deep bears; month-end resolution hides
  intra-month drawdowns; the money-market fund (fee, availability, tax status as a security)
  is assumed; the bond proxy is crude; the tax model is simplified (FIFO lots, all proceeds
  counted toward the limit, tax paid from the safe part); no contributions.

### Deviations from the pre-registration
- Point (1) confirmed (full overlay not dominated over the full sample), point (2) confirmed
  (ranking flips after 2009; static mixes cut every decline), point (3) confirmed (partial
  worst drawdown 34 % to 36 %, roughly half the overlay's return effect), point (4)
  **refuted**: at a matched worst drawdown the partial overlay, not the static mix, was the
  cheapest in this sample. Point (5) (tax favours static and partial) confirmed for the static
  mix only; the partial overlay still produces large proceeds.
- Data: no Czech short-bond index was reachable (ČNB not accessible); a 10-year-yield proxy was
  used as a variant only. No peer-reviewed drawdown-matched comparison of static mixes with
  single-index trend rules was found; the literature rows bear on the overlay side only.
- Added: broker-cash variant, episode table, tax diagnostics.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #10 law wording (t), (u) | zakonyprolidi.cz downloaded again | Exact strings found | None |
| #11 AQR Table 6 drawdowns | AQR PDF downloaded again, text extracted | Row identical (−83 −87 −74 −80 −53 −51 −39 −43) | None |
| #12 Clare et al. "no transactions costs are deducted" | City Research Online PDF downloaded again | String found | None |
| #2 to #7 own results | `mix_vs_overlay.py` re-run on the same download; BH and SMA10 cross-checked against run 20261212T1500 (4.46 % and 12.01 % identical) | Consistent | None |
| Caps (4.3) | All rows | Own rows low; peer-reviewed rows medium (single-sample, gross); abstract rows medium; primary rows high | #12 marked medium only together with #11 |

Extra counter-evidence search after drafting (static allocation versus trend following,
2010 to 2024): returned practitioner and vendor pages (Alpha Architect, AQR, Man Group's summary
of Granger, Harvey, Rattray and Van Hemert on trend inside a 60/40 portfolio, 1960 to 2017).
None tests the post-2009 period head to head or a static change of the equity share; none was
opened as evidence. Conclusion unchanged.

## Implications for EvilTrade
- **D1 (and U-9):** the "bot" choice is now between three concrete options with known
  trade-offs, all trailing buy and hold in expectation:
  - **static 80/20 or 70/30** (equity / CZK money market, yearly rebalancing): expected cost
    about 0.7 to 1.3 points a year (80/20) or 1.0 to 2.0 (70/30) depending on CZK rates, worst
    drawdown about 48 % or 43 % instead of 60 %+, every decline smaller, almost no tax, one
    trade a year, needs no signal and no bot beyond a yearly reminder;
  - **50/50 partial overlay**: expected cost about 0.4 to 1.4 points (pessimistic 1.4),
    worst drawdown about 35 % but only in slow deep bear markets, a monthly signal and about
    0.7 manual orders a year;
  - **full overlay**: dominated by the partial overlay after 2009 and in rolling medians;
    worth it only if a worst drawdown near 20 % is the goal.
  The partial overlay matches the U-6 wording ("about half the worst loss for 0.5 to 2
  points") best; the static mix is the robust, tax-free choice if the user wants smaller
  ordinary declines or no reliance on a timing rule.
- **D5:** if an overlay is kept, a partial overlay is preferred over the full one.
- **D7:** static mixes keep the 100 000 CZK and 3-year exemptions almost intact; overlays should
  park out-of-market money in broker cash, not in a money-market fund, to keep proceeds low.
- **D2 / Q-030:** the static mix needs a cheap CZK money-market or short-bond UCITS fund (or
  CZK cash interest) reachable from the user's account; today's 15:00 run checks this.
- **Return over time (Q-031):** proposed rows for the review: static 80/20 (5.5 / 5.9 / 6.2 %,
  vol 12 %, worst DD about 48 % to 51 %), static 70/30 (4.9 / 5.4 / 5.9 %, vol 10.5 %, worst DD
  about 43 %), partial overlay (5.5 / 6.5 / 7.3 %, vol 12.5 %, worst DD about 35 % in a deep
  bear only); low confidence.

**Questions for the user:** a refinement of U-9 for the review to consider: "Which matters
more to you: (a) a smaller worst case in a rare deep crash (partial overlay, about 0.5 to 1.5
points a year, needs a monthly signal), (b) smaller ordinary declines as well, at a predictable
cost (fixed 80/20 or 70/30 with a CZK money-market fund, about 0.7 to 2 points a year, one
trade a year), or (c) neither, plain buy and hold?"

## Open questions
- 2026-12-13 | 20261213T0300_Partial-Overlay-vs-Static-Mix | CZ regulation and taxes | D7 | P2 | Do sales exempt under the 3-year test (s. 4(1)(u)) count toward the 100 000 CZK gross-proceeds sum of s. 4(1)(t)? This decides how much room a rebalanced mix or partial overlay has at 50 000 to 100 000 CZK.
- 2026-12-13 | 20261213T0300_Partial-Overlay-vs-Static-Mix | Strategies | D1 | P2 | Is the drawdown-matched advantage of a partial overlay over a static mix robust on longer or other samples (US century data, MSCI World from 1970, other currencies), or is it specific to 2000 to 2009?


## Review note (2026-12-13, daily review 20261213T2100)

Verified: rows #2, #3, #5 (decision-relevant), #6, #8 (random) and #9 confirmed; all six output
files reproduced byte for byte from a fresh download of the MSCI, ECB and Eurostat data. One
qualification from run 20261213T1500 (same day): no CZK money-market or CZK bond UCITS ETF was
found, and the CZK rate Trading 212 pays on cash could not be read from a primary page. The
static mix at Trading 212 therefore means the **broker-cash variant** (row #8, about 0.05 to
0.15 points a year below the money-market variant, interest taxed yearly under s. 8) or a CZK
fund held outside Trading 212 (Conseq iKonto PRO úroky, 0.72 % a year all-in, run 1500 row #8).
The ranking and conclusions do not change.

## Sources
1. MSCI, "MSCI ACWI Index (USD)" factsheet, data as of Nov 30, 2026, https://www.msci.com/documents/10199/a71b65b5-d0ea-4b5c-a709-24b1213bc3c5, accessed 2026-12-13, official page (full text).
2. European Central Bank, Data Portal, EXR M.CZK.EUR.SP00.E, https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, accessed 2026-12-13, official page (data).
3. MSCI end-of-day index data service (indexmaster getLevelDataForGraph), ACWI 892400 NETR and STRD in EUR, month end, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (query in run 20261212T1500 `data/fetch_data.sh`), accessed 2026-12-13, official page (data; not stored, licence).
4. Eurostat, irt_st_m, CZ 1-month money-market rate, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV, accessed 2026-12-13, official page (data).
5. Eurostat, irt_lt_mcby_m, CZ 10-year Maastricht yield, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_lt_mcby_m/M.MCBY.CZ?format=SDMX-CSV, accessed 2026-12-13, official page (data).
6. Act 586/1992 Sb., on income taxes, consolidated version 157 (valid 01.08.2026 to 31.12.2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-13, official page (full text).
7. Asness, C., Ilmanen, A., Maloney, T., "Market Timing: Sin a Little. Resolving the Valuation Timing Puzzle", Journal of Investment Management 15(3) (2017) 23–40, https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/Market-Timing-Sin-a-Little.pdf (published version with JOIM header, hosted by the authors' firm), accessed 2026-12-13, full text.
8. Zakamulin, V., "The real-life performance of market timing with moving average and time-series momentum rules", Journal of Asset Management 15(4) (2014) 261–278, https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html, accessed 2026-12-13, abstract only.
9. Clare, A., Seaton, J., Smith, P. N., Thomas, S., "The trend is our friend: Risk parity, momentum and trend following in global asset allocation", Journal of Behavioral and Experimental Finance 9 (2016) 63–80, https://openaccess.city.ac.uk/id/eprint/17841/ (accepted version), accessed 2026-12-13, full text.
10. Kaminski, K. M., Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234–254, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, accessed 2026-12-13, abstract only.

Leads not accessed: ČNB exchange rates and Czech government bond index (cnb.cz connection closed);
Zakamulin (2014) full text (Springer); Kaminski and Lo full text (MIT DSpace returned HTML);
Anarkulova, Cederburg and O'Doherty, "Beyond the Status Quo" (SSRN 4590406, all-equity versus
stock-bond mixes); Granger, Harvey, Rattray and Van Hemert, "Strategic rebalancing" (trend inside
a 60/40 portfolio).
