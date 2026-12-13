# Devil's advocate: does long-only rotation across a few ETFs have a reachable net-of-cost edge?

- Run: 20261213T0600_DA-Long-Only-ETF-Rotation-Edge
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-012, Q-053, Q-031   Decisions: D5, D1
- Research question: Is there credible post-publication, net-of-cost evidence that a long-only, low-turnover rotation across a few UCITS ETFs (regional or asset-class relative momentum, dual momentum, GTAA-style rules) beats a buy-and-hold global ETF for a retail account?
- Devil's advocate: yes (negative direction; target: D5 and D1 "no strategy type has a reachable net-of-cost edge for a long-only retail account")
- Length: about 3 500 words from TL;DR to Sources, mostly the 14-row Key findings table, the 4.4 checklist and the source list; not split because the literature and the own backtest answer one devil's-advocate question for one decision (D5/D1).
- Plan: today's plan row for 06:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The target (D5/D1 "no reachable edge") **survives**. I expect
  to find that (a) cross-sectional momentum across country/regional equity indices and across
  asset classes is documented in peer-reviewed work (Asness, Moskowitz and Pedersen 2013;
  Bhojraj and Swaminathan 2006; Faber 2007), with gross premia of very roughly 3 to 6 % a year
  in long-short form, but (b) the long-only, few-asset version that a retail account can trade
  captures only a fraction of it, (c) the post-publication record (after about 2007 to 2013)
  of GTAA, dual momentum and regional rotation against a global equity buy-and-hold is flat to
  negative in return, with its advantage again concentrated in drawdown reduction (2008), and
  (d) after multiple-testing haircuts (many published variants), Czech tax (no 3-year
  exemption) and costs at Trading 212, the expected edge over VWCE is about 0 or negative.
  Expected own-backtest result on MSCI regional indices in CZK, 2000 to 2026: top-1 or top-2
  of 4 to 6 regions by 12-month return beats ACWI over the full sample mainly because of
  2000 to 2009 (EM outperformance and the US bear market), and trails after 2009 or 2012.
- Why this prior: earlier reviewed runs found single-index timing loses 1.8 to 4 points a year
  after publication (runs 20261211T0300, 20261212T1500) and published anomalies are about zero
  net of costs (run 20261211T0600). Country momentum is a weaker, noisier cross-section
  (few assets), and US dominance since 2010 means any rotation away from the US lost return.
- What would refute or change it: one or more peer-reviewed or well-replicated studies showing
  a long-only rotation over a few liquid indices beating a global cap-weighted buy-and-hold in
  **return** (not only Sharpe or drawdown) by at least 1 point a year net of realistic costs in
  a genuine out-of-sample or post-publication period (after 2010), with the result robust to
  the lookback choice; or my own backtest showing a robust (most lookbacks, both halves)
  advantage of 1+ point a year after costs and tax in CZK. A Sharpe-only or drawdown-only
  advantage would not refute the target (it is a risk choice, as with the trend overlay).
- Search plan:
  1. Peer-reviewed sources on cross-country / asset-class momentum: Asness, Moskowitz and
     Pedersen (JF 2013) "Value and Momentum Everywhere"; Bhojraj and Swaminathan (JB 2006)
     "Macromomentum"; Richards (1997) / Chan, Hameed and Tong (2000) country momentum;
     Moskowitz, Ooi and Pedersen (JFE 2012) for the time-series counterpart; Faber (JWM 2007)
     "A Quantitative Approach to Tactical Asset Allocation" and its updates; Antonacci dual
     momentum (2013 SSRN, 2014 book).
  2. Post-publication and replication evidence: Hurst, Ooi and Pedersen "A century of evidence
     on trend-following" (AQR), "Is (Systematic) Value Investing Dead?"; McLean and Pontiff;
     studies of momentum crashes (Daniel and Moskowitz 2016); Geczy and Samonov "Two centuries
     of price-return momentum"; any study on country-ETF momentum after 2010.
  3. Opposite answer (evidence FOR an edge): search "country ETF momentum out-of-sample
     outperformance", "dual momentum out-of-sample", "GTAA live performance", "sector
     rotation momentum ETF net of costs"; and evidence AGAINST: "dual momentum failure after
     publication", "tactical asset allocation underperformance 60/40 2010s", "multiple testing
     tactical asset allocation", "Bailey Lopez de Prado backtest overfitting".
  4. Own backtest: MSCI regional net indices (USA, Europe, Japan, Pacific ex Japan, EM) in EUR
     converted to CZK via ECB rates, monthly 1999 to 2026, top-1/top-2 by 3/6/9/12-month
     return, absolute-momentum filter variant, against ACWI; full sample and post-2009/2013
     halves; after Trading 212 costs (app orders from EUR balance) and Czech tax; report the
     number of variants tried. Data source as in run 20261212T1500 (raw data not committed).
  5. Costs: benchmark.py grid with the turnover the backtest implies, `--project` with a
     pessimistic, base and optimistic range if a candidate survives.

## TL;DR
The target survives: no credible post-publication, net-of-cost evidence was found that a
long-only rotation across a few equity ETFs beats a buy-and-hold global ETF in return for this
user. The academic premium is real but was measured long-short, in-sample (to 2007 to 2011) and
across 18 to 42 markets (#1, #3, #6); in long-only country-ETF form it was destroyed by costs
when rebalanced monthly and survived only with annual rebalancing, driven largely by small and
emerging markets (#4, #5). On five MSCI regions in CZK (own backtest, low confidence) none of 16
variants beat MSCI ACWI after 2009 or after 2013, by a median of about 4 points a year (#8);
the full-sample lead came from 2002 to 2009 only (#9). Variants with an absolute (trend) filter
roughly halve the drawdown, as the trend overlay already does; rotation itself adds no edge
(#10).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Cross-sectional momentum across 18 developed country equity index futures, 01/1978 to 07/2011, earned a long-short (top third minus bottom third) mean of 8.7 % a year (t = 4.14), in excess of the risk-free rate, before costs | [1] | Table I, Panel B, "Country indices"; section A.2 | peer-reviewed | medium |
| 2 | The long-only side is smaller: the top third earned 11.0 % a year (t = 3.72) against 5.8 % for the middle and 2.3 % for the bottom third, i.e. roughly 4.6 points over the equal-weighted average of the three (own arithmetic), in-sample, before costs, 18 markets | [1] | Table I, Panel B, momentum P1 to P3 | peer-reviewed (figures), own (difference) | medium (figures), low (difference) |
| 3 | Country and industry momentum implemented with actual ETFs earned about 5 % a year excess return over the ETFs' trading history, with spreads below break-even (sample ends before 2011) | [3] | Abstract | abstract | medium |
| 4 | Long-only, monthly rebalanced momentum on 42 country ETFs (1996 to 2017) had turnover above 30 % a month, and after real bid-ask spreads "most of them actually generate losses" | [2] | Section on Table 4; abstract | peer-reviewed | medium (with #8: same direction, but #8 is own) |
| 5 | With annual rebalancing, long-only country anomaly portfolios regained alphas of 0.44 % a month on average and most momentum portfolios had positive abnormal returns; the profits come largely from small, illiquid and emerging markets | [2] | Abstract; sections on Tables 7 and 8 | peer-reviewed | medium |
| 6 | Momentum and value across 12 asset classes (long top quartile, short bottom quartile) earned 12 % a year 1986 to 2007 and held up in a 1974 to 1986 pre-sample test; at 25 bp per trade a third of the 12-1 month momentum return is lost | [4] | Abstract; sections on Exhibits 8 and 9 | working-paper | low |
| 7 | Across 24 global factor premiums (equity indices, bonds, commodities, currencies), out-of-sample tests 1800 to 2016 show "limited out-of-sample decay", but replication is "ambiguous" once p-hacking is accounted for | [5] | Abstract | abstract | medium |
| 8 | Own backtest, five MSCI regions in CZK, 16 variants (lookback 3/6/9/12 months, top 1 or 2, with or without absolute filter), 0.10 % one-way cost, untaxed: after 2009 **0 of 16** variants beat MSCI ACWI (median −3.9, best −1.6 points a year); after 2013 also 0 of 16 (median −3.8) | [6], [7], [8] | data/rotation_backtest.txt | own | low |
| 9 | Over 2002 to 2026 the median variant led ACWI by +0.9 points a year (12 of 16 ahead), entirely because of 2002 to 2009 (16 of 16 ahead, median +11.6); an equal-weight mix of the five regions without momentum already led by 3.9 points then and trailed by 2.0 points after 2009 | [6], [7], [8] | data/rotation_backtest.txt, "Control" | own | low |
| 10 | Variants with the absolute (cash) filter had maximum drawdowns of −15 % to −36 % against −50 % for ACWI in CZK; pure relative rotation −44 % to −54 % (no protection). The drawdown benefit comes from the trend filter, not from rotation | [6], [7], [8] | data/rotation_backtest.txt | own | low |
| 11 | With Czech tax on yearly gains (accounts whose gross sale proceeds exceed 100 000 CZK a year, i.e. 50 000 CZK at 2 or more switches), the full-sample median falls to −0.5 points (4 of 16 ahead) and the post-2009 median to −5.2 points | [6], [7], [8] | data/rotation_backtest.txt, "taxed" | own | low |
| 12 | Break-even at Trading 212 (app orders from an EUR balance, 0.05 % half spread, 7 % scenario, 3 round trips a year): 7.13 % gross at 2 000 to 5 000 CZK (238 bps per round trip), 8.33 % at 50 000 CZK in year 1 (taxed above 100 000 CZK proceeds); with 0.15 % per-trade FX, 8.03 % at 2 000 CZK | BENCHMARK.md, tool | data/grid.txt | own (recomputes verified inputs) | low |
| 13 | Regional UCITS ETFs needed for the rotation cost more than VWCE's 0.14 %: iShares Core S&P 500 0.07 %, iShares MSCI EM IMI 0.18 %, iShares Core MSCI Pacific ex Japan 0.20 % (TER, Dec 2026) | [9], [10] | product page structured data; factsheet p. 1 | primary | high |
| 14 | Return over time (estimate 3.5 / 6.0 / 8.5 % gross against the 7 % scenario, 3 round trips, volatility 14 %): 2 000 CZK becomes 2 732 / 3 471 / 4 385 CZK after 10 years against 3 867 CZK for the benchmark; the share of simulated paths ahead of the benchmark after 10 years is 16 % / 34 % / 56 % | tool | data/projection.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**What the strongest case for rotation looks like.** The devil's-advocate job here was to find
the best evidence against D5/D1. It exists and is respectable: momentum across country indices
and asset classes is one of the best-documented premia in finance. Asness, Moskowitz and Pedersen
find 8.7 % a year long-short across 18 developed country indices with t = 4.14 (#1), Blitz and
van Vliet 12 % a year for a value plus momentum combination across 12 asset classes with a
pre-sample check (#6), Andreu, Swinkels and Tjong-A-Tjoe about 5 % a year using real ETFs (#3),
and Baltussen, Swinkels and van Vliet report limited decay of such premia out of sample over two
centuries (#7). Zaremba and Andreu show that a long-only, annually rebalanced version on 42
country ETFs still earned positive alphas (#5). This is more than earlier runs found for
single-stock anomalies, ML or LLM signals (run 20261211T0600, reviewed).

**Why it does not transfer to this user.** Five gaps separate that evidence from a reachable edge:

1. *Long-short versus long-only.* Most of the headline numbers are spreads between winners and
   losers. A long-only investor collects only the winners' excess over the average, roughly half
   (#2: about 4.6 of 8.7 points, in-sample). Against a cap-weighted benchmark dominated by one
   region (the US at roughly 60 % of ACWI), even that comparison is generous.
2. *Breadth.* The premia are measured on 18 to 42 markets. The profitable long-only results in
   Zaremba and Andreu come "largely" from small, illiquid and emerging markets (#5). A retail
   rotation over 3 to 6 liquid regional ETFs has far fewer independent bets; with five regions,
   two of which (Europe and Pacific ex Japan) are highly correlated, the cross-section is thin.
3. *Costs and turnover.* Monthly long-only country momentum turned into losses after real
   spreads (#4). Blitz and van Vliet lose a third of 12-1 momentum at 25 bp per trade (#6). The
   five-region rule switches 2 to 6 times a year (#8); at Trading 212 the direct cost is small
   if orders are paid from an EUR balance (0.2 % to 0.6 % a year, #12), but the regional ETFs
   are also dearer to hold than VWCE (#13), and every switch realises gains.
4. *Post-publication period.* No qualifying peer-reviewed test of long-only regional or dual
   momentum after 2010 was found (search log #3, #7, #9, #17, #26). The samples of #1, #3 and #6
   end in 2007 to 2011. My own backtest, which covers the period after publication, is
   uniformly negative: 0 of 16 variants beat ACWI after 2009 or after 2013 (#8). This is not
   only "US dominance": the equal-weight control trails ACWI by 2.0 points after 2009, and the
   median momentum variant trails by 3.9, so momentum lost about 1.9 points a year against
   naive diversification too (#9).
5. *Czech tax and the 100 000 CZK limit.* Rotation never holds three years. At 2 000 to
   5 000 CZK the gross-proceeds exemption covers it; at 50 000 CZK two switches a year already
   exceed 100 000 CZK of proceeds, and the taxed median falls to −0.5 points over the full
   sample and −5.2 after 2009 (#11), while the benchmark stays exempt after three years.

**Multiple testing.** The 16 variants are a small, pre-registered grid, and all are reported.
Even so, the full-sample spread between best (+3.4) and worst (−1.0) variant is 4.4 points a
year, larger than the median effect (+0.9). Picking the best variant on this sample would be
textbook overfitting (deflated Sharpe ratio, run 20261211T0900, reviewed). Hundreds of published
GTAA, dual momentum and sector-rotation variants exist; a haircut of at least half on any
published backtest is the usual minimum (anomalies lose 26 % out of sample and 58 % after
publication, run 20261211T0600, reviewed).

**What does survive.** Drawdown control. Variants with an absolute filter cut the maximum
drawdown from −50 % to between −15 % and −36 % (#10), with volatility of about 11.5 % to 13.6 %
against 13.7 % for ACWI. But pure relative rotation gives none of this (−44 % to −54 %), so the
benefit comes from the trend (cash) filter, which runs 20261211T0300, 20261212T1500 and
20261213T0300 (the last unreviewed) already price as a risk choice of about 1 to 3 points a year.
Adding rotation on top of that filter raised turnover and did not help after 2009: the
filtered variants trailed ACWI by 2.4 to 7.1 points a year, against the 3 to 4 points of the
single-index trend overlay in run 20261212T1500 (comparable order of magnitude, no gain).

### Strategy evidence checklist (PROTOCOL 4.4)

1. Sample: literature 1974 to 2017 (country indices, asset classes, country ETFs); own backtest
   2002-01 to 2026-11, five MSCI regional net indices in CZK.
2. Out-of-sample: Blitz and van Vliet pre-sample 1974 to 1986 (#6); Baltussen et al. out of
   sample 1800 to 2016 for long-short premia (#7); my backtest after 2009/2013 is out of sample
   for the published rules and is negative (#8).
3. Costs: Zaremba and Andreu use real ETF spreads (#4, #5); Blitz and van Vliet 10 to 50 bp per
   trade (#6); AMP before costs (#1). Own: 0.10 % and 0.20 % one way, TER 0.15 %.
4. After publication: no peer-reviewed test found; own test negative (#8).
5. Independent replication: yes for the long-short premium (#1, #3, #5, #7); not for long-only
   few-ETF rules after 2010.
6. Multiple testing: Baltussen et al. find replication ambiguous after p-hacking (#7); own grid
   of 16 fully reported; best minus worst spread exceeds the median effect.
7. EU retail access: UCITS ETFs for all five regions exist at Trading 212 with KIDs (TER #13);
   no shorting or leverage needed; free end-of-day data suffices (run 20261212T1800).
8. Feasible at the standard sizes: mechanically yes at all four (fractional ETFs, app orders);
   at 50 000 and 100 000 CZK the 100 000 CZK proceeds limit makes switches taxable.
9. Net result against the benchmark: break-even 7.13 % gross at 2 000 to 5 000 CZK and 8.33 %
   at 50 000 CZK in year 1 against 7 % (#12); evidence suggests the expected gross return is
   below 7 % (pessimistic and base).
10. Return over time: pessimistic 3.5 % (post-2009 median shortfall of about 3.5 to 4 points),
   base 6.0 % (full-sample median of +0.9 points halved for publication decay and set against
   the post-2009 record, rounded to −1 point), optimistic 8.5 % (about a third of the
   long-only in-sample excess of #2, i.e. +1.5 points); volatility 14 % (own backtest 11.5 % to
   16.5 %), maximum drawdown −15 % to −55 % depending on the filter, 3 round trips a year,
   position fraction 1. `--project` (#14, data/projection.txt): after 10 years 2 000 CZK
   becomes 2 732 / 3 471 / 4 385 CZK (benchmark 3 867), 50 000 CZK becomes 65 195 / 80 010 /
   97 788 CZK (benchmark 96 679). Only the optimistic case beats the benchmark, by a margin that
   is smaller than the spread between variants.

**Scenario grid** (data/grid.txt). Break-even gross at 3 round trips: 0.14 % / 4.13 % / 7.13 % /
10.12 % for benchmark returns of 0 / 4 / 7 / 10 % at 2 000 CZK, 1 year; with the 20 %
volatility check 0.40 / 4.40 / 7.39 %. At 50 000 CZK the taxed case needs 8.33 % (7 %
scenario, 1 year) and 9.38 % with volatility. The conclusion holds in every scenario: rotation
needs a positive expected edge of 0.1 to 1.4 points a year just to match (up to 2.4 with the volatility check at 50 000 CZK), and the post-2009
record is −4 points.

**Counter-arguments and limitations.** (a) 2002 to 2026 is a single regime path: one long US
bull market after 2009 explains much of the negative result, and a future decade of non-US
leadership (as in 2002 to 2007, or 2025 to 2026) could reverse it. That is exactly why the base
case is only 1 point below the benchmark, not 4. (b) The backtest uses five regions, not 18 to
42 countries; a country-level rotation might do better, but would also need more ETFs,
higher spreads and more switches, and its gross edge sits in the small markets (#5).
(c) Asset-class rotation with bonds and gold (GTAA) was not backtested here; its documented
benefit is again risk reduction, and the bond leg would need a CZK or EUR bond ETF (Q-030,
today's 15:00 run). (d) The NETR series start in December 2000, so the sample has only two
deep bear markets. (e) Own backtests carry the risk of coding errors; the index codes were
checked against known calendar-year returns (2008, 2013), and the script is in `data/`.

**Deviations from the pre-registration.** None in method. The grid (L = 3/6/9/12, top 1/2,
absolute filter) was run as planned; an equal-weight control and a rolling 5-year window check
were added after seeing the first results, to separate momentum from "not holding the US".
Searches for Antonacci's and Faber's own updates were abandoned because the only copies were on
file-sharing sites and the authors sell the strategies (vendor material for profitability
claims). The prior was confirmed, including the expected split (full-sample lead from 2002 to
2009, shortfall afterwards); the post-2009 shortfall (median −3.9 points) was larger than I
expected.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1/#2 AMP country index momentum 8.7 % (t 4.14), P1/P2/P3 2.3 / 5.8 / 11.0 % | [1] raw text re-grepped (Table I, Panel B, lines "Country indices") | Confirmed word for word | Dropped the "Alpha" row from the quote archive: its columns do not align unambiguously in the text extraction |
| #4/#5 Zaremba and Andreu: monthly long-only momentum loses, annual rebalancing restores, profits from small/EM markets | [2] raw text re-grepped ("deadly effect", "majority of the portfolios", "largely lethal") | Confirmed; the "majority positive" statement refers to annually rebalanced equal-weight portfolios (Table 8), as stated in the row | None |
| #8/#9 own backtest | Re-ran `rotation_backtest.py` from the downloaded data | Identical output (deterministic) | None |

Extra counter-evidence search (search log #26): an extended search for long-only country or
industry ETF momentum outperformance after 2010 in JPM/FAJ found no qualifying study; the AQR
JPM paper on long-only momentum concerns US single stocks, and a long-short country momentum
figure for 1800 to 2014 (Geczy and Samonov) was seen only in a summary and is not used.
Confidence caps: rows #1, #2, #4, #5 are single peer-reviewed studies (cap medium alone);
#3 and #7 abstract only (cap medium); #6 working paper (low); own rows low; #13 primary dated
Dec 2026 (high). No row exceeds its cap.

## Implications for EvilTrade

- **D5 and D1: the lean survives its first devil's-advocate run.** Long-only rotation across a
  few ETFs is the strongest remaining candidate a retail account can trade, and its evidence is
  better than that of single-stock signals, but it does not give a reachable, post-publication,
  net-of-cost edge over VWCE: in-sample long-short premia shrink to about half long-only, are
  concentrated in markets a five-ETF rotation does not hold, and the period after publication is
  negative in my backtest. Suggested wording for the review: "no strategy type, including
  long-only ETF rotation, has a reachable net-of-cost edge" (confidence medium for the
  literature gap, low for the own backtest).
- **Drawdown:** if the user wants drawdown protection (U-6, U-9), rotation adds nothing beyond
  the absolute (trend) filter; the candidates stay the full or partial overlay and the static mix
  of run 20261213T0300 (unreviewed).
- **Benchmark comparison:** break-even 7.13 % gross (small accounts) to 8.33 % (50 000 CZK,
  taxed) against 7 %; base estimate 6.0 %. Suggested "Return over time" row: long-only regional
  ETF rotation, 3.5 / 6.0 / 8.5 %, volatility about 14 %, drawdown −15 % to −55 %, 3 round trips,
  low confidence.
- **Bot design:** none of the regional rotation logic needs to be built. If a future run wants
  to revisit, the minimum new evidence would be a peer-reviewed or replicated long-only test
  after 2010 with real ETF costs, beating a cap-weighted global index in return.
- Questions for the user: none.

## Open questions

- 2026-12-13 | 20261213T0600_DA-Long-Only-ETF-Rotation-Edge | Strategies | D1, D5 | P3 | Does
  a GTAA-style long-only rotation across asset classes (world equity, CZK or EUR bonds, gold,
  cash) in CZK offer a better drawdown-for-return trade than the static mix or the partial trend
  overlay (run 20261213T0300)? Only worth a run if U-9 is answered "yes" and the 15:00 run finds
  cheap bond ETFs for a CZK investor.


## Review note (2026-12-13, daily review 20261213T2100)

Verified: rows #4, #5, #8, #9 confirmed (backtest reproduced byte for byte; Zaremba and Andreu
quotes found in the accepted manuscript). Row #13 partly: the TERs are correct (0.18 %, 0.20 %),
but the wording "cost more than VWCE's 0.14 %" does not hold for iShares Core S&P 500 at 0.07 %;
the point stands only for the non-US regional ETFs. Also, the column labelled "after 2009" in
row #8 is 2010 to 2026 in `data/rotation_backtest.txt`. Neither changes the conclusion.

## Sources

1. Asness, C. S., Moskowitz, T. J., Pedersen, L. H. (2013). Value and Momentum Everywhere.
   Journal of Finance 68(3), 929-985, DOI 10.1111/jofi.12021.
   https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf (author's site, published
   version), accessed 2026-12-13, full text.
2. Zaremba, A., Andreu, L. (2018). Paper profits or real money? Trading costs and stock market
   anomalies in country ETFs. International Review of Financial Analysis, DOI
   10.1016/j.irfa.2018.01.007. https://zaguan.unizar.es/record/130945 (accepted manuscript,
   University of Zaragoza repository), accessed 2026-12-13, full text.
3. Andreu, L., Swinkels, L., Tjong-A-Tjoe, L. (2013). Can exchange traded funds be used to
   exploit industry and country momentum? Financial Markets and Portfolio Management 27(2),
   127-148. https://repub.eur.nl/pub/76761, accessed 2026-12-13, abstract only.
4. Blitz, D., van Vliet, P. (2008). Global Tactical Cross-Asset Allocation: Applying Value and
   Momentum Across Asset Classes. ERIM Report ERS-2008-033-F&A.
   https://repub.eur.nl/pub/12598, accessed 2026-12-13, full text (working paper).
5. Baltussen, G., Swinkels, L., van Vliet, P. (2021). Global factor premiums. Journal of
   Financial Economics 142(3), 1128-1154. https://repub.eur.nl/pub/133359, accessed 2026-12-13,
   abstract only.
6. MSCI. End-of-day index levels, NETR, EUR and USD, month-end, codes 892400, 984000, 990500,
   939200, 991400, 891800 (app2.msci.com indexmaster service; see data/fetch_data.sh), accessed
   2026-12-13, official page (data). Raw data not stored in the repository.
7. European Central Bank. EXR M.CZK.EUR.SP00.E, CZK per EUR, end of period.
   https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, accessed
   2026-12-13, official page (data).
8. Eurostat. irt_st_m, M.IRT_M1.CZ, Czech 1-month money-market rate.
   https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV,
   accessed 2026-12-13, official page (data).
9. BlackRock iShares. Product pages: iShares MSCI EM IMI UCITS ETF
   (https://www.ishares.com/uk/individual/en/products/264659/ishares-msci-emerging-markets-imi-ucits-etf)
   and iShares Core S&P 500 UCITS ETF
   (https://www.ishares.com/uk/individual/en/products/253743/ishares-sp-500-b-ucits-etf-acc-fund),
   accessed 2026-12-13, official page.
10. BlackRock iShares. iShares Core MSCI Pacific ex Japan UCITS ETF factsheet, data as at
    30-Nov-2026 / 03-Dec-2026.
    https://www.ishares.com/gls-download/literature/fact-sheet/cspxj-ishares-core-msci-pacific-ex-japan-ucits-etf-fund-fact-sheet-en-gb.pdf,
    accessed 2026-12-13, official page.

Reviewed earlier runs used for context (not as new evidence): 20261211T0300, 20261211T0600,
20261211T0900, 20261212T1500, 20261212T1800. Unreviewed: 20261213T0300 (cited as
"unreviewed", no claim depends on it).

Leads not accessed: Bailey, Borwein, López de Prado, Zhu (2014), Notices of the AMS (URL returned
HTML); Zakamulin (2014), Journal of Asset Management, DOI 10.1057/jam.2014.25 (blocked);
Geczy and Samonov, "Two Centuries of Multi-Asset Momentum", SSRN 2607730 (SSRN 403 from the
container, ICPSR link returned HTML); Marmi, Pacati, Renò, Risso (2013), International Journal of
Computational Economics and Econometrics 3(1/2), 91-101 (paywalled critique of Faber's GTAA);
Bhojraj and Swaminathan (2006), Journal of Business "Macromomentum" (not searched for full text).
