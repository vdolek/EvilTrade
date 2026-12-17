# Overnight "buy the dip" after 2020: evidence, costs and a free-data test

- Run: 20261217T1800_Overnight-Buy-The-Dip-After-2020
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-126   Decisions: D1, D6; user question U-22
- Research question: Does the overnight "buy the dip" rule (long equity index futures in the overnight window only after negative closing order flow; Boyarchenko, Larsen and Whelan) have evidence after 2020 and survive IBKR micro-futures costs, and can it be tested with free data (a proxy for closing order flow) before the user is asked to open a Databento account?
- Devil's advocate: no
- Length: about 3 600 words including tables and the pre-registration; kept as one run because the evidence, cost check and data question answer one decision (Q-126).

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. There is no independent peer-reviewed replication of the "buy the dip" variant after 2020;
     the published RFS 2023 version of Boyarchenko, Larsen and Whelan (BLW) ends its sample
     around 2020 to 2022. Related work on the overnight return (Lou, Polk and Skouras; Bondarenko
     and Muravyev; Hendershott, Livdan and Rösch) supports that the equity premium is earned
     mostly overnight, but does not test the conditional rule.
  2. On IBKR micro futures costs (about 2 to 4 bps per round trip, runs 20261216T0300 and
     20261217T1500, unreviewed) the rule's gross edge per trade (BLW: about 4 % a year from
     roughly half of the trading days, i.e. on the order of 3 bps per trade) is of the same order
     as the cost; I expect it to survive only marginally after commissions and to earn clearly
     less than buy and hold at 1x. It stays at best a low-correlation **complement**, not a way
     to beat buy and hold (D1 unchanged).
  3. A free daily-data proxy can test only a coarser version (whole close-to-open night,
     conditioned on the sign of the day's open-to-close or close-to-close return), not the
     1:30 to 3:30 ET window with signed order flow; so a free test can falsify the broad idea
     but cannot validate the BLW rule. The exact test needs 1-minute CME data (Databento credit,
     U-22 already answered yes by the user).
- **Why this prior:** run 20261216T0300 read BLW Table IX (net 4.04 % a year, Sharpe 1.10, beta
  0.02, 2004 to 2020) and found no replication; overnight-anomaly papers usually weaken after
  publication; the per-trade edge is a few bps, close to realistic costs.
- **What would refute or change it:** a peer-reviewed or central-bank paper showing the
  conditional overnight drift persisting in 2021 to 2026 data, net of commissions, with a return
  near or above buy and hold at 1x; or, conversely, evidence that the overnight drift reversed
  or vanished after 2020 (would turn the lead into "dropped"). For the free-data test, a
  conditional night return after down days that is no larger than after up days in 2021+ would
  count against the mechanism.
- **Own free-data test (pre-registered, PROTOCOL 4.7), run only if free daily OHLC data for SPY
  or an S&P 500 future can be downloaded licence-clean:**
  - Rule T1 (proxy): if the S&P 500 ETF/future's open-to-close return of day t is negative
    (proxy for negative closing order flow, since order imbalance and the day's return are
    positively related), hold long from the close of day t to the open of day t+1; otherwise
    flat. 1x notional, no tuning, no thresholds.
  - Comparators (descriptive, not candidates): unconditional close-to-open every night;
    close-to-open after up days; buy and hold close-to-close.
  - Samples: in-sample = data start to 2020-12-31 (covers BLW's 2004 to 2020); out-of-sample =
    2021-01-01 to latest. Nothing is fitted, so the split only separates pre- and
    post-publication periods.
  - Costs: 2.2 bps per round trip (IBKR micro futures commission plus one tick, run
    20261216T0300) as base, 4 bps as pessimistic; one round trip per active night.
  - Success criterion: out-of-sample mean net return per active night > 0 with t ≥ 2, **and**
    conditional-minus-unconditional difference > 0. Report annualised return, volatility,
    Sharpe, correlation with buy and hold, and deflated Sharpe with the honest trial count from
    `trials.md`. Logged in `trials.md` before results are read.
  - If no free licence-clean data are reachable, no test is run and the run says so.
- **Search plan:**
  - Sources: FRBNY staff report 917 and the RFS 2023 version; Google Scholar / SSRN / RePEc
    citations of BLW; peer-reviewed overnight-return papers (JFE, RFS, JFQA); exchange pages
    on closing auctions and imbalance data (NYSE, Nasdaq, Cboe) for free order-flow proxies;
    CME and IBKR fee pages already verified by runs 20261216T0300 and 20261217T1500 (re-open the
    key numbers).
  - Key terms: "overnight drift" Boyarchenko replication; "overnight drift" 2021 2022 2023 2024;
    "order imbalance" close overnight return reversal futures; "closing auction imbalance"
    free data; Bondarenko Muravyev "market return around the clock"; "overnight returns"
    after 2020.
  - Searches for the opposite answer: "overnight drift disappeared", "overnight returns
    negative 2022", "overnight return anomaly decline after publication", "night trading
    returns reversed".
  - Calculations: `tools/benchmark.py --grid` with derivatives tax
    (`--active-small-sales-exemption 0`) and break-even in bps per round trip; `--project` with
    pessimistic, base and optimistic gross returns for 250 000, 500 000 and 1 000 000 CZK.

## TL;DR

The overnight "buy the dip" rule has no surviving evidence after 2020. Its own authors report
that the 2:00 to 3:00 ET drift in S&P 500 E-mini futures "has averaged close to zero since
2021" (2021 to 2025). They also report that the link between closing order imbalance and the
overnight return, which is the signal of the rule, "has broken down" (#3, #4). Even in sample (2004 to 2020) the rule earned 4.04 %
a year net of spread against 8.95 % for holding the future (#1, #2). Its gross edge of about 4.8 bps
per trade is below the 7.0 bps per round trip it would need to match buy and hold after Czech
tax with MES costs (#12). No licence-clean free data could be reached for the pre-registered
proxy test, and the authors' post-2020 result makes a paid replication low-value. The user
does not need to open a Databento account for Q-126; the lead should be dropped (#14).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | BtD (long E-mini 1:30 to 3:30 ET only after negative closing order flow), 2004.1 to 2020.12: mean "6.07" % a year without costs (Sdev 2.95, Sharpe 1.78); with bid-ask costs "4.04" (Sdev 2.92, Sharpe "1.10", beta "0.02"); holding the E-mini "8.95" (Sharpe 0.42). Costs = best bid/ask only, no commissions. | [1] | p. 27; Table IX (a), (b) and caption | working-paper (FRBNY staff report; RFS 2023 version not opened) | low |
| 2 | The authors' own verdict on BtD: "while it does not beat a passive position in the market, it has a significantly higher Sharpe ratio". | [1] | p. 29 | working-paper | low |
| 3 | Post-publication, the same authors find the 2:00 to 3:00 window that earned "roughly 3.7 percent per annum has averaged close to zero since 2021" in S&P 500 E-mini futures, January 2021 to December 2025 (1,245 trading days); the same holds in NQ and YM. | [2] | Introduction; second chart notes | working-paper (central-bank research blog by the original authors, not peer-reviewed) | low |
| 4 | The order-imbalance signal itself weakened: standard deviation of end-of-day RSV fell "from 6.5 percent to 2.9 percent"; in 2021-25 the overnight return spread across imbalance bins "is much narrower" (chart "The Order-Imbalance–Overnight-Return Relationship Has Broken Down"); attributed to algorithmic liquidity providers slicing closing flow more finely. | [2] | sections "Why Has Overnight Drift Declined?" and "What Changed Between the Two Samples?" | working-paper | low |
| 5 | The authors' falsifiable prediction: if closing-imbalance dispersion widens back to its pre-2020 range, the drift "should reappear in the same 2:00–3:00 window". | [2] | "What Changed Between the Two Samples?" | working-paper | low |
| 6 | The NightShares overnight ETFs NSPY and NIWM (long index futures at the US close, sold at the US open) launched June 2022 and "were closed fourteen months later" (ETF costs likely also contributed). | [2] | section "Has the Drift Faded", NightShares paragraph | secondary (SEC filing not accessible) | medium |
| 7 | Independent pre-2020 support for the pattern: in E-mini futures, "4 hours around European open account for the entire average market return", Sharpe 1.6, "remain high after transaction costs" (sample end not readable in the abstract). | [4] | Abstract | abstract (peer-reviewed JFQA 2023) | medium (with #1, for the pre-2020 pattern only) |
| 8 | A competing explanation (overnight vs intraday news) explains a large part of the overnight effect in US stocks; its data end in 2022, so it adds no post-2020 test of the futures rule. | [5] | Abstract; data section | working-paper | low |
| 9 | The exact BLW signal (signed volume in the last hour) can be rebuilt from Databento's trades schema, whose `side` field marks the buy or sell aggressor. | [6] | field table, `side` | primary (vendor, own product) | high |
| 10 | No free long history of closing order imbalance was found: NYSE sells TAQ Order Imbalances (history from 14 May 2008); Databento's NYSE feed with imbalance data starts May 1, 2018. | [7], [8]; search log #16 | dataset page "History"; product page | primary (facts); own (absence of a free source) | high (facts); low (absence) |
| 11 | IBKR Ireland: E-micro futures (MES ...) "≤ 1,000 USD 0.25 /contract" plus exchange and regulatory fees; with CME USD 0.35 + USD 0.01 (run 20261217T1500, unreviewed) about USD 0.61 a side. | [9] | US futures table, E-micro row | primary | high (USD 0.25); exchange fee unreviewed |
| 12 | Own: BtD gross edge 6.07 % / ~126 trades = 4.8 bps per trade; spread 1.6 bps and MES commissions 0.32 bps per round trip leave about 2.9 bps (about 3.6 % a year) in sample. Break-even against buy and hold (benchmark 7 %, 3 years, 126 round trips, futures taxed yearly) is 8.87 % gross = 7.0 bps per round trip; grid 0.5 to 9.8 bps across benchmark 0 % to 10 %. | [1], [9], own | `data/per_trade_calc.md`, `data/grid_mes_btd.txt` | own | low |
| 13 | Own `--project` (gross 2.4 / 3.9 / 8.47 % a year incl. about 2.4 % cash yield, volatility 3 %, 126 round trips): after 10 years 1 000 000 CZK becomes 1 139 384 / 1 291 123 / 1 872 099 CZK against 1 933 582 CZK for buy and hold; same ratios at 250 000 and 500 000 CZK. Even the undecayed in-sample case trails. | own | `data/project_mes_btd.txt` | own | low |
| 14 | The pre-registered free-data proxy test (T1) was not run: Stooq was unreachable and Yahoo rate-limited (and not licence-clean); a broader attempt was blocked by this session's safety policy. T1 is logged in `trials.md` as registered, not run. | own | `data/search_log.md` #7 to #9 | own | low (review 2026-12-17: PROTOCOL 4.3 caps own rows at low; the record itself is not in doubt) |

Every row has its excerpt in `data/sources.md` (rows 12 to 14 point to `data/` files).

## Analysis

**1. What the rule was.** BLW explain the overnight drift as pay for liquidity providers.
When institutions sell heavily into the US close, dealers absorb the imbalance and carry it
overnight. They earn the discount back when European buyers arrive around 2:00 to 3:00 ET
(8:00 to 9:00 Prague). The BtD rule holds the E-mini from 1:30 to 3:30 ET only after a negative
closing order flow (#1). It trades on about half of all days and pays the spread only then. Run
20261216T0300 therefore kept it as the one short-horizon rule that survived costs. Even then
the authors said it "does not beat a passive position in the market" (#2). It was never a
candidate to beat buy and hold, only a low-correlation complement (PROTOCOL 4.6).

**2. Evidence after 2020.** The pre-registration expected no independent replication and a
weaker post-publication record. The outcome is stronger than expected, and it comes from the
originators themselves. In July 2026 they report that the 2:00 to 3:00 window has been flat in
2021 to 2025 for ES, NQ and YM (#3). The weakening also hits the BtD signal directly: closing
imbalances became half as dispersed, and the sort of overnight returns on imbalance bins
"is much narrower" (#4). The post does not give BtD figures for 2021 to 2025. With a flat
unconditional window and a narrow conditional spread, though, BtD cannot have kept much of its
4 % a year. This is an inference (low), not a reported number. The NightShares funds, built on
the same mechanism, closed after 14 months (#6). Their closure is only weak evidence, because
small ETFs close for reasons of size and cost. No source found an overnight-drift result
persisting after 2020 (search log #11, #17, #22).

**3. Costs.** MES costs about 1.9 bps per round trip: one tick of spread is 1.6 bps (implied by
BLW's own net-of-spread figures, Table IX) and commissions are 0.32 bps (#11, #12). That is
smaller than the 4.8 bps gross per trade in sample. The rule survived costs in sample, as
BLW found, but beating the benchmark is a different matter. Futures gains are taxed every year
at 15 % with no time test, against a benchmark held tax-free after three years. The rule would
then need 7.0 bps per trade at the 7 % benchmark (#12), which is 1.5 times its in-sample gross.
Its 1x exposure lasts two hours a day, so the account sits in cash about 92 % of the time. The
return comes from a sliver of the day, and the cash yield of the idle money (about 2.4 % in a
money-market ETF, run 20261217T1200, unreviewed) is the bigger part of the total in every
realistic scenario.

**4. Free-data testability.** The pre-registered proxy (sign of SPY's day return → hold close
to next open) could not be run, because no licence-clean free daily source was reachable from
this environment (#14). On reflection it would have been a weak test anyway, for three reasons.
(a) The close-to-open night (16:00 to 9:30 ET) is much wider than the 1:30 to 3:30 window and
includes the 8:30 to 10:00 opening reversal BLW describe. (b) The day's return is a noisy proxy
for last-hour signed volume. (c) The authors' own exact test with LSEG tick data already
answers the post-2020 question (#3, #4). The exact signal can be rebuilt from Databento CME
trades with the aggressor flag (#9), so the user's Databento credit (U-22) could replicate it.
That replication could only confirm or contradict a result by the originators that is already
negative. The value of information is low. Free closing-imbalance data for the cash market do
not exist in long history (#10).

**Strategy evidence checklist (PROTOCOL 4.4).**
1. Sample: S&P 500 E-mini, 2004.1 to 2020.12 for BtD (#1); post-publication 2021 to 2025 for the
   unconditional window (#3).
2. Out-of-sample: yes, post-publication by the authors, and it failed for the drift (#3); the
   order-imbalance link weakened (#4). No BtD figure was reported.
3. Costs: spread in the source, commissions added here (#12). Margin financing is negligible for
   a two-hour hold.
4. After publication (2020 working paper, 2023 RFS): flat (#3).
5. Independent replication: Bondarenko and Muravyev support the pre-2020 European-open pattern
   (#7), not the conditional rule. There is no independent post-2020 replication.
6. Multiple testing: BLW examined several windows and conditions. The conditional variant is
   the best of 6 strategies in Table IX. Here T1 was registered and not run (`trials.md`).
7. EU retail access: MES requires a KID check at IBKR (unverified, run 20261217T1500). The Eurex
   alternative does not fit, because the mechanism concerns the US close and the European open
   of a US contract. Leverage 1x for 2 hours, no shorting.
8. Feasible at 250 000 to 1 000 000 CZK: yes, mechanically. One MES contract is about
   USD 38 000, about 870 000 CZK at a rough 23 CZK/USD (own, low), so 1x needs about
   1 000 000 CZK. At 250 000 or 500 000 CZK even one MES exceeds 1x. That leaves only E-nano at
   3.84 bps per round trip, which is more than the in-sample net edge. Note: this makes the
   rule practically infeasible at 1x below about 900 000 CZK.
9. Net against the benchmark: behind in every scenario (#12, #13).
10. Return over time: pessimistic / base / optimistic gross 2.4 / 3.9 / 8.47 % a year, all
    including about 2.4 % cash yield. These are 0 %, 1.5 % (a quarter of in-sample gross) and
    6.07 % (in sample, no decay) from the rule itself. Volatility 3 %, maximum drawdown small in
    sample (BLW: no large losses), 126 round trips, position fraction 1. The 10-year results at
    1 000 000 CZK are 1 139 384 / 1 291 123 / 1 872 099 CZK against 1 933 582 CZK (#13). The base
    is chosen between the flat post-2020 window and the usual post-publication decay of
    anomalies. It is an assumption, low.

**Counter-arguments.** (a) The drift may return. The authors predict it will if imbalance
dispersion widens (#5), for example in a crisis; the 2020 COVID period was strong (#7). A
dormant rule with a monitored trigger is conceivable, but its parameters would be fitted after
the fact. (b) #3 and #4 come from a blog post, not a refereed paper, and BtD figures for
2021 to 2025 are not reported. A Databento replication could find that BtD kept a smaller
edge. Even then, at its best in-sample level, it would trail buy and hold (#13). (c) As a
complement it is uncorrelated (beta 0.02), but a complement that earns about 0 after 2020 adds
only costs.

**Deviations from the pre-registration.** The prior is confirmed, and the evidence against the
rule is stronger than expected: the originators' own post-publication data. The own proxy test T1
was not run (no reachable licence-clean data); the trial is logged as not run. The planned
search for closing-auction proxies found only paid sources. The RFS 2023 version was not opened,
and the working-paper version was used.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 drift "close to zero since 2021", 2021 to 2025, 1,245 days | [2] raw HTML, re-searched for the exact strings with a script | confirmed word for word | none |
| #1 Table IX: 6.07, 4.04, 1.10, 0.02, 8.95; costs from bid/ask; 2004.1 to 2020.12 | [1] pdftotext, Table IX and caption | confirmed | noted that costs exclude commissions |
| #4 RSV dispersion 6.5 % → 2.9 %; "weaker predictive link" | [2] | confirmed word for word | none |
| Confidence caps | PROTOCOL 4.3 | [2] is a non-refereed central-bank blog → `working-paper`, low alone; not independent of [1] (same authors) | #3 to #5 kept at low, not medium |

Extra counter-evidence search (search log #22, "buy the dip overnight E-mini order imbalance
strategy out-of-sample 2021 2025 returns"): nothing showing the rule or the drift working after
2020.

## Implications for EvilTrade

- **Q-126:** answered negatively. The overnight "buy the dip" rule should be **dropped** as a
  complement candidate. Its only post-publication evidence (the originators', 2021 to 2025) shows
  the drift gone and the signal weakened. Even undecayed, it trails buy and hold after Czech
  tax, and at 1x it fits only an account of about 1 000 000 CZK (one MES).
- **D1:** unchanged and slightly strengthened. The last cost-surviving short-horizon lead of run
  20261216T0300 is gone; the remaining leads are Q-106 (factor-zoo intraday, abstract only) and
  the leveraged combinations of run 20261217T0600.
- **D6 / U-22:** no Databento sign-up is needed for this question. Keep U-22's "yes" in reserve
  for a test with higher value of information.
- **Benchmark:** break-even 7.0 bps per round trip at 126 round trips (7 %, 3 years). The
  in-sample gross of 4.8 bps is below it.
- Questions for the user: None.


## Review note (2026-12-17, daily review 20261217T2100)

Row 14 carried `high` for an `own` row; PROTOCOL 4.3 caps own evidence at low, so it is set to low. This changes nothing in substance: the row only records that the free-data test was not run. Rows 1, 3, 4, 9 and 12 were confirmed against the live sources and by re-running `benchmark.py`.

## Open questions

Appended to the Inbox of `open-questions.md`:
- 2026-12-17 | 20261217T1800_Overnight-Buy-The-Dip-After-2020 | Strategies | D1 | P3 | Only if the overnight drift is reconsidered: has end-of-day order-imbalance dispersion in S&P 500 E-mini (RSV, last hour) widened back to its pre-2020 level (the condition under which Boyarchenko, Larsen and Whelan predict the drift returns)? Check yearly from published updates; a Databento replication of the BtD rule for 2021+ is worth the user's credit only if that happens.

## Sources

1. Boyarchenko, N., Larsen, L. C., Whelan, P., "The Overnight Drift", FRBNY Staff Report 917, Feb 2020, revised Aug 2022, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf, accessed 2026-12-17, full text (working-paper version of RFS 36(9) 2023).
2. Boyarchenko, N., Larsen, L. C., Whelan, P., "The Disappearing Overnight Drift", Liberty Street Economics, FRBNY, 1 July 2026, https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/, accessed 2026-12-17, full text.
3. RePEc / EconPapers record of SR917, https://econpapers.repec.org/RePEc:fip:fednsr:87539, accessed 2026-12-17, abstract only.
4. Bondarenko, O., Muravyev, D., "Market Return Around the Clock: A Puzzle", JFQA 58(3), 2023, 939-967, https://econpapers.repec.org/RePEc:cup:jfinqa:v:58:y:2023:i:3:p:939-967_1, accessed 2026-12-17, abstract only.
5. Glasserman, P., Krstovski, K., Laliberte, P., Mamaysky, H., "Does Overnight News Explain Overnight Returns?", arXiv 2507.04481v1, July 2025, https://arxiv.org/pdf/2507.04481, accessed 2026-12-17, full text.
6. Databento, "Trades" schema, https://databento.com/docs/schemas-and-data-formats/trades, accessed 2026-12-17, official page.
7. Databento, "NYSE Integrated" dataset, https://databento.com/datasets/nyse-integrated, accessed 2026-12-17, official page.
8. NYSE, "TAQ Order Imbalances", https://www.nyse.com/market-data/historical/taq-order-imbalances, accessed 2026-12-17, official page.
9. Interactive Brokers Ireland, "Commissions Futures", https://www.interactivebrokers.ie/en/pricing/commissions-futures.php, accessed 2026-12-17, official page.

Leads not accessed: SEC Form 497 of Unified Series Trust on the NightShares liquidation (2023-07-14, https://www.sec.gov/Archives/edgar/data/1199046/000158064223003676/nightshares497s.htm, HTTP 403 to automated tools); RFS 2023 published version of [1]; full text of [4] (sample end, cost level); Mendeley replication data of Jegadeesh and Wu (2021) on closing auctions (DOI 10.17632/dcrnzrmfxy.1); Lou, Polk and Skouras (2019) and Hendershott, Livdan and Rösch (2020) on overnight versus intraday returns.
