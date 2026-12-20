# Live, net-of-cost results of retail automated traders

- Run: 20261220T1800_Live-Results-Retail-Algo-Traders
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-033   Decisions: D1, U-24
- Research question: What do peer-reviewed or regulator studies show about the live, net-of-cost results of retail automated traders (broker API accounts, expert advisors, copy and signal trading, robo-style rule bots), as opposed to backtests?
- Devil's advocate: no
- Length: about 3 000 words of text plus the Sources list; not split because the regulator data, the copy-trading literature and the backtest-to-live haircut answer one base-rate question together.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** (1) No peer-reviewed or regulator study measures the live
  results of retail *API / expert-advisor* bots directly at scale; the closest evidence comes
  from (a) copy and social trading platforms (eToro-type data, ESMA/AMF warnings), (b) retail
  FX/CFD account data, where automated accounts are a sub-group, and (c) crowd-sourced algorithm
  platforms (Quantopian). (2) Where live automated or copied accounts are measured, the majority
  lose money net of costs (expected 60 to 85 %), and fewer than about 10 to 20 % beat a passive
  equity benchmark over a year or more. (3) Live results fall far short of the same strategies'
  backtests or advertised track records (expected haircut of half or more of the backtest
  Sharpe ratio), and published signal-marketplace records are inflated by survivorship and
  selection. (4) Copy trading moves followers' results towards those of the leaders, but the
  leaders' edge does not persist well enough to beat buy and hold after fees. (5) Robo-advisors
  (passive rule bots) track their benchmarks minus fees, so the only "bot" class with a positive
  live record relative to doing nothing is the passive one.
- **Why this prior:** run 10/0300 found 2/3 to 97 % of retail short-term traders lose money and
  only about 1 % persist profitably, and found no direct study of retail algo bots; the Quantopian
  cohort showed backtest Sharpe ratios hardly predict live ones (R² < 0.025). Run 17/1100 found
  fund outperformance persists no better than chance. Automation removes some behavioural errors
  (disposition effect, overtrading on attention) but not the missing gross edge.
- **What would refute or change it:** a peer-reviewed or regulator study showing that a
  material share (say 30 % or more) of live retail automated, copied or signal accounts beat a
  passive benchmark net of costs over at least a year, or that automation materially improves
  retail traders' net results compared with manual trading (e.g. less disposition effect and
  better net returns), or that top copy-trading leaders persist out of sample net of fees.
  A finding that live haircuts are small (live Sharpe close to backtest) would also weaken the
  "backtests are not evidence" part of D1.
- **Search plan:** (i) regulators: ESMA statements and Q&A on copy trading and social trading
  (2023 to 2026), AMF / FCA / CySEC / ASIC / CFTC studies of retail FX/CFD and automated or copy
  trading, ESMA CFD loss statistics by account type; (ii) peer-reviewed: social / copy trading
  performance (eToro and similar platforms: Pelster, Breitmayer, Hirshleifer; Apesteguia,
  Oechssler, Weidenholzer; Heimer and Simon; Doering, Neumann, Paul), retail FX broker data with
  algorithmic accounts, MetaTrader expert advisors, signal marketplaces (survivorship), robo-advisor
  live performance (e.g. D'Acunto, Prabhala, Rossi; Rossi and Utkus), algorithmic trading by
  individuals (e.g. Indian SEBI algo data, Korean or Chinese retail algo studies); (iii) backtest
  vs live: Quantopian (already in 10/0300), Bailey/López de Prado style evidence, live hedge-fund
  or CTA record vs backtest. Key terms: "retail algorithmic trading performance", "expert advisor
  live", "copy trading performance", "social trading returns", "signal providers survivorship",
  "robo-advisor performance", "automated trading individual investors". **Opposite answer:** at
  least two searches for evidence that retail algorithmic or copy traders *outperform* (e.g.
  "retail algorithmic traders outperform manual", "copy trading leaders persistent outperformance",
  "automation reduces disposition effect returns").

## TL;DR

There is now direct regulator evidence on live retail automated traders, and it confirms the prior.
In Australia's FY 24 CFD data, **62.22 % of 8 873 retail clients who traded through algorithms and
66.53 % of 26 243 copy-trading clients were loss-making**, barely better than the 68.42 % of all retail
clients [#1, #2]. In India, individuals flagged as algo users (15 % of 84.2 lakh traders, a flag that
also catches broker auto square-offs) carried about 30 % of individuals' gross derivatives losses, while
99 % of institutional profits went to algo entities [#3, #4]; losses persist and only 0.5 % of continuing
traders were profitable in all five years [#5]. Copy and social trading does not beat the market on
average, popularity and past returns do not persist, and copying raises risk taking [#7 to #11]. The
best measured backtest-to-live haircut is a median Sharpe ratio of 1.20 in backtests against 0.31 live,
with only 8.4 % of strategies holding up [#13]. **The base rate for a retail bot is a net loss in absolute
terms and a shortfall against buy and hold; automation itself is not the edge.** The only "bots" with a
positive live record for individuals are passive ones (robo-advisers), whose gain comes from
diversification and fewer biases, not from beating the market [#15].

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Australia FY 24 (1 Jul 2023 to 30 Jun 2024), 52 CFD issuers: retail clients trading via "Algorithmic trading" 8,873, "62.22%" loss-making; "Copy trading" 26,243, "66.53%"; managed accounts 121, "52.89%". | [1] | Appendix 2, Table 11, p. 22 | primary | high (fact of record); as an empirical base rate medium alone, high with #3 |
| 2 | Same data, all retail clients: "68% of retail clients lost money, with net losses of $458 million (including $73 million in fees)"; "32% ... made money" ($172 m net); "The more clients trade, the more they lose". ASIC flags concerns on lead-trader oversight, fee transparency and conflicts in copy trading. | [1] | p. 18 "Client outcomes"; Appendix 2 p. 20; p. 4 key findings | primary | high |
| 3 | India FY26: "only 15% of 84.2 lakh" individual derivatives traders used algo, a figure that "overstates genuine algorithmic activity" (includes broker auto square-off); "99% of the gross profit of FPIs and PROP traders came from algo entities". | [2] | Section 6.18, p. 40; section 3.5, p. 15 | primary | high (with #1 for the direction "retail algo users lose") |
| 4 | India, Chart 20 "Gross P&L in EDS for FY25–FY26": individuals flagged algo −51,728 crore, non-algo −118,396 crore. Own calculation: algo-flagged individuals carry 30.4 % of individuals' gross loss while being 15 % of traders, about 2.5x the loss per head (period mismatch and auto square-off flag make this rough). | [2] + own | Chart 20, p. 41; `data/calc_base_rates_output.txt` | primary (figures) / own (ratio) | figures high; ratio low |
| 5 | India FY22 to FY26: "90–92%" of traders with losses in the two prior years lost again; "only 0.5% were profitable in all five years, while 65.6% incurred losses in every year". | [3] | Executive summary, p. 7 | primary | high (with #6 for "no persistence of retail skill") |
| 6 | Taiwan, all investors 1995 to 1999: the aggregate portfolio of individuals "suffers an annual performance penalty of 3.8 percentage points"; losses trace to aggressive orders; institutions gain 1.5 points a year. | [4] | Abstract, p. 609 | peer-reviewed | high (with #1, #5) |
| 7 | Social trading platforms: following the traders with the highest past returns "leads to high losses"; "no strategy reveals a positive abnormal return after transaction costs" (Carhart); active trading of signal providers is negatively related to returns; no wisdom-of-the-crowd effect. | [5] | Abstract | abstract (of peer-reviewed QREF 2018) | medium (with #8, #9) |
| 8 | 1,084 wikifolio certificates (2012 to 2013): "on average, wikifolios do not outperform the market"; the best earn significant short-term excess returns. | [6] | Abstract | abstract (of peer-reviewed IRFA 2016) | medium (with #7) |
| 9 | eToro, 500 certified traders, 167 popularity jumps: +2 % abnormal return in the 10 days before the jump, "no persistence afterward"; popularity attracts copiers but does not predict performance. | [7] | Abstract | abstract (of peer-reviewed FRL 2026) | medium (with #7) |
| 10 | Leaders on a social trading platform show a stronger disposition effect than unfollowed traders, and becoming a leader increases it. | [8] | Abstract | abstract (of peer-reviewed JBF 2018) | medium |
| 11 | Experimental market: information on others' success increases risk taking, and the option to copy increases it further; "copy trading leads to excessive risk taking". | [9] | Abstract | abstract (of peer-reviewed Management Science 2020) | medium |
| 12 | Signal providers on a social platform (StockTwits): 28 % skilled (+2.6 % a month abnormal), 16 % unskilled, 56 % antiskilled (−2.3 % a month); antiskilled ones have more followers and more influence on retail trading. | [10] | Abstract (SFI 2023 version) | working-paper (abstract only) | low |
| 13 | 215 bank-sponsored rule-based strategies: median Sharpe ratio 1.20 in backtests vs 0.31 live; only 18 (8.4 %) held their backtest Sharpe ratio, 65 (30 %) had a negative live Sharpe ratio; more complex rules decay more. | [11] | p. 91; p. 95 | copy (of peer-reviewed JPM 2017) | medium (with #14) |
| 14 | 888 Quantopian algorithms with at least 6 months out of sample: backtest Sharpe ratio has "little value in predicting out of sample performance (R² < 0.025)"; the out-of-sample period is simulated, not live money. | [12] | Abstract; section 2 | copy (working-paper) | low (with #13 medium) |
| 15 | Robo-adviser (India): previously undiversified adopters get less volatile portfolios with better returns and fewer biases (disposition, trend chasing); already diversified adopters trade more with "no effect on average performance" (working-paper version). | [13], [14] | Abstracts | abstract (of peer-reviewed RFS 2019; WP 2018) | medium |
| 16 | ESMA (2023): firms offering copy trading should not base future-performance information on simulated past performance, must disclose the effect of fees on gross performance, and show 5 years of past performance; the briefing contains no outcome statistics. | [15] | Section 2.1, indicative questions, p. 12 | primary-old (March 2023) | medium |
| 17 | Counter-evidence (lab): when subjects can deploy simple trading robots, realised gains from trade rise from 55 % to 84 %, and the weakest manual traders benefit most. | [16] | Abstract | working-paper | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What "live retail automated results" actually exist

The pre-registration expected no direct, at-scale measurement of retail *algorithmic* accounts. That
was wrong in a useful way: two regulators now publish it.

- **ASIC REP 828** (January 2026) splits FY 24 client outcomes by distribution method [#1]. Retail clients
  who traded through algorithms lost money in 62 % of cases, copy traders in 67 %, all retail clients in
  68 %. Automation lowers the loss rate by a few points, it does not reverse it. FY 24 was a year in which
  equity markets rose (not verified in this run), so the share that beat a buy-and-hold index is **at most
  38 %** and in practice lower: "not loss-making" includes every small gain below the index. These are CFD
  accounts (leverage, financing, broker as counterparty), a harsher setting than the futures or ETFs
  EvilTrade would use, but the product is the same one that retail bots on MetaTrader-type platforms use.
- **SEBI** (August 2026) splits the gross P&L of each investor class into algo and non-algo entities [#3, #4].
  The profits of the institutional classes are almost entirely algorithmic (99 %); the individuals flagged
  algo lost in aggregate, and lost more per head than non-algo individuals (own calculation, about 2.5x,
  low confidence). SEBI warns the flag is inflated by broker auto square-offs, which flag precisely the
  traders whose losing positions were closed by the broker, so this ratio overstates the harm of
  automation. The robust reading is narrower: **in a full-market data set, individual algo users as a group
  lost money; the algorithmic winners were institutions.**

### Copy, social and signal trading

The peer-reviewed literature on eToro, ZuluTrade and wikifolio points one way [#7 to #11]: on average
signal providers do not beat the market; ranking by past return loses money; popularity is a social, not a
financial, signal; leaders become *more* biased once followed; and the copy option itself raises risk taking.
Only risk-aware selection rules earned positive raw returns in [5], and none earned a positive abnormal
return after costs. Finfluencer data [#12] show a skilled minority (28 %) exists, but followers gravitate to
the antiskilled majority, so a retail follower's expected outcome is worse than the average provider's.
ASIC's 66.53 % loss rate for copy traders [#1] is the live, account-level confirmation.

### Backtest versus live

The largest clean comparison remains the bank alternative-beta study [#13]: professionally built,
rule-based strategies lost about three quarters of their Sharpe ratio once live, and 30 % had a negative live
Sharpe ratio. The Quantopian cohort [#14] adds that backtest Sharpe ratios barely rank strategies out of
sample. The pre-registered "haircut of half or more" is confirmed (median 73 %). For EvilTrade this is the
right haircut to apply to any own backtest, on top of the trial-count deflation already in `dsr_honest.py`.

### Does automation help at all?

Partly, and only against behavioural errors. Robo-advice reduced the disposition effect and trend chasing and
helped previously undiversified investors [#15]; robots help the weakest manual traders in the lab [#17];
ASIC's algo clients lose slightly less often than average [#1]. None of this is an edge over the market:
the investors who gained from robo-advice gained by holding something closer to a diversified index. The
behavioural benefit of a bot is real but small, and Martin already captures it with monthly buy and hold
(U-10, U-11).

### Benchmark comparison

This run assesses a population, not one strategy, so the 4.4 checklist is answered for the generic class
"retail automated trading" and the numbers are illustrative.

1. Sample: Australia FY 24 CFD clients (52 issuers); India FY22 to FY26 equity derivatives; Taiwan 1995 to
   1999 all investors; eToro / wikifolio 2012 to 2024; 215 bank strategies; 888 Quantopian algorithms.
2. Out of sample: the regulator data are live by construction; [#13] live vs backtest.
3. Costs: ASIC and SEBI net of fees (SEBI gross P&L chart before costs, so net is worse); [5] after costs.
4. After publication: n/a (population data).
5. Replication: two regulators in different markets agree in direction with peer-reviewed Taiwan data.
6. Multiple testing: [#13] and [#14] are themselves evidence of its effect.
7. EU retail access: copy trading is offered to EU retail under MiFID II (ESMA [#16]); CFDs are excluded by
   the user.
8. Account sizes: not reported by size in either regulator data set.
9. Net result against the benchmark: below it for the large majority (at most 38 % of algo CFD clients did
   not lose money in a rising year).
10. Return over time: own, low. Pessimistic 0 % gross a year (the median algo client loses money), base
    3.2 % (benchmark 7 % minus the 3.8-point individual penalty of [#6]), optimistic 7 % (the benchmark's
    gross return, i.e. the best third ties before tax). Volatility not modelled; 50 round trips a year,
    position fraction 1, default cost parameters of `BENCHMARK.md`, `--active-small-sales-exemption 0`.
    After 10 years at 500 000 CZK: 407 312 / 551 747 / 755 835 CZK against 966 791 CZK for the benchmark
    (`data/benchmark_project.txt`). Even the optimistic case ends about 211 000 CZK behind because the
    active account is taxed yearly and pays costs. Break-even grid (`data/benchmark_grid.txt`, benchmark 7 %,
    1 year): 7.34 % gross at 12 round trips (61.1 bps per round trip), 8.86 % at 50 (17.7 bps), 16.86 % at 250
    (6.7 bps); 3 years 8.53 % / 10.05 % / 18.05 %. The same pattern holds at 0 %, 4 % and 10 % benchmark
    returns and with 20 % volatility (break-even about 0.5 to 1.1 points higher).

### Counter-arguments and limitations

- **Selection into the data.** ASIC and SEBI cover leveraged derivatives, where losers are over-represented;
  a disciplined 1x ETF or futures bot is a different animal. True, but the bot classes that dominate retail
  use (MetaTrader EAs, copy trading, option-selling algos in India) *are* leveraged derivatives, and no data
  set shows a better outcome for any retail automated class.
- **One year of Australian data.** FY 24 only; loss rates vary by year (SEBI: 87.7 % to 91 % across years).
  The direction is stable across markets and years, the level is not.
- **Skilled minorities exist** (#12, the top wikifolios, ASIC's 38 %). The evidence says they cannot be
  identified in advance from public track records (#7, #9) and their edge does not transfer to followers.
- **Algo flag quality** in SEBI data (auto square-off) makes the per-head comparison unreliable; it is kept
  at low confidence and not used for the conclusion.
- **No EU regulator** publishes algo-split outcome data; ESMA's 2023 briefing addresses conduct, not results.
- **Strongest counter-evidence** found: the lab result that robots raise gains for the weakest traders [#17]
  and the robo-adviser diversification benefit [#15]. Both are about avoiding mistakes, not beating the index.

### Deviations from the pre-registration

- Point (1) refuted in part: regulator data with an algorithmic split exist (ASIC 2026, SEBI 2026).
- Point (2) confirmed: 62 % to 67 % of live automated and copy accounts lose money (expected 60 to 85 %);
  the share beating the benchmark is at most about a third, consistent with "fewer than 10 to 20 %" only as an
  upper bound I cannot narrow with these data.
- Points (3) to (5) confirmed. No MetaTrader expert-advisor or signal-marketplace study from an allowed source
  was found (search #12); this gap remains.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 ASIC algo 62.22 %, copy 66.53 % | ASIC REP 828 PDF re-fetched, Table 11 | Confirmed word for word | None |
| #3 SEBI "only 15% of 84.2 lakh", "99% of the gross profit" and Chart 20 values | SEBI profitability PDF re-fetched (first re-fetch truncated, second complete) | Confirmed; bar colours checked on the rendered page | Page locators corrected (p. 15, p. 41) |
| #13 Suhonen 1.20 vs 0.31, 18 of 215 | Portfolio123 copy re-fetched | Confirmed; page locators corrected to p. 91 and p. 95 | Locators fixed |
| #6 Barber et al. 3.8 points | RFS PDF re-fetched | Confirmed | None |

Extra counter-evidence search (log #35): "retail automated trading accounts profitable majority expert
advisors trading robots regulator 2024 2025": only vendor pages and the Quantopian paper again; nothing
credible against the conclusion. Confidence caps re-checked against 4.3: abstract-only and copy rows capped
at medium, working papers low, regulator rows high only where a second independent primary or peer-reviewed
row agrees (#1 with #3, #5 with #6).

## Implications for EvilTrade

- **D1 (active part): strengthened, unchanged lean.** The base rate for live retail automated trading is now
  measured, not inferred: most automated and copy accounts lose money, the algorithmic winners are
  institutions, and backtests overstate live Sharpe ratios by about three quarters. Nothing found weakens
  "no active bot beats buy and hold for this user" (medium).
- **U-24 option B (learning bot):** the prior for a forward test of any candidate should include a large
  live haircut (median 73 % of backtest Sharpe ratio, [#13]) on top of the DSR deflation. Option B stays a
  learning project with an expected cost, as the final synthesis said.
- **Copy trading / signals as a shortcut:** not a path. Copying leaders does not beat the market on average,
  raises risk, and the most-followed providers are the least skilled. Worth stating to the user because
  copy trading is heavily marketed to retail.
- **Passive automation** (Martin's monthly buy and hold, AutoInvest) is the one "bot" class with a positive
  live record for individuals.
- Questions for the user: None.

## Open questions

- 2026-12-20 | Q-033 follow-up | D1, U-24 | P3 | Does ESMA or any EU national regulator (BaFin, AMF, CONSOB,
  CySEC) publish CFD or derivatives client outcomes split by algorithmic, copy and manual trading, like ASIC
  REP 828 Table 11, so the base rate can be checked for EU clients?
- 2026-12-20 | D6, U-24 | P2 | Should the forward-test protocol of option B (Q-183) apply a pre-registered
  live haircut of about 70 % to the backtest Sharpe ratio (Suhonen et al. 2017) when deciding whether a
  candidate may go live, in addition to the DSR gate?

## Sources

1. ASIC, "Risky business: Driving change in CFD issuers' distribution practices", Report 828, January 2026.
   https://download.asic.gov.au/media/tq0he35c/rep828-published-20-january-2026.pdf, accessed 2026-12-20, full text.
2. SEBI, Department of Economic and Policy Analysis II, "Profitability of Individual Traders in the Equity
   Derivatives Segment (FY25–FY26)", August 2026. https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf,
   accessed 2026-12-20, full text.
3. SEBI, DEPA II, "Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25–FY26)",
   August 2026. https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233601328.pdf, accessed 2026-12-20, full text.
4. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T., "Just How Much Do Individual Investors Lose by Trading?",
   Review of Financial Studies 22(2), 2009, 609–632. https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf,
   accessed 2026-12-20, full text (published version on the author's page).
5. Dorfleitner, G., Fischer, L., Lung, C., Willmertinger, P., Stang, N., Dietrich, N., "To follow or not to
   follow – An empirical analysis of the returns of actors on social trading platforms", Quarterly Review of
   Economics and Finance 70, 2018, 160–171. https://ideas.repec.org/a/eee/quaeco/v70y2018icp160-171.html,
   accessed 2026-12-20, abstract only.
6. Oehler, A., Horn, M., Wendt, S., "Benefits from social trading? Empirical evidence for certificates on
   wikifolios", International Review of Financial Analysis 46, 2016, 202–210.
   https://ideas.repec.org/a/eee/finana/v46y2016icp202-210.html, accessed 2026-12-20, abstract only.
7. Nasr, R., Pecchioli, B., Huck, N., "When popularity strikes: Evidence from an event study on social trading
   platforms", Finance Research Letters 108, 2026. https://ideas.repec.org/a/eee/finlet/v108y2026ics1544612326010093.html,
   accessed 2026-12-20, abstract only.
8. Pelster, M., Hofmann, A., "About the fear of reputational loss: Social trading and the disposition effect",
   Journal of Banking & Finance 94, 2018, 75–88. https://econpapers.repec.org/RePEc:eee:jbfina:v:94:y:2018:i:c:p:75-88,
   accessed 2026-12-20, abstract only.
9. Apesteguia, J., Oechssler, J., Weidenholzer, S., "Copy Trading", Management Science 66(12), 2020, 5608–5622.
   https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622, accessed 2026-12-20, abstract only.
10. Kakhbod, A., Kazempour, S. M., Livdan, D., Schuerhoff, N., "Finfluencers", Swiss Finance Institute Research
    Paper 23-30, 2023 (CEPR DP 20204, 2025). https://ideas.repec.org/p/chf/rpseri/rp2330.html, accessed 2026-12-20,
    abstract only.
11. Suhonen, A., Lennkh, M., Perez, F., "Quantifying Backtest Overfitting in Alternative Beta Strategies",
    Journal of Portfolio Management 43(2), Winter 2017, 90–104. Third-party copy:
    https://community.portfolio123.com/uploads/short-url/eDD8GQ0ZmwCF8vCR4dORON040Sf.pdf (publisher footer
    present); original https://www.pm-research.com/content/iijpormgmt/43/2/90 not accessible. Accessed 2026-12-20.
12. Wiecki, T., Campbell, A., Lent, J., Stauth, J., "All that glitters is not gold", Quantopian, 2016 (SSRN 2745220).
    Third-party copy as in run 10/0300: https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf;
    original https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2745220 (blocked). Accessed 2026-12-20.
13. D'Acunto, F., Prabhala, N., Rossi, A. G., "The Promises and Pitfalls of Robo-Advising", Review of Financial
    Studies 32(5), 2019, 1983–2020. https://econpapers.repec.org/RePEc:oup:rfinst:v:32:y:2019:i:5:p:1983-2020.,
    accessed 2026-12-20, abstract only.
14. Same authors, CESifo Working Paper 6907, 2018. https://econpapers.repec.org/RePEc:ces:ceswps:_6907,
    accessed 2026-12-20, abstract only.
15. ESMA, "Supervisory Briefing on supervisory expectations in relation to firms offering copy trading services",
    ESMA35-42-1428, 30 March 2023. https://www.esma.europa.eu/sites/default/files/2023-03/ESMA35-42-1428_Supervisory_Briefing_on_Copy_Trading.pdf,
    accessed 2026-12-20, full text.
16. Asparouhova, E., Cai, X., Meloso, D., Nielsen, J., Parlour, C. A., Yang, W., "For Better or For Worse:
    Algorithmic Choice in Experimental Markets", working paper, 27 September 2024.
    https://uleef.business.utah.edu/newsite/RPT1/C_Papers/CAPM_Algo.pdf, accessed 2026-12-20, full text.

Leads not accessed:

- Doering, Neumann, Paul, "A Primer on Social Trading Networks" (EFMA 2015): URL returned 404; reportedly
  reports eToro and ZuluTrade signal-provider returns net of fees.
- Glaser and Risius, Journal of Information Technology 2018 (social trading transparency): Springer page gave
  no text.
- Full texts of [5], [6], [7] (Elsevier bot block) and the published JPM page of [11].
- "Free Data, Retail Costs and the Limits of Automated Trading" (pre-registered nine-strategy preprint,
  ResearchGate): not opened; preprint, would be low at best.
- Cho, Nam, Jung, ICIS 2022 (crypto exchange natural experiment on bots): about market-making bots' effect
  on human traders, not retail bot users' returns; not opened.
