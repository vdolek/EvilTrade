# Devil's advocate: self-run futures trend-following bot at 500 000 to 1 000 000 CZK

- Run: 20261216T0900_DA-Self-Run-Futures-Trend-Bot
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Inbox P1 (direction change 2, "which strategies of any horizon"), Q-031   Decisions: D1, D2, D3
- Research question: Devil's advocate against the positive lean "a self-run diversified futures trend-following bot at 500 000 to 1 000 000 CZK (micro futures, 1x leverage, no fund fees) beats buy and hold in return after costs and Czech tax".
- Length: about 3 200 words of text excluding tables and sources (soft limit 3 000); not split because the 1x arithmetic, the post-2010 data and the tax/benchmark run must be read together for the verdict.
- Plan: today's plan row for 09:00 ([20261216T0000_Daily-Plan](../20261216T0000_Daily-Plan/README.md)).
- Devil's advocate: yes (target: the positive lean that a self-run, fee-free, diversified futures trend bot at 1x notional beats buy and hold of VWCE in return after costs and Czech tax; plan [20261216T0000_Daily-Plan](../20261216T0000_Daily-Plan/README.md), slot 09:00)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** The target does **not** survive. Expected reasons, in order
  of weight:
  1. *The 1x notional cap.* Published trend portfolios (Moskowitz, Ooi and Pedersen 2012; Hurst,
     Ooi and Pedersen 2017) scale every market to a volatility target and reach about 10 % to
     15 % portfolio volatility only with gross notional of several times equity, because bond,
     rate and FX futures are low-volatility. Capped at 1x notional, a diversified book runs at
     an expected portfolio volatility of roughly 3 % to 6 %, so at a long-run Sharpe ratio of
     0.3 to 0.7 the excess return over cash is about 1 to 4 points a year, plus the interest
     on idle margin cash. Expected total gross about 3 % to 6 % a year against about 7 % for
     equities.
  2. *Granularity.* At 500 000 to 1 000 000 CZK many "micro" contracts are still large (Micro
     E-mini S&P 500 about 0.79 million CZK per run 20261216T0300, unreviewed), so a 1x book
     holds only a handful of markets and is far from the 50+ market diversification of the
     published evidence.
  3. *Post-2010 record.* Published and live trend returns after about 2009 are weak (run
     20261215T0600: live CTAs about T-bills after fees; simulated 2010 to 2016 excess 6.2 %
     before fees at 10 % volatility, i.e. with leverage).
  4. *Tax.* Futures gains are taxed at 15 % every year with no exemption and no loss
     carry-forward, against the benchmark's 3-year exemption (about 1.2 points a year in the
     7 % scenario, run 20261215T1800).
  The strongest case **for** the target, which this run will build honestly: a self-run bot
  saves the 2-and-20 fees (about 3.7 points a year in Hurst, Ooi and Pedersen's simulation);
  the 1x cap can be spent on high-volatility markets (equity indices, commodities, possibly
  regulated crypto futures) to reach equity-like volatility; trend had large gains in 2022;
  and the idle cash earns interest.
- **Why this prior:** reviewed runs 20261215T0600 (trend is a diversifier, not a return
  enhancer; live CTAs about T-bills after fees), 20261215T1800 (yearly tax drag) and
  20261215T1500 (contract sizes); today's unreviewed run 20261216T0300 (1x cap gives
  short-horizon rules high Sharpe but low return). The arithmetic of a volatility-targeted
  portfolio under a notional cap is mechanical.
- **What would refute or change it:** (a) a peer-reviewed or several consistent working
  papers showing that a trend portfolio at gross notional at or below 1x (or with a volatility
  that a 1x book can reach) earned more than an equity index after costs in post-2000 or
  post-2010 out-of-sample data; (b) evidence that typical 10 %-volatility trend programmes run
  at gross notional at or below about 1x (which would make the cap harmless); (c) evidence that
  trend restricted to high-volatility markets (equities, commodities, crypto futures) keeps a
  Sharpe ratio of about 0.5 or more after 2010, so that at about 15 % to 20 % volatility its
  return exceeds the index; (d) a live trend index or fund with net returns above world
  equities over 2010 to 2025.
- **Search plan:**
  - Kinds of sources: peer-reviewed journals (JFE, RFS, JF, JPM, J. Futures Markets, JBF,
    JFQA), working papers on author or institution pages (SSRN, NBER, university pages),
    trend index data pages (SG Trend, BarclayHedge BTOP50, DBi), UCITS fund documents (gross
    notional, leverage disclosed in KIDs and prospectuses), regulator data on fund leverage
    (SEC Form PF statistics, ESMA AIF statistics), CME and Eurex contract specifications,
    IBKR commission and interest-rate pages, Czech Income Tax Act (ITA s. 10, s. 8, s. 4).
  - Key terms: "time series momentum" out-of-sample after 2010; "trend following" "gross
    leverage" OR "notional exposure"; "managed futures" leverage Form PF; "century of evidence
    trend following"; "time series momentum" "volatility scaling" Kim Tse Wald; Huang Li Wang
    Zhou "time series momentum: is it there"; Goyal Jegadeesh time-series vs cross-sectional;
    "trend following" "unlevered"; "trend following" equity commodities only; "crisis alpha"
    2022; SG Trend index annual returns; micro futures contract unit CME (MES, MGC, MCL, M6E,
    micro treasury yield, micro bitcoin); IBKR interest paid on cash EUR CZK.
  - Searches for the opposite answer: "trend following beats stocks", "managed futures
    outperform equities long term", "time series momentum unlevered return higher than market",
    "trend following works with low leverage", "trend following 2022 2023 2024 returns record".
  - Calculations: own calculation of the expected return of a 1x-notional diversified trend
    book from published Sharpe ratios and per-market volatilities (in `data/`, marked `own`);
    a contract-granularity table at 500 000 and 1 000 000 CZK; `tools/benchmark.py --grid`
    and `--project` at 250 000, 500 000 and 1 000 000 CZK with `--active-small-sales-exemption
    0` for a pessimistic, base and optimistic gross return; break-even in bps per round trip.
  - Own backtest: **not planned.** Run 20261216T0600 (unreviewed) found no free, licence-clean
    daily continuous futures history ready in the repository, and the plan allows one only if
    such data is already available. If one is done after all, it will be pre-registered as a
    deviation in the Analysis and logged in `trials.md`.

## TL;DR

The target does **not** survive. The published trend-following evidence is for portfolios
that run at several times their equity in gross notional: the Moskowitz, Ooi and Pedersen
factor sizes each market to 40 % volatility, which with the paper's own market volatilities
implies about 3.8x gross notional (#1, own), and a live trend programme reports 297 % to
1 507 % gross leverage (#2). Cut to 1x, the same factor's excess return over cash was about
4.3 % a year before 2010 and about 1.3 % a year from 2010 to May 2026, gross of costs and tax,
while developed equities earned 9.6 % a year over cash in the later period (#3). Even
unscaled, at about 3.8x, trend earned 4.5 % against 9.6 % after 2010 and beat equities in
only 5 of 16 calendar years (#3). Under the user's limits (1x, futures taxed every year,
20 % drawdown stop) the realistic range is about 2 % to 3.5 % gross a year, against a
break-even of 8.2 % in the 7 % scenario; even the unhaircut 1990 to 2009 case (8.0 %) ends
behind buy and hold after 3, 5 and 10 years at every account size (#9). A trend bot at 1x is
a low-return diversifier, not a way to beat buy and hold.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The MOP 2012 factor sizes each position to "40%" ex-ante volatility and averages equally, giving a portfolio volatility of "12% per year" (1985 to 2009). With the paper's Table 1 volatilities (55 instruments, 1965 to 2009), that implies a gross notional of about **3.84x** equity on average: equity index futures 2.07x, commodities 1.42x, currencies 3.88x, bond futures 9.52x (2-year US: 1.86 % volatility, 21.5x). | [1], own calc | s. 4.1 p. 233; Table 1; `data/notional_from_mop_table1.txt` | own (recomputes peer-reviewed inputs) | low |
| 2 | Live trend programmes run far above 1x: Winton's trend-enhanced equity UCITS (100 % MSCI World plus 100 % trend) reports "Winton gross leverage 297%" (bonds duration-adjusted to 10-year equivalent, FX halved) and "UCITS – commitment leverage 1507%" (sum of notionals), November 2026. Hurst, Ooi and Pedersen scale their century portfolio to a "10%" volatility target. | [8], [7] | p. 1 "Risk overview" and notes 4-5; p. 2 | primary (fund's own report); copy | medium (with #1 for "published and live trend books run at several times 1x notional") |
| 3 | AQR's public TSMOM factor (MOP method, excess over cash, gross of costs), own calculation against the French developed-market excess return: 1990-07 to 2009-12 TSMOM 16.51 % a year (Sharpe 1.39) vs equities 3.84 %; **2010-01 to 2026-05** TSMOM 4.50 % geometric (Sharpe 0.40) vs equities **9.61 %**; 2016-01 to 2026-05 TSMOM 0.94 % vs 10.19 %. Scaled to 1x (÷3.84): 4.34 % before 2010, **1.32 %** after; an equity-plus-commodity book at 1x 10.74 % before, **1.10 %** after (Sharpe 0.17). TSMOM beat developed equities in 5 of 16 years 2010 to 2025. | [2], [3], own calc | `data/tsmom_vs_equity.txt` | own (public data, published method) | low (alone); medium (with #5, #6 for "no return edge over equities after 2009") |
| 4 | Live managed-futures index BTOP50 (net of fees, at fund leverage): 2022 "14.88%", 2023 "-1.85%", 2024 "5.50%", 2025 "3.06%", 2026 "10.74%*" (estimate); SG Trend Index 2026 YTD "12.47%" (estimate). Own: 2022 to 2025 BTOP50 5.2 % a year vs developed equities' excess return 5.4 % a year plus cash; 2026 is trend's best recent year, roughly level with equities (Jan to Oct 2026 developed equities about 10.0 % total). | [9], [10], [3], own | YTD columns; `data/tsmom_vs_equity.py` inputs | primary (index provider's page); own | medium |
| 5 | Without volatility scaling, "time series momentum and a buy-and-hold strategy offer similar cumulative returns, and their alphas are not significantly different" (55 futures, 1985 to 2009). | [4] | Abstract | abstract (peer-reviewed) | medium |
| 6 | Asset-by-asset tests show "little evidence of TSM, both in- and out-of-sample"; the strategy's profit is "virtually the same" as a sample-mean strategy without predictability. Post-2008 weakness "is explained by an increased level of pairwise correlations". | [5], [6] | Abstracts | abstract (peer-reviewed); working-paper abstract | medium (with #5) |
| 7 | Contract sizes block a diversified 1x book: Micro-DAX "EUR 1" per point (about 0.6 million CZK at DAX near 25 000), Euro-Bund "EUR 100,000" nominal (about 2.4 million CZK); Micro-EURO STOXX 50 about 147 000 CZK and Micro E-mini S&P 500 about 0.79 million CZK (unreviewed, run 20261216T0300). At 500 000 CZK and 1x the book holds about 3 contracts in total; no bond future fits even at 1 000 000 CZK. | [12], [13], own | Contract value tables; `data/granularity.md` | primary + own | high for contract values; low for the book size |
| 8 | Idle margin cash at IBKR Ireland earns "1.917%" on EUR above 10 000 and "1.753%" on CZK above 250 000 (16 Dec 2026); the first USD 10 000 equivalent earns nothing. | [11] | Rates table | primary | high |
| 9 | `benchmark.py` (futures, no exemption, 8 round trips a year at full notional, 2.16 bps per round trip): break-even gross 8.22 % in the 7 % scenario over 3 years (4.70 % at 4 %, 11.75 % at 10 %); `--project` 2.0 / 3.5 / 8.0 % gross: after 10 years 1 000 000 CZK becomes 1 163 100 / 1 317 661 / 1 898 544 CZK vs 1 933 582 CZK for buy and hold (same ratios at 250 000 and 500 000 CZK). | own calc, [11] | `data/grid_trend_1x.txt`, `data/project_trend_1x.txt` | own | low |
| 10 | The 20 % drawdown stop: the 1x diversified book never fell 20 % (max −6.7 %, monthly, 1990 to 2026); the 1x equity-plus-commodity book fell 30.9 % and first crossed −20 % in February 2012. | [2], [3], own | `data/dd_stop_check.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**The strongest case for the target.** A self-run bot pays no 2-and-20: in Hurst, Ooi and
Pedersen's simulation that is the gap between 11.0 % and 7.3 % excess a year over a century
and between 6.2 % and 3.3 % in 2010 to 2016 (reviewed run 20261215T0600, #1 there; image in
[7]). Run 20261215T0600's main objection, that live CTAs earned about T-bills **after fees**,
therefore does not transfer one to one to a fee-free bot. Trend also has a century of
positive returns, strong crisis years (2022: BTOP50 +14.88 % while developed equities fell
18.8 % over cash, #3, #4) and a good 2026 (#4). Idle collateral earns about 1.9 % (#8). And
the 1x cap could be spent on high-volatility markets (equity indices, commodities) instead of
bonds, to reach near-equity volatility.

**Why it fails anyway.**

1. *The 1x cap removes most of the return, not just the fees.* Trend's published returns
   come from a book that runs at about 4x gross notional (#1) and live programmes run at 3x
   duration-adjusted, 15x by sum of notionals (#2). Volatility targeting is the engine:
   without it trend's return looks like buy and hold of the same futures (#5). Divided by
   3.84, the factor's excess return after 2010 is 1.3 % a year (#3). That is what a fee-free
   bot at 1x could at best have earned, before costs and tax, against 9.6 % for equities.
2. *Spending the cap on volatile markets does not rescue it.* The equity-plus-commodity
   variant at 1x had about 9 % volatility and 10.7 % excess before 2010, but only 1.1 % after
   2010 and about −0.5 % in the last ten years, with a 31 % drawdown that would have tripped
   the 20 % stop in 2012 (#3, #10). Its sub-factors were the weakest part of trend after 2010.
3. *Even with leverage it lost to equities after 2009.* Unscaled TSMOM, at about 3.8x, earned
   4.5 % over cash against 9.6 % (#3), beating equities in 5 of 16 years. The leverage that
   the user does not allow would not have been enough either.
4. *Granularity.* The published evidence diversifies across 55 to 67 markets. At 500 000 CZK
   and 1x the bot can hold about three contracts (#7): one or two Micro-EURO STOXX 50, a micro
   commodity or two, and no bond future at all, since one Euro-Bund is about 2.4 million CZK.
   That is a concentrated equity and commodity timing book, i.e. the weak variant in point 2.
5. *Tax.* Futures gains are taxed at 15 % every year with no exemption and no loss
   carry-forward (DECISIONS D7, reviewed run 20261215T1800), so a trend bot needs 8.2 % gross
   to match buy and hold's 7 % (#9).
6. *The statistical base is thinner than the century suggests.* Asset-by-asset tests find
   little predictability in or out of sample (#6), and post-2008 weakness is tied to high
   correlations (#6), which have no reason to vanish.

**Does 2026 change anything?** SG Trend +12.5 % and BTOP50 +10.7 % (estimates, #4) are good,
but at fund leverage, and roughly level with equities in the same year; at 1x the bot's share
of such a year would be about a quarter of it. One good year is not evidence of a lasting
return edge (base rate: 5 of 16 years, #3).

**Strategy evidence checklist (PROTOCOL 4.4)** for a self-run diversified trend bot at 1x:

1. *Sample:* MOP factor 1985 to 2026 (58 futures and forwards, AQR's updated data, #3);
   simulated century 1880 to 2016 (#7); live BTOP50 2022 to 2026 (#4).
2. *Out of sample:* yes, 2010 to 2026 is after the MOP sample and 2012-06 on after
   publication: Sharpe 0.40 / 0.34 against 1.39 before (#3).
3. *Costs:* the AQR factor is gross of costs; HOP's simulated costs leave out rolls (#7). This
   run charges 8 full-notional round trips a year at 2.16 bps (IBKR fixed commission plus one
   tick, run 20261216T0300, unreviewed), about 0.17 % a year (#9); for micro commodity
   contracts the cost per round trip is likely higher (not verified).
4. *After publication:* weaker (#3, #6).
5. *Independent replication:* many papers replicate TSMOM in sample; the strongest critical
   replications (#5, #6) are not from its authors.
6. *Multiple testing:* the 12-month rule is the canonical one; no tuning here. Two scaled
   variants are logged in `trials.md`.
7. *Access:* exchange futures at IBKR Ireland, no KID issue for futures (D2); margin far below
   notional, so the 1x cap must be enforced by the bot.
8. *Account sizes:* not feasible as a diversified book below several million CZK at 1x (#7).
   250 000 to 1 000 000 CZK hold one to six index contracts and almost no other markets.
9. *Net against the benchmark:* behind in every 3 to 10-year case at every account size (#9).
10. *Return over time:* gross range derived as cash (about 1.9 %, #8) plus 1x trend excess:
    pessimistic 2.0 % (2016 to 2026 excess about 0), base 3.5 % (2010 to 2026 1.1 to 1.3 %
    plus cash, rounded up for the fee-free bot and the strong 2026), optimistic 8.0 %
    (1990 to 2009 equity-plus-commodity at 1x, about 6.2 % geometric over 1990 to 2026 plus
    cash, no publication haircut). Volatility 3 % (diversified) to 9 % (equity-plus-commodity);
    10 % used in the Monte Carlo. Max drawdown 7 % to 31 % (#10). About 8 round trips a year
    at position fraction 1. `--project` (#9, `data/project_trend_1x.txt`), 7 % benchmark:

| Start | Gross | 1 year | 3 years | 5 years | 10 years | Benchmark 10 years |
|-------|-------|--------|---------|---------|----------|--------------------|
| 250 000 | 2.0 % | 253 121 | 261 043 | 269 213 | 290 775 | 483 396 |
| 250 000 | 3.5 % | 256 299 | 270 999 | 286 543 | 329 415 | 483 396 |
| 250 000 | 8.0 % | 265 833 | 302 380 | 343 952 | 474 636 | 483 396 |
| 500 000 | 2.0 % | 506 242 | 522 086 | 538 427 | 581 550 | 966 791 |
| 500 000 | 3.5 % | 512 598 | 541 999 | 573 086 | 658 830 | 966 791 |
| 500 000 | 8.0 % | 531 666 | 604 761 | 687 905 | 949 272 | 966 791 |
| 1 000 000 | 2.0 % | 1 012 484 | 1 044 173 | 1 076 854 | 1 163 100 | 1 933 582 |
| 1 000 000 | 3.5 % | 1 025 196 | 1 083 998 | 1 146 172 | 1 317 661 | 1 933 582 |
| 1 000 000 | 8.0 % | 1 063 331 | 1 209 521 | 1 375 810 | 1 898 544 | 1 933 582 |

Probability of ending above the benchmark at 10 years (volatility 10 %): 2 %, 4 % and 42 %.
**Scenario grid** (`data/grid_trend_1x.txt`, 3 years, 8 round trips): break-even gross 0.03 %
(0 % scenario), 4.70 % (4 %), 8.22 % (7 %), 11.75 % (10 %); with 20 % volatility 1.06 %,
5.43 %, 8.75 %, 12.10 %. In bps per round trip: 0.3, 58.7, 102.8 and 146.9 bps (12 round
trips: 0.9 to 98.6 bps). The conclusion holds in every scenario except a 0 % equity world,
where any positive trend return wins; that is the scenario in which the trend book is a
useful complement, not a return enhancer.

**Counter-arguments and limitations.**
- The notional estimate (#1) uses 1965 to 2009 volatilities and ignores correlation-based
  scaling; bond volatility after 2010 was lower, which would make the true leverage higher,
  not lower. A smarter 1x book (risk parity across 3 to 6 markets, different signals) could do
  better than a straight division, but its Sharpe ratio would also have to be well above the
  0.2 to 0.4 seen after 2010 to reach equity returns at 1x volatility of 3 % to 9 %.
- The AQR factor is AQR's own reconstruction, updated with changing data sources (#2), not an
  investable track record; MOP's sample and data are not identical to it.
- "Trends Everywhere" (JOIM 2020) reports out-of-sample trend profits on 82 new markets; not
  accessible here. It would add Sharpe-ratio evidence, not change the 1x arithmetic.
- The equity benchmark had an unusually strong 2010 to 2026 (developed 9.6 %, US 12.9 % over
  cash). In a weak equity decade (1990 to 2009: 2.7 % over cash) the 1x trend book would have
  won (#3). That is exactly the "complement" case PROTOCOL 4.6 asks to report separately.

**Deviations from the pre-registration.** None in method. The prior is confirmed and
sharpened: the expected 1x volatility of 3 % to 6 % is right for the diversified book (3.3 %)
and the expected excess of 1 to 4 points was too optimistic for the period after 2010 (about
1.3). New: even full leverage lost to equities after 2009. The own calculation uses public
factor data, not a backtest of contract prices, so no `tools/backtest/` code was written;
the two scaled variants are logged in `trials.md` as a precaution.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 40 % per position, 12 % portfolio volatility, Table 1 vols | MOP PDF re-extracted with pdftotext | Word for word; 3 rows with a pdftotext minus sign (\x02) were missed by the first parser and fixed (55 instead of 51 instruments, 3.84x instead of 4.00x) | Script and figures updated |
| #3 TSMOM vs equities after 2010 | AQR xlsx and French CSVs re-read by script; OLS check that "ALL" is the instrument-weighted average (weights 0.41/0.16/0.19/0.23, sum 1.00) | Confirmed; equity-plus-commodity notional corrected from 1.60x to 1.745x (50/50 of the two sub-factors) | Figures updated |
| #2 Winton 297 % / 1 507 % | PDF re-extracted | Word for word; marked as a marketing communication, used only for its own leverage figure | None |

Confidence caps: #3 and #9, #10 are `own` and stay low alone; #3 rises to medium only for the
statement shared with peer-reviewed #5 and #6. #4 is primary index data at medium (estimates
for 2026). #7 contract values high, book size low.
Extra counter-evidence search (log #28, #29): "trend following without leverage returns
comparable to equities" and "time series momentum beats equity index after 2010 out of sample"; they found no study of a 1x trend
book beating equities in return, only claims of "equity-like returns" at fund leverage and secondary reports of weak
out-of-sample results on equity index futures (2010 to 2018). The conclusion stands.

## Implications for EvilTrade

- **D1 (active part):** strengthens "no active bot beats buy and hold for this user" for the
  most evidence-backed position-horizon family at the new account sizes. The larger account
  and the absence of fund fees do not overcome the 1x cap, granularity and yearly tax.
- **D3:** position-horizon trend at 1x gives no return edge; consistent with the 03:00 run for
  short horizons (unreviewed, run 20261216T0300).
- **D2:** a diversified futures trend book needs several million CZK at 1x because of
  contract sizes (no bond future fits under 1 000 000 CZK).
- **Complement, not success (PROTOCOL 4.6):** a 1x diversified trend book is a low-volatility
  (about 3 %), low-drawdown (about 7 %), negatively correlated (−0.2 to −0.3) diversifier that
  earns about cash plus 0 to 1.5 points. Reported as such; the user already holds equities,
  and a UCITS managed-futures ETF (run 20261215T0600) would give the same exposure without a
  bot, but with fees.
- **Leverage:** the only route to trend's published returns is the leverage the user excluded
  (PROTOCOL 4.6); and even that lost to equities after 2009 (#3), so this run gives no
  evidence that would justify asking him to relax it.

Questions for the user: None.

## Open questions

- 2026-12-16 | 20261216T0900_DA-Self-Run-Futures-Trend-Bot | Strategies | D1, D6 | P2 | Would a "trend on top of equities" design within 1x (hold the index future or VWCE at a fraction below 1x and trade only the remaining notional on trend signals, or cut equity exposure to 0.5x when trends are negative) beat buy and hold after Czech tax on the AQR TSMOM^EQ data 1990 to 2026? Earlier runs found monthly SMA overlays give no return edge; only worth a slot if the 18:00 run lists trend as a remaining candidate.
- 2026-12-16 | 20261216T0900_DA-Self-Run-Futures-Trend-Bot | Backtesting and data | D6 | P3 | May AQR's public factor data (TSMOM, Century of Factor Premia) be committed to this public repository, or only download scripts and derived statistics? Their terms of use were not read in this run.

## Sources

1. Moskowitz, Ooi, Pedersen, "Time series momentum", Journal of Financial Economics 104(2),
   2012, 228-250. https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf
   (author's page, published version). Accessed 2026-12-16. Full text.
2. AQR Capital Management, "Time Series Momentum: Factors, Monthly", data to 2026-05.
   https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly. Accessed
   2026-12-16. Official page (data file).
3. Kenneth R. French Data Library, Developed 3 Factors and Fama/French 3 Factors, created
   with the 202610 database. https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html.
   Accessed 2026-12-16. Official page (data file).
4. Kim, Tse, Wald, "Time series momentum and volatility scaling", Journal of Financial
   Markets 30, 2016, 103-124. https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124.
   Accessed 2026-12-16. Abstract only.
5. Huang, Li, Wang, Zhou, "Time series momentum: Is it there?", JFE 135(3), 2020, 774-794.
   https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794. Accessed
   2026-12-16. Abstract only.
6. Baltas, Kosowski, "Demystifying Time-Series Momentum Strategies", working paper, 2015.
   https://spiral.imperial.ac.uk/handle/10044/1/41472. Accessed 2026-12-16. Abstract only.
7. Hurst, Ooi, Pedersen, "A Century of Evidence on Trend-Following Investing", Journal of
   Portfolio Management 44(1), 2017. https://fairmodel.econ.yale.edu/ec439/hurst.pdf
   (third-party copy; original https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing).
   Accessed 2026-12-16. Third-party copy.
8. Winton Capital, "Winton Trend Enhanced Global Equity (UCITS) Monthly report - November
   2026". https://cdn.winton.com/pdfs/WTEG-Retail-Monthly-Report.pdf. Accessed 2026-12-16.
   Official page (marketing communication; used only for its own leverage figures).
9. BarclayHedge, "BTOP50 Index".
   https://portal.barclayhedge.com/cgi-bin/indices/displayHfIndex.cgi?indexCat=Barclay-Investable-Benchmarks&indexName=BTOP50-Index.
   Accessed 2026-12-16. Official page.
10. BarclayHedge, "SG Prime Services Indices".
    https://portal.barclayhedge.com/cgi-bin/indices/displayIndices.cgi?indexID=sg. Accessed
    2026-12-16. Official page.
11. Interactive Brokers Ireland, "Interest Rates".
    https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php. Accessed
    2026-12-16. Official page.
12. Eurex, Micro-DAX Futures contract specifications.
    https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Futures-2615492. Accessed
    2026-12-16. Official page.
13. Eurex, Euro-Bund Futures contract specifications.
    https://www.eurex.com/ex-en/markets/int/long-term-interest-rates/fix/government-bonds/Euro-Bund-Futures-137298.
    Accessed 2026-12-16. Official page.
14. Cambridge Associates (Lohmeyer, Miller), "Befriend the Trend: An Overview of Managed
    Futures Investing", 2014.
    https://publishedresearch.cambridgeassociates.com/wp-content/uploads/2014/10/Befriend-the-Trend-1.pdf.
    Accessed 2026-12-16. Full text (used in Analysis only).

Leads not accessed: Babu, Levine, Ooi, Pedersen, Stamelos, "Trends Everywhere", JOIM 18(1)
2020 (login required); Baltas and Kosowski full text (SPIRAL PDF 404); CME micro contract
specifications (403); Eurex micro factsheet PDF (503); Barclay CTA Index and Systematic
Traders full history (empty response); SG Trend Index history (Société Générale page without
data).

## Review note (2026-12-16, review 20261216T2100)

- #8: the IBKR interest page re-opened at 21:10 Prague shows EUR 2.074 % and CZK 1.834 % (BM − 0.5 %
  and BM − 2 %), not 1.917 % and 1.753 %; the rates follow a daily benchmark. The structure (nothing
  on the first EUR 10 000 / 250 000 CZK) is confirmed. Run 20261216T1800 adds that accounts below a
  NAV of USD 100 000 receive only a proportional rate, so the cash part of the 1x trend book is lower
  than assumed at 250 000 to 500 000 CZK (its #6 gives the corrected projection). Result: partly
  confirmed; the conclusion (the target does not survive) is unchanged and strengthened.
