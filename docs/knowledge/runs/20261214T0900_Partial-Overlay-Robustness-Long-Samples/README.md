# Partial overlay versus static mix on long and independent samples

- Run: 20261214T0900_Partial-Overlay-Robustness-Long-Samples
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-075   Decisions: D1, U-10
- Research question: Does the drawdown-matched advantage of a 50/50 partial 10-month SMA overlay over a static equity/cash mix hold on long and independent samples (US from 1926, MSCI World or developed markets from 1970, other base currencies), or is it specific to 2000 to 2009?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **The advantage holds on full long samples but is episodic, so it
  is real yet not reliable over a 10-year horizon.** (1) On every long sample (US equities from
  1926 with T-bills; MSCI World from about 1970 in USD and in a second base currency; at least one
  non-US market with a deep slow bear, e.g. Japan after 1990) the 50/50 partial SMA10 overlay has a
  higher full-sample return than the static equity/cash mix that has the same worst month-end
  drawdown, by roughly 0.5 to 1.5 points a year, because every long sample contains slow deep bear
  markets (1929 to 1932, 1973 to 1974, 2000 to 2002, 2008, Japan 1990s). (2) In rolling 10-year
  windows the partial overlay beats the drawdown-matched static mix in only about 50 % to 70 % of
  windows; it loses in decades without a slow deep bear (1950s to 1960s, 1982 to 1999, 2010s) when
  the cash rate was high relative to equity, and in V-shaped crashes (1987, 2020). (3) Matched on
  volatility instead of worst drawdown, the advantage is smaller (about 0 to 1 point). (4) The
  ranking is sensitive to the cash rate: with high real cash rates (1970s to 1990s) the static mix
  costs less, so its relative standing improves. (5) The CZK sample of run 20261213T0300 is
  therefore not an outlier in direction but its size (+1.4 points full sample, −0.8 to 0 points
  median rolling) sits within the range of the long samples.
- Why this prior: run 20261213T0300 (reviewed) found the partial overlay cheaper at a matched worst
  drawdown on MSCI ACWI in CZK 2000 to 2026, entirely because of 2000 to 2009. Peer-reviewed long
  US samples (Asness, Ilmanen and Maloney 2017; Faber's 10-month rule) show trend rules cut the
  worst drawdown (1929 to 1932 dominates) with roughly equal return gross of costs; Zakamulin
  reports that out-of-sample, cost-adjusted performance is overstated. A partial overlay inherits
  half of that tail cut, while a static mix needs a large cash share to match an 80 %+ drawdown.
- What would refute or change it: (a) on US 1926+ or MSCI World 1970+ the drawdown-matched static
  mix has an equal or higher full-sample return than the partial overlay (then the CZK result is a
  2000-to-2009 artefact and option (c) of U-10 loses its main argument); (b) the partial overlay
  wins in 80 % or more of rolling 10-year windows across samples (then it is robust and preferable
  for a drawdown-averse user); (c) peer-reviewed evidence that trend timing loses to risk-matched
  static allocation on long samples after costs; (d) data issues (look-ahead, dividends missing in
  early data) that flip the sign.
- Search plan:
  - Data (primary, free): Kenneth French Data Library (US market factor plus risk-free rate,
    monthly from 1926-07); Robert Shiller's online data (S&P composite with dividends from 1871,
    as a cross-check); MSCI end-of-day index service (MSCI World, EAFE, Japan, other countries,
    net or gross, USD and local currency, month end from about 1970) as used by run 20261212T1500;
    a cash rate per currency (French RF for USD; ECB, Eurostat or FRED-type public series for
    others where reachable). Store only derived results if the licence forbids raw data.
  - Calculations in `data/`: reuse the logic of run 20261213T0300 `mix_vs_overlay.py`
    (signals from month t-1, costs per side, TER), before tax in USD / local terms (Czech tax
    cannot be applied meaningfully to a 1926 US sample; a CZK after-tax check stays with the
    2000+ data of run 20261213T0300). For each sample: buy and hold, static mixes 90/10 to 30/70,
    partial SMA10 (and TSMOM12 as a robustness row), full SMA10; find the static share that
    matches the partial overlay's worst drawdown and the one matching its volatility; full sample,
    sub-periods, and rolling 10- and 20-year windows (share of windows where partial beats the
    matched static mix, median difference). Record the trial count for Q-055. Then
    `benchmark.py --grid` and `--project` only if the return-over-time estimate changes.
  - Literature (peer-reviewed first): long-sample trend-following and moving-average timing
    (Faber 2007/2013; Asness, Ilmanen, Maloney; Hurst, Ooi, Pedersen "A Century of Evidence on
    Trend-Following"; Levine and Pedersen; Zakamulin; Clare et al.; Siegel moving-average tests;
    Glabadanidis); international evidence (moving averages across countries); key terms "moving
    average" "market timing" "out-of-sample" "international", "trend following" "static
    allocation" "risk-matched".
  - Opposite-answer searches: "moving average timing fails out of sample international",
    "trend following underperforms balanced portfolio long sample", "200-day moving average
    whipsaw costs post-publication", "static allocation versus market timing drawdown matched".

## TL;DR
On 23 long or independent samples (US market 1927 to 2026, developed markets 1991 to 2026, 20
single countries 1976 to 2025 seen by a USD investor with T-bill cash, and Shiller's S&P from 1872
as a cross-check), the 50/50 partial 10-month SMA overlay beat the static equity/cash mix with the
**same worst drawdown** in 21 of 23 full samples, typically by about 0.5 to 2 points a year, and
in about 70 % to 100 % of rolling 10-year windows (own backtest, low confidence; #2 to #9). Matched
on **volatility** instead, the edge roughly halves (pooled countries: ahead in 60 % of 10-year
windows, median +0.3 points; US +1.0 points) and is negative in 4 of 20 countries (#4, #7). So
the CZK 2000 to 2026 result of run 20261213T0300 is **not** a 2000-to-2009 artefact in direction,
but its size is uncertain and after 2010 it was about zero in half the countries (#8). The
literature agrees on the mechanism (slow bear markets let a trend rule step aside, fast crashes
do not) and disagrees on how much survives costs and honest out-of-sample tests (#11 to #14).
Buy and hold still has the highest return in most samples (#2, #5, #6).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The MSCI end-of-day service used by earlier runs refuses dates before 1997-01-01 ("Calculation date cannot be earlier than 19970101"), so MSCI World from 1970 was not available; French Data Library series were used instead. | MSCI service response | search log #1 | primary | high |
| 2 | US market 1927-08 to 2026-10, before tax, after costs and TER, USD with T-bill cash: buy and hold 10.02 % a year, max drawdown 83.7 %; P50-SMA10 9.68 % / 61.3 %; full SMA10 9.18 % / 43.8 %. The static mix with P50's worst drawdown holds 58.4 % equity and earns 7.57 %: P50 **+2.11 points a year**. | [1], own | `data/results.txt`, US block | own | low |
| 3 | US rolling windows against that fixed 58 % mix: P50 ahead in 90.2 % of 1 071 ten-year windows (median +2.00, 10th percentile +0.01) and 99.9 % of 20-year windows; but the static mix had the smaller median 10-year drawdown (18.7 % against 27.3 %). Sub-periods: P50 lost only in 1973 to 1981 (−0.82 points, high T-bill rates). | [1], own | `data/results.txt`, US rolling and "sub" rows | own | low |
| 4 | US matched on volatility (13.8 %, static 75.6 % equity, 8.67 %): P50 +1.01 points a year over the full sample, ahead in 84.2 % of 10-year windows (median +1.01). | [1], own | `data/results.txt`, US "matched on vol" | own | low |
| 5 | Developed markets (USD, incl. US) 1991-08 to 2026-10: BH 8.66 % / 53.7 %, P50 8.11 % / 36.6 %; drawdown-matched static (64.7 % equity) 6.74 %: P50 +1.37 points; ahead in 100 % of 10-year windows; volatility-matched +0.53, ahead in 92.1 %. | [2], own | `data/results.txt`, DEV block | own | low |
| 6 | 20 countries (USD returns, US T-bill cash, 1976 or later to 2025-12): P50 beat the drawdown-matched static mix over the full sample in 18 of 20 (losers Australia −0.37 and Hong Kong −0.07 points); pooled 8 740 ten-year windows: P50 ahead in 71.3 %, median +0.92 points. | [3], own | `data/results.txt`, Summary | own | low |
| 7 | Same 20 countries matched on volatility: P50 ahead over the full sample in 16 of 20 (behind in Australia, Hong Kong, New Zealand, UK); pooled 10-year windows ahead in 59.9 %, median +0.34 points. | [3], own | `data/results.txt`, Summary | own | low |
| 8 | After 2009 (2010-01 to 2025-12, against the full-sample drawdown-matched share): P50 ahead of the static mix in 11 of 20 countries, median +0.28 points; US +2.97, developed +1.05, Japan −0.31, Germany −0.50. | [3], own | `data/results.txt`, "sub 2010-2026" rows | own | low |
| 9 | Shiller S&P 1872 to 2023 (monthly average prices, long-rate cash proxy): P50 +3.16 points over the drawdown-matched mix and even beats buy and hold (10.19 % against 8.98 %); 1872 to 1926 +2.42. Monthly averages smooth prices and are known to flatter moving-average rules, so this sample is only a sign check. | [4], own | data description; `data/results.txt` SHILLER block | own | low |
| 10 | The SMA10 signal was invested in 60 % to 77 % of months, so the partial overlay holds about 80 % to 88 % equity on average, yet its volatility matches a static mix of only about 75 % to 86 % equity. | own | `data/exposure.txt`, `data/results.txt` | own | low |
| 11 | Trend rules help in slow bear markets and not in fast ones: the ten largest 60/40 drawdowns 1880 to 2016 lasted "approximately 15 months" on average; the strategy "may not perform well in bear markets that occur very rapidly, such as the 1987 stock market crash". | [5] | Section "Performance during crisis periods" | peer-reviewed (copy) | medium |
| 12 | Long-horizon trends in stock indices and other assets are statistically strong over two centuries (t-stat "≈ 10 since 1800") and show "no sign of a statistical degradation", whereas shorter trends "have significantly withered". | [6] | Abstract | working-paper | low |
| 13 | US equities: momentum timing max drawdown −74 % against −83 % for buy and hold (1900 to 2015), −39 % against −53 % (1958 to 2015); return improvements "statistically insignificant", "even gross of costs". | [7] | Table 6; p. 31 | peer-reviewed | medium (with #11) |
| 14 | Counter-evidence: out-of-sample with realistic costs the performance of moving-average and momentum timing is "highly overstated, to say the least"; a reported 3 % to 7 % yearly risk-adjusted MA edge was due to look-ahead bias, and without it the MA strategy is "only marginally better" than buy and hold and statistically indistinguishable. | [8], [9], [10] | Abstracts | abstract | medium |
| 15 | `benchmark.py`, 7 % scenario, 3 years, partial overlay turnover from the US sample (0.74 round trips of half the account): cost drag 0.01 % a year, break-even 6.86 % gross (1 853.5 bps per round trip); the same at all four account sizes. The overlay's cost is the return it gives up, not fees. | own | `data/grid.txt` | own | low |

Every row has its excerpt in `data/sources.md` (own rows point to their output files).

## Analysis

### What the long samples say
The pre-registered core claim holds and is stronger than expected. Against a static mix chosen
to have the **same worst drawdown**, the partial overlay earned more over the full sample in 21 of
23 samples (#2, #5, #6, #9), and the advantage is not confined to one decade: in the US it held in
every sub-period except 1973 to 1981 (#3), and over 20-year windows it was nearly always ahead in
the US, developed markets and most countries. Point (2) of the pre-registration, that it would win
in only 50 % to 70 % of 10-year windows, was **too pessimistic**: the US and developed samples gave
90 % to 100 %, the pooled countries 71 %.

The reason is mechanical (#10). A trend overlay sits out roughly a quarter to a third of months,
mostly during prolonged declines, so the partial overlay keeps about 80 % to 88 % average equity
while its worst loss is that of a 45 % to 80 % static mix. A static mix with that worst loss gives
up much more of the equity premium. This is the "protective put" shape described for MA rules
([10], abstract) and the slow-bear mechanism of #11.

### Why "matched on worst drawdown" overstates the case
1. **The match uses hindsight.** The static share that equals P50's worst drawdown is set by one
   event per sample (1929 to 1932 in the US, 1990s Japan). An investor choosing a mix in advance
   does not know it. Matched on **volatility**, which is stable and knowable, the edge roughly
   halves: +1.0 points in the US, +0.5 in developed markets, +0.3 median in pooled country windows,
   and it was negative in 4 of 20 countries (#4, #5, #7). Point (3) of the pre-registration
   (vol-matched edge 0 to 1 point) is confirmed.
2. **The static mix protects better in ordinary windows.** In US 10-year windows the static mix
   had a smaller median drawdown (18.7 % against 27.3 %, #3), the same pattern as in CZK
   (run 20261213T0300, reviewed, row #6). The overlay's advantage is about the rare deep crash.
3. **Post-publication weakness.** After 2009 the edge was about zero in the median country
   (+0.28, 11 of 20 positive, #8). The 10-month rule was popularised in 2007 (Faber), so only the
   post-2007 part is out of sample for the rule itself; the international 1976 to 2006 period is
   out of sample only in the sense that the rule was publicised on US data.
4. **Literature split.** The supportive long samples (#11, #13) are gross of costs and largely
   US; Zakamulin's out-of-sample, cost-adjusted tests find MA timing "highly overstated", and the
   largest published MA edge disappeared once look-ahead bias was removed (#14). This run's
   simulation uses month t−1 signals (no look-ahead) and costs, and still finds the partial overlay
   behind buy and hold in return in most samples; the edge measured here is only against a static
   mix, not against buy and hold, which is consistent with Zakamulin's "marginally better than buy
   and hold" in risk-adjusted terms.
5. **Shiller sample flatters** timing (monthly averages, long-rate cash), so its +3.16 is not
   counted as evidence (#9).
6. **Survivorship of countries.** The French country set contains markets that are developed
   today; markets that collapsed (for example Greece, or pre-war Germany and Japan) are absent.
   Collapses are slow bears in which a trend rule usually helps, so this probably understates the
   overlay, but it is not tested.
7. **Cash rate.** The static mix does relatively better when cash pays well (US 1973 to 1981, #3;
   point (4) of the pre-registration confirmed). Today's CZK rate (4.02 %, run 20261213T0300 #9)
   is high, which narrows the gap in the coming years.

### Strategy evidence checklist (PROTOCOL 4.4): 50/50 partial SMA10 overlay
1. Sample: US market 1927 to 2026; developed markets 1991 to 2026; 20 countries 1976 (or later)
   to 2025 in USD with US T-bill cash; Shiller 1872 to 2023 as a sign check. Not in CZK (the CZK
   sample is run 20261213T0300).
2. Out-of-sample: no parameters fitted; SMA10, TSMOM12 and the 50/50 split are fixed. Countries and
   the developed index are independent of the US data on which the rule was popularised; the
   post-2009 sub-period is out of sample for the rule (#8: weak).
3. Costs: 0.17 % per equity trade side, 0.02 % per cash trade side, TER 0.14 %, 0.30 % a year on
   cash (money-market fund); before tax. Results are insensitive to costs at about 1.5 switches of
   half the account a year (#15).
4. After publication: post-2009 median +0.28 points against the static mix, 11 of 20 countries (#8).
5. Replication: the CZK result of run 20261213T0300 is replicated in direction on 21 of 23
   samples; peer-reviewed work agrees on the drawdown cut (#11, #13), not on a return edge (#14).
6. Multiple testing: 23 samples × (5 strategies + 101 static shares); one hypothesis, no parameter
   search. Trial register (Q-055): this run adds 23 samples of the same three overlay variants.
7. EU retail access: one UCITS ETF plus cash; no leverage or shorting. Unchanged from D2 and D4.
8. Account sizes: works at all four; cost drag 0.01 % a year (#15). Tax caveat unchanged
   (run 20261213T0300: overlay exits can exceed the 100 000 CZK proceeds limit at 100 000 CZK).
9. Net against the benchmark: below buy and hold in expectation in most samples (US −0.34, developed
   −0.55 points a year before tax); break-even 6.86 % gross in the 7 % scenario; grid in
   `data/grid.txt` (scenarios 0, 4, 7, 10 %, 3 years: break-even −0.13, 3.86, 6.86, 9.85 % gross, i.e. about 0.14 points below each scenario, because the benchmark's own TER and FX are charged to it too; the cost of the overlay is the return it gives up).
10. Return over time: this run does not change the estimate of run 20261213T0300 (pessimistic 5.5 %,
    base 6.5 %, optimistic 7.3 %, volatility about 12.5 %, worst drawdown about 35 % to 45 % in a
    slow deep bear, about 0.74 round trips of half the account). The long samples put the base
    case (about 0.4 points below the 7 % benchmark) between the US full-sample gap (−0.34) and the
    developed one (−0.55); the pessimistic case covers the post-2009 country median. `--project`
    (`data/projection.txt`), 10 years, pessimistic / base / optimistic: 2 000 CZK → 3 401 / 3 738 /
    4 028 CZK against 3 867; 50 000 CZK → 85 032 / 93 446 / 100 708 against 96 679; 100 000 CZK →
    170 064 / 186 891 / 201 416 against 193 358; share of paths above the benchmark 32 / 42 / 50 %.
    The tool treats the benchmark as riskless, so the drawdown benefit does not show. Low confidence.

### Deviations from the pre-registration
- Data: MSCI World from 1970 was not available (#1); French developed markets from 1990 and
  20 countries from 1975 were used. No second base currency with its own cash rate was tested;
  every country sample is "foreign equity, home (USD) cash", the same structure as a CZK investor
  holding world equity with CZK cash.
- Point (1) confirmed (21 of 23 samples, +0.5 to +2 points in most). Point (2) refuted on the
  optimistic side: 10-year win shares were 71 % to 100 %, not 50 % to 70 %. Point (3) confirmed.
  Point (4) confirmed in the US 1973 to 1981. Point (5): the CZK full-sample +1.4 is inside the
  long-sample range; the CZK rolling medians (−0.8 to 0, after tax) are lower than the
  before-tax long-sample medians, which is expected because Czech tax hits the overlay and not the
  static mix.
- Refutation test (a) failed (the static mix did not match P50 on US or developed); test (b)
  partly met for the drawdown match (US and developed above 80 %), not for the volatility match in
  countries (60 %).
- Added: volatility-matched comparison, yearly-rebalanced partial variant (P50r, very similar),
  equity-exposure diagnostic.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 to #8 own results | All French files and Shiller file downloaded again with `fetch_data.sh` into a new folder; script re-run | `results.txt` identical byte for byte | None |
| #6 data period and construction | French country detail page re-read | "January 1975 (or later)-December 2025" and the "second set" wording confirmed; I used the first block of each file, which is the "Not Reqd" (all firms with B/M data) set, matching the file header | None |
| #11 Hurst, Ooi, Pedersen quote | PDF text re-extracted without layout | Exact wording found ("approximately 15 months", 1987 crash) | None |
| #14 Zakamulin 2018 | RePEc page re-fetched | "only marginally better" found (2 matches) | None |
| Caps (4.3) | All rows | Own rows low; #11 copy of peer-reviewed, medium; #12 arXiv working paper, low; #13 peer-reviewed, medium only with #11; #14 abstracts, medium; #1 primary fact of record, high | #12 set to low (not medium) |

Extra counter-evidence search after drafting ("10-month moving average timing after 2008 whipsaw
international out of sample"): returned Zakamulin's out-of-sample work ("no statistically
significant evidence" of outperformance in the second half of his sample, per search snippet; the
SSRN paper 2677212 returned 403 and could not be opened), a 2024 moving-average-distance paper and
blogs. Nothing found that tests a partial overlay against a risk-matched static mix; the snippet
is consistent with #8 (weak after 2009) and is not used as evidence. Conclusion unchanged.

## Implications for EvilTrade
- **D1 / U-10:** option (c), the half overlay, survives the robustness test: its advantage over a
  static mix at the same worst drawdown is a general feature of equity markets with slow bear
  markets, not a CZK 2000-to-2009 artefact. Its honest size is about **0.3 to 1 point a year
  against a volatility-matched static mix**, larger against a drawdown-matched one, and roughly
  zero in the median country after 2009. It still trails plain buy and hold by about 0.3 to 0.6
  points a year before tax, more after Czech tax. The static mix keeps two real advantages: smaller
  ordinary declines and almost no tax. Nothing here changes the ranking proposed by the review
  (buy and hold default; choice between static mix and half overlay is the user's), but it lifts
  the confidence that (c) is a genuine alternative, from "one sample" to "most samples".
- **D5:** confirms the preference for the partial over the full overlay: the full overlay had a
  lower return than the partial in the US, developed and 14 of 20 country samples (`results.txt`).
- **D6:** the 23-sample test is the kind of historical evidence D6 relies on; it adds 23 samples to
  the trial register (Q-055) without any new parameter.
- **Benchmark:** no parameter change; the return-over-time row of the partial overlay stays.

Questions for the user: None new. U-10 can now be answered with the knowledge that option (c) held
on most long samples but its edge is modest and weak after 2009.

## Open questions
- 2026-12-14 | 20261214T0900_Partial-Overlay-Robustness-Long-Samples | Strategies | D1, U-10 | P3 | Does the half overlay keep its advantage over a volatility-matched static mix in local-currency terms with each country's own cash rate (for example Japan in JPY, Germany in DEM/EUR), so that the "foreign equity, home cash" structure is not driving the result?

## Sources
1. Kenneth R. French Data Library, "Description of Fama/French Factors" and F-F_Research_Data_Factors_CSV.zip (monthly to 2026-10), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html, accessed 2026-12-14, official page (data).
2. Kenneth R. French Data Library, "Description of Fama/French Factors for Developed Markets" and Developed_3_Factors_CSV.zip, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_developed.html, accessed 2026-12-14, official page (data).
3. Kenneth R. French Data Library, "Detail for Country Portfolios formed on B/M, E/P, CE/P, and D/P" and F-F_International_Countries.zip, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/int_country_port_formed.html, accessed 2026-12-14, official page (data).
4. Robert J. Shiller, Online Data, http://www.econ.yale.edu/~shiller/data.htm and ie_data.xls, accessed 2026-12-14, official page (data).
5. Hurst, B., Ooi, Y. H., Pedersen, L. H., "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1) (Fall 2017) 15–29, third-party copy https://fairmodel.econ.yale.edu/ec439/hurst.pdf (JPM layout); original https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing, accessed 2026-12-14, third-party copy (full text).
6. Lempérière, Y., Deremble, C., Seager, P., Potters, M., Bouchaud, J.-P., "Two centuries of trend following", arXiv:1404.3274 (2014; published in Journal of Investment Strategies), https://arxiv.org/pdf/1404.3274, accessed 2026-12-14, full text.
7. Asness, C., Ilmanen, A., Maloney, T., "Market Timing: Sin a Little", Journal of Investment Management 15(3) (2017) 23–40, https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/Market-Timing-Sin-a-Little.pdf, accessed 2026-12-14, full text.
8. Zakamulin, V., "The real-life performance of market timing with moving average and time-series momentum rules", Journal of Asset Management 15(4) (2014) 261–278, https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html, accessed 2026-12-14, abstract only.
9. Zakamulin, V., "Revisiting the Profitability of Market Timing with Moving Averages", International Review of Finance 18(2) (2018) 317–327, https://econpapers.repec.org/RePEc:bla:irvfin:v:18:y:2018:i:2:p:317-327, accessed 2026-12-14, abstract only.
10. Glabadanidis, P., "Market Timing With Moving Averages", International Review of Finance 15(3) (2015) 387–425, https://econpapers.repec.org/RePEc:bla:irvfin:v:15:y:2015:i:3:p:387-425, accessed 2026-12-14, abstract only.

Leads not accessed: MSCI World and EAFE before 1997 (MSCI service limit); Zakamulin, "A Comprehensive
Look at the Empirical Performance of Moving Average Trading Strategies" (SSRN 2677212, 403); Faber,
"A Quantitative Approach to Tactical Asset Allocation" (SSRN, only Scribd copies found); Abudy,
Kaplanski and Mugerman (2024), moving-average distance, international (not opened, different rule).

## Review note (2026-12-14, review 20261214T2100)
- Row #8: the script output reproduces exactly, but the median of the 20 country differences after 2009 is **+0.20** points (mean of the 10th and 11th values, +0.11 and +0.28), not +0.28; 11 of 20 positive is correct. No conclusion changes.
- Read together with run 20261214T1200 (#4, #5): at matched **volatility** the half overlay's advantage over a static mix is not statistically distinguishable from zero (US t = +1.69, 0 of 22 samples with t > 2). The fair wording of option (c) is "different protection at roughly similar cost", not "cheaper".
- The user chose plain buy and hold on 2026-12-14 (U-10 a), so this result no longer drives a decision.
