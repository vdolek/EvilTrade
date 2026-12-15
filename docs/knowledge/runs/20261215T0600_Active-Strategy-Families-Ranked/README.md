# Active strategy families ranked by post-publication, net-of-cost evidence of beating buy and hold in return

- Run: 20261215T0600_Active-Strategy-Families-Ranked
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-088 (reopens Q-012)   Decisions: D1, D5, D3
- Research question: Which active strategy families have the best post-publication,
  out-of-sample evidence of beating a buy-and-hold equity index in **return** net of realistic
  retail costs, and which can a Czech natural person implement (instruments, shorting,
  leverage, minimum size)?
- Devil's advocate: no (the plan asks to search as hard for decay and failure evidence as for
  support)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. **No family beats a buy-and-hold equity index in raw return, net of realistic costs and
     after publication, at 1x (unlevered) equity-like exposure.** The families with the best
     evidence (time-series momentum / managed futures, the volatility risk premium, betting
     against beta, value and momentum factors, carry) earn their premia as better risk-adjusted
     returns or diversification, not as higher raw return than equities.
  2. Expected ranking by strength of post-publication evidence: (a) time-series momentum /
     trend following in futures (century-long, many asset classes, but weak after 2009);
     (b) the volatility risk premium (option selling; positive but lower raw return than
     equities and crash-prone); (c) cross-sectional momentum (robust in sample, crash-prone,
     long-short; long-only versions near the market); (d) carry (currency carry crash risk);
     (e) betting against beta / low risk (needs leverage to beat the index in return; weaker
     after realistic costs); (f) short-term reversal (dead after costs).
  3. The only route to **higher return** than buy and hold with documented support is to add
     a diversifying premium **on top of** full equity exposure (for example equity plus a
     trend-following futures overlay, "return stacking"). This needs futures margin and
     account sizes well above 50 000 CZK per contract, which is moderate leverage; the
     expected gain is about 0 to 2 points a year with low confidence, because trend's excess
     return after 2009 was close to zero.
  4. For a Czech natural person with 2 000 to 100 000 CZK, at most one family is realistically
     implementable beyond plain index ETFs (UCITS factor ETFs or a single micro future), and
     none is expected to beat the benchmark after the 15 % tax with no exemption (U-14).
- Why this prior: earlier runs found anomalies about 0 net of costs after publication
  (run 20261211T0600), smart beta negative after listing, regional rotation losing after 2009
  (run 20261213T0600), intraday below cost (run 20261215T0300, unreviewed); finance theory
  says premia with high Sharpe ratios but low volatility cannot beat a 15 % to 20 %
  volatility asset in raw return without leverage.
- What would refute or change it: (i) peer-reviewed or regulator evidence that a family beat
  a broad equity index in raw net return after its publication date, in an implementable
  long-only or UCITS form (for example a momentum or quality factor ETF with a live record
  above the index after fees); (ii) evidence that trend following or another premium had a
  clearly positive excess return over cash after 2009 net of fees (live CTA indices), which
  would make an equity-plus-overlay design beat buy and hold; (iii) evidence that moderate
  leverage of a high-Sharpe premium is robust out of sample (for example volatility-managed
  portfolios surviving real-time tests).
- Search plan:
  - Peer-reviewed / working papers: Moskowitz, Ooi, Pedersen (JFE 2012); Hurst, Ooi, Pedersen
    (century of trend, industry study); Huang, Li, Wang, Zhou (JFE 2020, "Time series
    momentum: is it there?") and Kim, Tse, Wald (JFM 2016) as counter-evidence; Daniel and
    Moskowitz (momentum crashes, JFE 2016); Frazzini and Pedersen (BAB, JFE 2014) and
    Novy-Marx and Velikov ("Betting against betting against beta", JFE 2022); Koijen,
    Moskowitz, Pedersen, Vrugt (carry, JFE 2018); Moreira and Muir (JF 2017) and Cederburg,
    O'Doherty, Wang, Yan (JFE 2020) on volatility management; volatility risk premium and
    put-writing index studies (Cboe PUT/BXM, Israelov); McLean and Pontiff (JF 2016) and
    Chen and Velikov for decay.
  - Industry statistics: SG CTA / SG Trend index data, BarclayHedge CTA index, live
    managed-futures fund records; fund factsheets for UCITS momentum / quality / min-vol ETFs
    (own costs only).
  - Implementability: UCITS factor ETFs at Xetra, Eurex micro futures, ESMA rules on short
    selling and leverage for retail, PRIIPs KID requirement.
  - Searches for the opposite answer: "trend following outperforms stocks", "momentum ETF
    outperformance live", "factor investing works after publication", "return stacking
    evidence", "managed futures returns 2022", and for decay: "factor zoo", "managed futures
    performance after 2009", "betting against beta transaction costs".
  - Benchmark: `tools/benchmark.py` grid and `--project` for the top two or three families,
    with 15 % tax and `--active-small-sales-exemption 0` (U-14 yes; derivatives never exempt).

## TL;DR

No active strategy family has credible post-publication, net-of-cost evidence of beating a
buy-and-hold equity index **in return** that this user could capture with 2 000 to 100 000 CZK.
The families with the best evidence (trend following, the volatility risk premium, carry, low
beta, volatility management) earn their premia as diversification or better risk-adjusted
return, not as more return than equities: live trend-following funds earned about T-bills after
fees (#2, #3), the put-writing index trailed even the S&P 500 price index since its launch (#13),
and volatility management fails out of sample (#11). The only family with a live record above
the index is a **long-only momentum factor ETF held like the benchmark** (+1.3 points a year in
2016 to 2025, #8, #9), but the gap is statistically indistinguishable from zero (t = 0.57) and
reversed over the last five years; it needs no bot. A Czech natural person who trades actively
also pays 15 % tax every year while the benchmark is exempt after 3 years, so an active strategy
needs about 1.1 to 1.5 points a year of gross edge just to break even (#16).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Simulated time-series momentum (67 futures markets), 1880 to 2016: excess return over cash "11.0%" a year net of costs, "7.3%" after 2-and-20 fees, volatility "9.7%"; in "Jan 2010–Dec 2016" "6.2%" net of costs and "3.3%" after fees (Sharpe "0.41"). Excess over cash at about 10 % volatility, i.e. below the equity risk premium on a total-return basis in the recent decade. | [1] | Exhibit 1, p. 4 | copy (industry study by a trend manager, simulated) | low |
| 2 | Live CTAs: "1994-2007 CTA excess returns to investors (i.e., net of fees) averaged 85 basis points per annum over US T-bills, which is insignificantly different from zero"; 1994 to 2012 net excess returns "insignificantly different from zero" with gross "6.1%"; "no alpha relative to simple future strategies in the public domain". | [2] | WP abstract p. 1; RFS abstract | peer-reviewed (abstract) with full-text working paper | medium |
| 3 | Newedge Trend Index, "January 2009 to June 2013": "-0.8%" a year against "8.0%" in the prior five years; after crises trend returns are "less than half" those in no-crisis periods. | [3] | p. 3; abstract p. 2 | working-paper (funded by a CTA) | low |
| 4 | Asset-by-asset tests show "little evidence of TSM, both in- and out-of-sample"; the TSM strategy's profit is "virtually the same" as a sample-mean strategy that needs no predictability. | [4] | Abstract | abstract (peer-reviewed) | medium |
| 5 | Counterpoint: time-series momentum is significant "for each of the 58 liquid instruments" and "performs best during extreme markets". | [5] | Abstract | abstract (peer-reviewed) | medium |
| 6 | Cross-sectional momentum suffers "infrequent and persistent strings of negative returns" in "panic states, following market declines", contemporaneous with rebounds. | [6] | Abstract | abstract (peer-reviewed) | medium |
| 7 | Counterpoint: momentum profits "continued in the 1990s" after the 1993 publication, so not a product of data snooping. | [7] | Abstract | abstract (peer-reviewed) | medium |
| 8 | Live UCITS ETF NAV returns (USD), calendar years 2016 to 2025 as printed: momentum IWMO 4.05, 31.91, −2.97, 27.44, 27.90, 14.31, −17.87, 11.56, 29.80, 21.23; MSCI World SWDA 7.73, 22.45, −8.65, 27.76, 15.95, 21.90, −18.03, 23.86, 18.70, 21.16; 5-year annualised to 30 Nov 2026: IWMO "8.47", SWDA "10.35"; TER "0.25%" and "0.20%"; IWMO launched "03-Oct-2014". | [8] | Calendar year performance; cumulative and annualised performance tables | primary | high |
| 9 | From row 8: over 2016 to 2025 momentum returned 13.59 % a year against 12.26 % (+1.34 points, ahead in 6 of 10 years, t = +0.57); quality −0.54 points, enhanced value −2.80, minimum volatility −4.47 (t = −2.03). Including 2026 to November: momentum 12.66 % against 11.90 %. | [8], own calc | `data/factor_etf.txt` | own (recomputes primary inputs) | medium |
| 10 | Betting against beta's performance comes from construction that "effectively, but non-transparently, equal weight[s]" returns, with "$1.05" per dollar in the smallest 1 % of stocks; net of costs it earns its return "by tilting toward profitability and investment". | [10] | Abstract p. 1 | working-paper (published JFE 2022 not opened) | low |
| 11 | Volatility-managed portfolios: out of 103 strategies the managed versions "outperform in 53 cases" and the originals in 50; "reasonable out-of-sample versions generally earn lower certainty equivalent returns and Sharpe ratios" than the unmanaged portfolios. | [11] | Abstract p. 95; p. 96 | peer-reviewed | medium |
| 12 | The Cboe PUT index sells at-the-money one-month SPX puts monthly over a T-bill account; base date June 1, 1988, launch date "June 20, 2007". | [12] | Sections 1.1, 5 | primary | high |
| 13 | Since launch (2 July 2007 to 14 December 2026) the PUT index, which already includes T-bill interest, compounded 6.90 % a year with a 37.1 % maximum drawdown; the S&P 500 **price** index (no dividends) 8.16 % with 56.8 %. From 2010: 7.90 % against 11.33 % (drawdowns 28.9 % and 33.9 %). Before trading costs. | [13], own calc | `data/putwrite.txt` | own (recomputes primary index data) | medium |
| 14 | Carry predicts returns in many asset classes, but carry strategies are "commonly exposed to global recession, liquidity, and volatility risks". | [14] | Abstract | abstract (peer-reviewed) | medium |
| 15 | A managed-futures UCITS ETF (iMGP DBi, "DBMF:GY") trades on Xetra and aims to replicate the "pre-fee performance" of managed-futures hedge funds; a retail-accessible trend product exists, its live UCITS record is short (launched 2025). | [15] | Press release | primary (official page, issuer's own product) | high |
| 16 | Benchmark tool, account taxed yearly with no exemption against VWCE exempt after 3 years: break-even gross return over 3 years is 8.09 % (1 round trip a year) and 8.53 % (12) in the 7 % scenario, 11.61 % and 12.05 % in the 10 % scenario, 4.57 % and 5.01 % in the 4 % scenario, at all four account sizes; with 20 % volatility 8.62 % to 9.06 % in the 7 % scenario. | own calc with [16] | `data/grid.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### Ranking of the families

Ranked by the strength of evidence that the family would deliver **more money than buy and hold**
for this user, net of costs and Czech tax (not by Sharpe ratio).

| Rank | Family | Best evidence after publication | Beats the index in return? | Implementable for a Czech natural person at 2 000 to 100 000 CZK |
|------|--------|---------------------------------|----------------------------|----------------------------------------------------------------|
| 1 | Long-only momentum factor ETF, held | Live UCITS ETF 2016 to 2025 (#8, #9); momentum survived its 1993 publication (#7); crash risk (#6); anomalies lose about 58 % after publication (INDEX, run 11/0600) | Ahead by 1.3 points a year over 10 years, behind by about 1.9 points over the last 5; not significant | Yes: a UCITS ETF bought once and held; no bot; tax like the benchmark |
| 2 | Trend following / time-series momentum (futures) | Simulated century of positive excess return (#1, #5) against weak live results after fees (#2, #3) and weak statistical support (#4) | No as a standalone (excess over cash about 0 to 3 points at 10 % volatility). Only as an overlay on top of full equity exposure, which is leverage | Standalone: yes, through a UCITS managed-futures ETF (#15). Overlay: not at these sizes (one Eurex micro contract is about 149 000 CZK of exposure, unreviewed, run 20261215T0300) |
| 3 | Quality factor ETF, held | Live ETF −0.5 points a year (#9) | No (about equal) | Yes, no bot |
| 4 | Volatility risk premium (put writing) | Live index since 2007 below even the S&P 500 price index (#13) | No: about 1.3 points a year below the price index and more below total return | No at these sizes: index options and margin; not checked in detail |
| 5 | Carry | Broad but crash-prone (#14) | Not shown in return terms | Needs FX or futures, shorting and margin |
| 6 | Value, minimum volatility, betting against beta | Live ETFs −2.8 and −4.5 points (#9); BAB's edge is a construction artefact in microcaps (#10) | No | Value and min-vol yes as ETFs (they lose); BAB needs leverage and shorting |
| 7 | Volatility management / leveraged versions of premia | Fails out of sample in 103 strategies (#11) | No | Needs leverage |
| 8 | Short-term reversal, intraday momentum, pairs | Dead after costs (run 11/0600; unreviewed, run 20261215T0300) | No | No |

The decisive asymmetry is tax and timing. A strategy that trades realises gains every year and
pays 15 % with no exemption (U-14), while the benchmark compounds untaxed and passes the 3-year
test. The tool shows that this alone requires about 1.1 points a year of extra gross return with
one round trip and 1.5 points with twelve in the 7 % scenario (#16), and 1.6 to 2.1 points in the
10 % scenario. No family in the table has a reliable edge of that size after publication.

### Strategy evidence checklist (PROTOCOL 4.4) for the top two

**Long-only momentum factor ETF.** (1) Sample: one UCITS ETF, MSCI World Momentum, USD,
2016 to 2025 live; academic momentum US 1965 onwards. (2) Out of sample: yes, the ETF period is
after launch and after the 1993 publication. (3) Costs: NAV is net of the 0.25 % TER and internal
turnover; buying and selling the ETF is like the benchmark. (4) After publication: yes, positive
in 2016 to 2025, negative over the 5 years to November 2026. (5) Replication: momentum is widely
replicated (#7); a single ETF over one decade is not a replication. (6) Multiple testing: I looked
at four factor ETFs and report all four; picking the winner of four ex post is itself data
snooping. (7) EU retail: UCITS with KID, no shorting or leverage; availability at Trading 212 not
checked. (8) Account sizes: all four if fractional shares are available. (9) Against the
benchmark: base case equal, see the return-over-time line. (10) Return over time (own calculation,
`data/momentum_etf_projection.txt`, low confidence): gross 5.5 % / 7.0 % / 8.0 % against the 7 %
scenario (pessimistic: the 58 % post-publication decay and the recent 5-year shortfall; base:
anomalies about 0 net of the extra TER; optimistic: half the 2016 to 2025 gap), volatility about
16 % a year, drawdown about the index's, no round trips by the user, position fraction 1. After
10 years 2 000 CZK becomes 3 336 / 3 843 / 4 219 CZK against 3 883 CZK, and 100 000 CZK becomes
166 810 / 192 167 / 210 947 CZK against 194 156 CZK (held over 3 years, both tax-exempt).

**Trend following as a standalone fund (or own futures system).** (1) Sample: 67 futures markets
1880 to 2016 simulated (#1); CTA databases 1994 to 2012 live (#2). (2) Out of sample: the
pre-1985 decades are out of sample for the original study (#1), but live fund results after
fees are about zero over cash (#2). (3) Costs: simulated costs and 2-and-20 in #1; live fees in
#2. (4) After publication (2012): the 2010 to 2016 decade was the weakest (#1, #3); 2022 was a
record year (trade press only, not used as evidence). (5) Replication: contested (#4 against #5).
(6) Multiple testing: #4 argues the pooled t-statistic is unreliable. (7) EU retail: one UCITS
ETF (#15); own futures system needs margin and micro contracts. (8) Sizes: a diversified futures
system is infeasible below several hundred thousand CZK (own inference from the 149 000 CZK
contract, unreviewed run 20261215T0300); the ETF is feasible at all sizes. (9) Against the
benchmark: trails in every scenario of the projection. (10) Return over time (`data/projection.txt`,
low confidence): gross 2.0 % / 4.5 % / 7.0 % a year (cash in CZK about 2 % to 3 % plus an excess
return of 0 from #2, about 2 points from #1 after fees, and about 4 points in a good trend
decade), volatility 10 %, 1 round trip, taxed yearly. After 10 years 2 000 CZK becomes 2 352 /
2 893 / 3 543 CZK against 3 867 CZK; 100 000 CZK becomes 117 613 / 144 642 / 177 138 CZK
against 193 358 CZK; share of simulated paths above the benchmark 2 % / 10 % / 32 %.

Put writing was projected too for completeness (gross 4.0 % / 5.5 % / 7.0 %, 12 round trips,
half spread 0.05 %): 2 000 CZK becomes 2 523 / 2 855 / 3 226 CZK after 10 years, 100 000 CZK
126 138 / 142 757 / 161 322 CZK.

### Counter-arguments and limitations

- **Trend as an overlay could add return.** If a trend sleeve earns, say, 2 points over cash
  and is added on top of a full equity position (the "return stacking" idea), total return
  would beat buy and hold by about that amount less financing and fees. This is the strongest
  case for an active bot. It fails for this user on size (futures contracts are far above the
  account), on evidence (live net excess about 0, #2), on tax (futures gains every year, no
  exemption) and on the "no unhedged leverage" rule. A fund that does this inside a UCITS (one
  was reported in trade press in November 2026) was not opened and is a lead for later.
- **Momentum ETF could keep winning.** The 2016 to 2025 lead is real money, and momentum has
  survived thirty years after publication (#7). But one decade and one product cannot separate
  skill from the technology rally (Micron, AMD and Apple are top holdings in #8), the last five
  years went the other way, and momentum crashes are concentrated in rebounds (#6). It also is
  not what the user asked for: it is a passive tilt, not an active bot.
- **Simulated century versus live record.** #1 is written by managers of trend funds and is
  simulated; live CTA data (#2) is affected by reporting biases that, according to its authors,
  still leave an upward bias. Both readings point the same way for return against equities.
- **Data gaps.** Live CTA index providers (SG, BarclayHedge) and MSCI factsheets blocked this
  container, so the record after 2013 rests on the simulated 2010 to 2016 decade and on the
  Cboe and iShares data. The S&P 500 total-return series was not accessible; using the price
  index understates the gap to put writing, so the conclusion is conservative.
- **USD returns.** The factor ETF comparison is in USD; for a CZK investor both legs carry the
  same currency exposure, so the difference is unaffected to first order.

### Deviations from the pre-registration

- The prior is confirmed on its main point (no family beats the index in raw return net of
  costs and tax for this user). Ranking changed: long-only momentum rose from third to first,
  because its live ETF record is the only post-launch evidence above the index; trend following
  is second rather than first, because its live record after fees is about zero over cash.
- Betting against beta fell further than expected: its net return is a microcap and profitability
  tilt (#10).
- The planned SG CTA and BarclayHedge index data, and the MSCI factor factsheets, were not
  accessible; replaced by the Bhardwaj et al. study, the UCC paper and iShares ETF factsheets.
- Short-term reversal and intraday were not researched again; this run relies on run 11/0600 and
  the unreviewed run 20261215T0300.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #8 / #9 momentum ETF and SWDA calendar-year returns | IWMO and SWDA factsheets, downloaded again | Both rows identical to the archive | None |
| #11 volatility management 53 against 50 | Cederburg et al. PDF, downloaded again | Sentence found verbatim | None |
| #2 CTA net excess 85 bps | Yale ICF working paper, downloaded again | Sentence found verbatim | None |

Extra counter-evidence search: "evidence trend following managed futures beat equity index
return 2010-2025 net of fees academic paper" (search log #20). It returned a trade-press article,
AQR manager material and two arXiv preprints on trend-system design; none reports net-of-fee
returns above an equity index after 2009. Conclusion unchanged.

Confidence caps checked against PROTOCOL 4.3: abstract-only rows capped at medium; working papers
alone at low (#3, #10); the third-party copy of a simulated industry study at low (#1); own
calculations from primary data at medium only where they recompute primary inputs (#9, #13),
the tax break-even (#16) at low. Row #2 is medium (peer-reviewed abstract plus full-text working
paper of the same authors, not independent).

## Implications for EvilTrade

- **D1 (active part):** strengthens "no active bot beats buy and hold for this user" for the
  strategy-family question, at medium confidence: no family with post-publication evidence beats
  the index in return net of costs and yearly Czech tax at the user's sizes. The research should
  move to the direction conversation the user asked for (U-13 a) once runs 0900 to 1800 report.
- **D5:** unchanged (simple rule-based logic; no family gives the bot a reachable return source).
  Trend following is the most robust rule-based family, but it is a diversifier, not a return
  enhancer.
- **D3:** unchanged; nothing here supports swing or intraday.
- **D2:** a long-only momentum factor UCITS ETF is the only family-based instrument with a live
  record above the index. It is a passive tilt the user could hold next to VWCE without a bot;
  the evidence is weak (t = 0.57) and reversed over five years, so it is not a recommendation.
- **Benchmark comparison:** in the 7 % scenario an active strategy needs 8.1 % to 8.5 % gross a
  year to match the benchmark over 3 years at every account size; with 1 round trip that is a
  110 bps edge over the market, with 12 round trips about 13 bps per round trip above the market's
  own return (#16, `data/grid.txt`).

Questions for the user:
- The only family with a live record above the index (momentum factor ETF, +1.3 points a year in
  2016 to 2025, behind in the last 5 years, not statistically significant) is a passive tilt that
  needs no bot. Would a "momentum tilt for part of the money, no bot" count as a useful outcome
  for you, or is only an actively trading bot relevant? (This decides whether the first open question below is worth a
  run.)

## Open questions

- 2026-12-15 | 20261215T0600_Active-Strategy-Families-Ranked | Markets and products | D2, D1 | P2 | Long-only momentum factor UCITS ETF (IS3R / IWMO class, TER 0.25 %): is it available at Trading 212 with fractions, what is its Xetra spread, and does its live record against VWCE in CZK since 2014 (incl. 2026) justify a tilt next to VWCE, given momentum crash risk and a 5-year shortfall?
- 2026-12-15 | 20261215T0600_Active-Strategy-Families-Ranked | Strategies | D1, D5 | P3 | Equity plus trend in one UCITS fund ("return stacking", e.g. the Man trend-enhanced equity UCITS ETF reported in November 2026, or the iMGP DBi managed-futures UCITS ETF next to VWCE): costs, live record, leverage, PRIIPs category and Czech tax; is it the only legal way for a small account to hold equity plus a trend overlay?
- 2026-12-15 | 20261215T0600_Active-Strategy-Families-Ranked | Backtesting and data | D1 | P3 | Where can a natural person get live CTA index history (SG CTA / SG Trend, BarclayHedge BTOP50) after 2013? Both providers block automated access from the research container.

## Sources

1. Hurst, Ooi, Pedersen, "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1), Fall 2017. https://fairmodel.econ.yale.edu/ec439/hurst.pdf (third-party copy; original https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing, PDF not served). Accessed 2026-12-15. Third-party copy.
2. Bhardwaj, Gorton, Rouwenhorst, "Fooling Some of the People All of the Time", Yale ICF WP 08-21, 2008, https://repec.som.yale.edu/icfpub/publications/2429.pdf (full text); RFS 27(11) 2014 abstract, https://econpapers.repec.org/RePEc:oup:rfinst:v:27:y:2014:i:11:p:3099-3132 (abstract only). Accessed 2026-12-15.
3. Hutchinson, O'Brien, "Is this time different? Trend following and financial crises", UCC working paper, Feb 2014, https://www.ucc.ie/en/media/research/centreforinvestmentresearch/wp/TrendFollowingFeb2014.pdf. Accessed 2026-12-15. Full text.
4. Huang, Li, Wang, Zhou, "Time series momentum: Is it there?", JFE 135(3) 2020, https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794. Accessed 2026-12-15. Abstract only.
5. Moskowitz, Ooi, Pedersen, "Time series momentum", JFE 104(2) 2012, https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:228-250. Accessed 2026-12-15. Abstract only.
6. Daniel, Moskowitz, "Momentum crashes", JFE 122(2) 2016, https://econpapers.repec.org/RePEc:eee:jfinec:v:122:y:2016:i:2:p:221-247. Accessed 2026-12-15. Abstract only.
7. Jegadeesh, Titman, "Profitability of Momentum Strategies", JF 56(2) 2001, https://econpapers.repec.org/RePEc:bla:jfinan:v:56:y:2001:i:2:p:699-720. Accessed 2026-12-15. Abstract only.
8. BlackRock iShares UCITS ETF factsheets, November 2026 (IWMO, SWDA, IWQU, IWVL, MVOL), https://www.blackrock.com/americas-offshore/en/literature/fact-sheet/ (file names in `data/sources.md`). Accessed 2026-12-15. Official page.
9. Own calculation, `data/factor_etf.py`.
10. Novy-Marx, Velikov, "Betting Against Betting Against Beta", working paper Nov 2018 (JFE 143(1) 2022), https://mysimon.rochester.edu/novy-marx/research/BABAB.pdf. Accessed 2026-12-15. Full text (working-paper version).
11. Cederburg, O'Doherty, Wang, Yan, "On the performance of volatility-managed portfolios", JFE 138 (2020), https://www.lehigh.edu/~xuy219/research/COWY.pdf. Accessed 2026-12-15. Full text (author-hosted published version).
12. Cboe, "Cboe S&P 500 PutWrite Indices Methodology", https://cdn.cboe.com/resources/indices/governance/Cboe_SP_500_PutWrite_Indices_Methodology.pdf. Accessed 2026-12-15. Official page.
13. Cboe daily price histories PUT, BXM, SPX, https://cdn.cboe.com/api/global/us_indices/daily_prices/PUT_History.csv (and BXM, SPX). Accessed 2026-12-15. Official page (data); own calculation `data/putwrite.py`.
14. Koijen, Moskowitz, Pedersen, Vrugt, "Carry", JFE 127(2) 2018, https://econpapers.repec.org/RePEc:eee:jfinec:v:127:y:2018:i:2:p:197-225. Accessed 2026-12-15. Abstract only.
15. iM Global Partner, press release on the Xetra listing of the iMGP DBi Managed Futures UCITS ETF, https://www.imgp.com/press-release/europes-only-managed-futures-ucits-etf-now-available-on-deutsche-borse-xetra. Accessed 2026-12-15. Official page.
16. `tools/benchmark.py` runs: `data/grid.txt`, `data/projection.txt`, `data/momentum_etf_projection.txt`.

Leads not accessed: MSCI World Momentum and factor index factsheets (msci.com bot challenge);
SG CTA / SG Trend index pages (Incapsula block); BarclayHedge BTOP50 (Cloudflare block); NBER
w14424 and w20439 PDFs (HTTP 403); core.ac.uk copy of Huang et al. (HTTP 403); Cboe SPXTR history
(access denied); Novy-Marx and Velikov published JFE version; Man trend-enhanced UCITS ETF
documents (only trade press seen).

## Review note (2026-12-15, review 20261215T2100)
- Row #15: the press release opened is dated 3 February 2026 and announces the **Xetra listing** of the iMGP DBi Managed Futures UCITS ETF; it does not state that the fund was "launched 2025". The launch date of the UCITS fund was not checked. Conclusion unchanged (a retail-accessible managed-futures UCITS ETF exists; its live UCITS record is short).
- `data/grid.txt` keeps the benchmark's own 100 000 CZK exemption at its default; after U-14 (yes, 2026-12-14) it should be 0 for this user. At 3 years the benchmark is exempt by the time test, so row #16 is unchanged; the 1-year rows of the grid are slightly favourable to the benchmark's tax. No conclusion changes.
