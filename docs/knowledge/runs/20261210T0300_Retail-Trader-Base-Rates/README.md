# Retail trader base rates: does a retail algo bot beat an index ETF?

- Run: 20261210T0300_Retail-Trader-Base-Rates
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-004   Decisions: D1
- Research question: What share of retail day traders, retail algorithmic traders and CFD clients is profitable after costs, according to academic studies and regulator statistics, and what are the main failure modes?
- Devil's advocate: yes (target: "a retail algo bot can beat a buy-and-hold index ETF after costs")

## TL;DR

Every large data set opened in this run points the same way. Most retail short-term traders
lose money in absolute terms: roughly two thirds to 97 % of them depending on market, product and holding
period. The share that is *persistently* profitable after costs is about 1 % or less. The
studies with complete market data (Taiwan, Brazil, India) show this, and so do the EU and Czech
regulator statistics for CFDs and the loss rates that brokers serving Czech clients must
publish. In SEBI's data the money made from algorithmic trading went to proprietary traders and
foreign institutions, not to individuals. No study found measures the live, net-of-cost results
of *retail algorithmic* traders directly. The closest evidence (888 crowd-sourced algorithms on
Quantopian) shows that backtest Sharpe ratios hardly predict live results. **Verdict: the target
assumption does not survive as a default.** A retail bot should be assumed to underperform the
ETF benchmark until it shows otherwise in live trading net of costs and tax. That evidence can
only come from the bot's own live record, and its absence weighs on D1 as a strong prior
against active short-term trading.

## Key findings

| # | Claim | Source | Location in source | Confidence |
|---|-------|--------|--------------------|------------|
| 1 | Taiwan, complete market data 1992 to 2006: "the aggregate performance of day traders net of fees is negative in each of the 15 years that we study". | [1] | Introduction, p. 2 | high (together with [2], [4], [5], [7]) |
| 2 | Taiwan: day traders "lose 7 basis points on their day trading before costs"; trading costs raise the loss "to 23.9 basis points per day". They lose before costs as well, so cheaper fees alone do not create an edge. | [1] | Section III.A.1, p. 12 (Table 1) | low (working paper alone; lowered by review) |
| 3 | Taiwan: among experienced day traders "the fraction of profitable day traders is consistently about 5%"; "less than 1% of the day trading population" predictably earns profits (citing Barber, Lee, Liu, Odean 2010). | [1] | Section III.A.2, p. 15; Section II.A, p. 5 | medium (working paper; consistent with #5, #10; lowered by review) |
| 4 | Losing is no reason to quit: previously unprofitable day traders with 50+ days of experience have a "95.3% probability" of trading again within 12 months, profitable ones "96.4%". | [1] | Introduction, p. 2 | medium (one study; matches [4]) |
| 5 | Brazil, all who started day trading mini-index futures 2013 to 2015 (19,646 people): of the 1,551 who persisted more than 300 days, "97%" lost money net of exchange and brokerage fees. "Only 1.1%" earned more than the minimum wage (US$ 16 per day) and "only 0.5%" more than a bank teller's starting salary (US$ 54 per day). Income tax was not deducted, so the true results are worse. | [2] | Abstract; Section 2, pp. 3 and 6 | medium (third-party copy cap; lowered by review) |
| 6 | Brazil: panel regressions over the trading days of the 1,551 persistent traders find "no evidence of learning", for gross or net profit. | [2] | Section 2, pp. 4 to 5, Table 1 | medium (one study) |
| 7 | EU CFDs: national regulators found that "74-89% of retail accounts typically lose money", with "average losses per client ranging from €1,600 to €29,000". ESMA then imposed leverage limits from 30:1 to 2:1, a margin close-out rule, negative balance protection and a standard loss-rate warning (27 March 2018). | [3] | Press release, 27/03/2018 | high (regulator) |
| 8 | Czech National Bank: "Při obchodování s CFD dochází u 74–89 % účtů retailových investorů ke vzniku ztráty". The ČNB measure of 25 July 2019 keeps the ESMA restrictions in force in the Czech Republic. | [9] | ČNB notice of 9. 3. 2020, first section | high (regulator) |
| 9 | Mandatory broker warnings checked on 2026-12-10: XTB (CZ site) "79 % retailových účtů CFD je ztrátových"; Interactive Brokers (IE) "58.9% of retail investor accounts lose money when trading CFDs with IBKR"; IG "80% of retail client account[s] lose money". | [10], [11], [12] | Site-wide risk warning on each page | high (fact of record, dated) |
| 10 | India equity F&O FY22 to FY24: "93% of over 1 crore individual F&O traders incurred average losses of around ₹2 lakh per trader (inclusive of transaction costs)"; "Only 1%" earned profits above ₹1 lakh; "more than 75% of loss-making traders continued trading". | [4] | SEBI PR No. 22/2024, 23 Sep 2024, findings 1 and 6 | high (regulator, full market) |
| 11 | India FY24: proprietary traders and FPIs booked gross profits of ₹33,000 crore and ₹28,000 crore, while "individuals and others" "incurred a loss of over ₹61,000 crore" (all figures before transaction costs); "97% of FPI profits and 96% of proprietary trader profits" came from algorithmic trading. | [4] | Finding 2 | high (regulator) |
| 12 | India intraday cash equities FY 2022-23: "7 out of 10 individual intraday traders (71%)" made a net loss; "80%" of those with more than 500 trades a year; loss makers paid "an additional 57% of their trading losses as trading costs". | [5] | SEBI PR No. 13/2024, 24 Jul 2024, bullet list | high (regulator; covers 86 % of clients) |
| 13 | US discount-broker households 1991 to 1996: the most active quintile earned "11.4 percent" a year against "17.9 percent" for the market; the average household earned "16.4 percent" with "75 percent" annual turnover. | [7] | Abstract, p. 773 | high (JF; consistent with [1], [5]) |
| 14 | 888 algorithms with at least 6 months out of sample (Quantopian): backtest Sharpe ratios "offer little value in predicting out of sample performance (R² < 0.025)". The more backtesting a strategy received, the larger the gap between backtest and out-of-sample performance. | [6] | Abstract; Results, Pearson R² = 0.02 for Sharpe IS vs OOS | medium (one industry working paper, large sample) |
| 15 | Counter-evidence: skill exists in a tiny minority. The 500 top-ranked Taiwanese day traders of year y earned "28.1" bps per day after fees in year y+1 (May 2011 working paper), against "-34.2" bps for the bottom-ranked. | [8] | Abstract | medium (working-paper figures; published 2014 version not opened) |
| 16 | US day traders 1998 to 1999 (324 traders): "about twice as many day traders lose money as make money"; "Approximately 20 percent" were more than marginally profitable; profitability tracked the Nasdaq. | [13] | Abstract | medium (abstract only) |
| 17 | Own calculation with the **placeholder** parameters of BENCHMARK.md: the gross return per year needed just to match the ETF is about 10 % at 12 round trips, 21 to 23 % at 50 and 82 to 83 % at 250 (1-year horizon, 2 000 to 100 000 CZK). With an assumed very cheap set-up (no commission, 0.02 % half spread) it is still about 18 % at 250 round trips. | own calc | `data/benchmark_breakeven.txt` | low (placeholder costs) |

## Analysis

### What the base rates say

The evidence has an unusual property: it comes from regulators or from complete exchange
records, not from broker marketing or self-selected surveys. Taiwan [1] and Brazil [2] cover
*every* day trader in the market. SEBI [4], [5] covers the whole Indian F&O segment and 86 % of
intraday cash clients. ESMA and the ČNB [3], [9] summarise national CFD audits. The numbers
differ in level but not in direction:

- **Share losing money (absolute):** about two thirds (US 1998 to 1999 [13], "about twice as many" lose as make money), 71 % (Indian intraday cash
  [5]), 59 to 80 % (current CFD disclosures [10] to [12]), 74 to 89 % (EU CFD audits [3]),
  93 % (Indian F&O over three years [4]), 97 % (Brazilian futures day traders who persisted
  more than 300 days [2]).
- **Share persistently profitable after costs:** about 1 % or less ([1], [2], [4]). About 5 % are
  profitable at a point in time [1].
- **Longer exposure makes it worse, not better.** Brazil shows no learning [2]. In Taiwan and
  India losers keep trading at almost the same rate as winners ([1] finding 4, [4]). More trades
  mean a higher loss rate ([5]: 71 % overall, 80 % above 500 trades a year; [7]: the most active
  quintile trails the market by 6.5 percentage points a year).

These statistics measure losing *money*. The question for EvilTrade is the harder test of losing
*to the ETF benchmark*. Every trader who lost money also lost to an ETF that rose over the same
period, and so did many who made a small profit. The share that beats the benchmark is
therefore lower than the shares above, not higher.

### Failure modes

1. **No gross edge.** Taiwanese day traders lose 7 bps per day *before* costs [1]. Costs are
   not the only problem. The typical retail short-term trade is on the wrong side of better
   informed or faster counterparties. SEBI's FY24 data show who those are: proprietary traders
   and foreign institutions, almost entirely through algorithms [4].
2. **Costs that grow with turnover.** In Taiwan, costs more than triple the gross loss [1]. In
   India, loss makers paid another 57 % of their losses in costs [5]. The run's own calculation
   shows why turnover is decisive at small sizes: at the placeholder costs, 250 round trips a
   year need an 82 % gross return just to match the ETF (finding 17).
3. **Leverage.** The CFD loss rates and the ESMA leverage caps [3] exist because leverage turns
   small errors into account-level losses. This also matters for "no gambling" (Q-020).
4. **Behaviour: overconfidence, persistence after losses, attention-driven trading** ([1], [4],
   [7]). A bot removes part of this, see below.
5. **Overfitting.** For algorithmic strategies specifically, the backtest is the main
   self-deception channel: backtest Sharpe ratios explain under 2.5 % of the variance of live
   Sharpe ratios, and more tuning widens the gap [6].

### Strategy evidence checklist (PROTOCOL 4.4), for the target "a retail algo bot beats a buy-and-hold ETF after costs"

1. **Sample.** Base-rate evidence: Taiwan equities 1992 to 2006 [1], Brazil mini-index futures,
   traders who started 2013 to 2015 [2], US equities 1991 to 1996 [7] and 1998 to 1999 [13], Indian equity
   derivatives FY22 to FY24 [4] and cash intraday FY 2018-19, 2021-22 and 2022-23 [5], EU CFDs 2015 to 2017 [3],
   [9]. For retail *algorithms*: US equities on Quantopian, backtests up to 2016 [6].
2. **Out of sample.** Yes in the sense that matters: these are realised results, not backtests.
   [6] compares backtests with at least 6 months of live (paper) results.
3. **Costs.** Net of commissions and exchange fees in [1] (10 bps round trip plus 30 bps tax),
   [2], [4], [5]. Income tax not deducted in [2]; Czech tax would lower every net figure further.
4. **After publication.** The pattern is stable from the 1990s [7], [13] to FY24 [4], across
   regimes and markets.
5. **Independent replication.** Yes: four countries, academic and regulator sources that agree.
6. **Multiple testing.** Not an issue for population statistics. For the counter-evidence it is:
   picking the top 500 of hundreds of thousands of traders [8] is a selection that a new
   entrant cannot make in advance.
7. **EU retail access.** CFDs are available but restricted (leverage caps, close-out, negative
   balance protection [3], [9]). Equity day trading is available. The products in [2] and [4]
   are not the same as EU products; their cost levels are comparable or higher.
8. **Account sizes.** Not addressed by the sources. At 2 000 to 5 000 CZK fixed fees and minimum
   order sizes make turnover even more expensive; this is for Q-001 and Q-002.
9. **Net against the benchmark.** None of the sources compares with an index ETF directly
   except [7] (the market). The finding-17 calculation, with placeholder costs, shows that
   short-term strategies need very large gross returns to match the ETF. Not one source shows a
   population of retail traders or retail algorithms that achieves them.

### Does automation escape the base rates? The strongest case for the target

The strongest arguments that a bot could do better than the human populations above:

- **Behavioural failures are partly removed.** A bot does not chase attention-grabbing stocks
  and does not trade more after a win. The finding that unprofitable humans continue at the
  same rate [1], [4] could be fixed by a kill rule written in advance (D6).
- **Skill exists.** The top-ranked Taiwanese day traders kept earning in the next year: 28.1 bps
  per day after fees in the 2011 draft [8]. Algorithms produced 96 to 97 % of institutional F&O
  profits in India [4]. Some systematic approach therefore makes money.
- **Different strategies.** Most of the evidence is on high-turnover discretionary trading. A
  low-turnover rule-based strategy is a different animal and is not covered by these base rates.
- **Learning from backtest behaviour.** [6] shows that machine-learning classifiers using
  backtest features predict live performance better (R² = 0.17) than the Sharpe ratio does.

Why the target still fails as a default:

- The profitable algorithms in [4] belong to institutions with co-location, lower costs, larger
  capital and research staff. Their profits come from the same individuals the retail bot would
  join. Being algorithmic is not the edge; the infrastructure and information behind it are.
- The persistent winners in [1], [2], [8] are under 1 % of the population and can be identified
  only after the fact. A new bot without a live record starts with that prior.
- A bot removes the behavioural failures but not failure modes 1, 2 and 5: no gross edge, costs,
  and overfitting, which [6] shows is the typical failure of exactly the people who build
  retail algorithms.
- Low-turnover systematic strategies are a real exception to this evidence, but their benchmark
  problem is different: they have to beat a cheap ETF that is itself a low-turnover strategy.
  That is the subject of Q-011 and Q-014, not of this run.

**Verdict:** the target does not survive as a working assumption for short-term (intraday,
high-turnover) trading. The base rate of beating the benchmark is at best low single-digit
percent and probably about 1 % for persistent success (confidence: high that most lose; medium
for the exact share; low for the transfer of these human base rates to bots). For low-frequency
systematic strategies the base rates are not decisive, and this run leaves them open.

**What would change the conclusion:** (a) peer-reviewed or regulator evidence on live, net-of-cost
results of retail *automated* accounts showing a materially better distribution than for
humans; (b) a specific strategy with post-publication, net-of-cost evidence at retail scale
(Q-011 to Q-014); (c) EvilTrade's own live record, at a sample size that Q-007 has to define.

### Limitations

- No source measures retail algorithmic traders' live P&L. Search for one (MetaTrader expert
  advisors, broker API accounts) returned only backtest papers, which are not evidence of
  profitability under PROTOCOL 4.1.
- [1] and [8] are working-paper versions of published articles (published 2020 as "Learning,
  Fast or Slow" in *Review of Asset Pricing Studies*; 2014 in *Journal of Financial Markets*).
  The published versions were not opened, and per a search snippet their figures differ from
  the drafts (for example 37.9 bps instead of 28.1). The direction is the same.
- Taiwan had a 30 bps sales tax [1]; Indian F&O and CFDs involve leverage. EU equity day trading
  at a zero-commission broker would cost less per trade, but finding 2 (losses before costs)
  limits how much that helps.
- Some samples come from bull markets ([13] tracks the Nasdaq boom), which flatters them.

## Implications for EvilTrade

- **D1 (go / no-go):** strong prior against an active short-term trading bot as the main
  strategy. The default should be the benchmark itself, automated if useful. An active bot has
  to earn its place with evidence for a specific low-turnover strategy (Q-011, Q-014) and then
  with a live record. A small "learning project" with a hard capital cap is compatible with
  this, as long as it is framed as such and not as an expected return.
- **D3 (horizon):** the evidence is strongest against intraday and high-turnover trading, which
  is what the user leaned towards. Every base rate worsens with turnover ([5], [7], finding 17).
- **D5 (strategy type):** "algorithmic" is not an edge in itself. The evidence on the ML route
  is about overfitting risk [6].
- **D6 (validation):** pre-commit kill criteria, because both humans [1], [4] and builders of
  algorithms [6] tend to continue after evidence of failure. A backtest alone cannot qualify a
  strategy for real money.
- **Benchmark:** with the placeholder costs, the active strategy needs about 10 % gross return a year
  at 12 round trips, about 3 percentage points above the 7 % gross scenario return of the ETF, and far more at higher turnover
  (`data/benchmark_breakeven.txt`). The numbers must be redone after Q-002, Q-003 and Q-006 have
  verified the parameters.

Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:

- Is there any peer-reviewed or regulator evidence on the live, net-of-cost results of retail *automated* traders (broker API accounts, MetaTrader expert advisors, copy-trading), as opposed to backtests?
- Which failure modes in the retail base-rate studies does automation remove (attention, overconfidence, persistence after losses) and which remain (no gross edge, costs, overfitting)? Can a pre-registered kill rule address the remaining ones?
- Do retail investors who trade at low frequency (monthly or less) also trail the index after costs, and by how much (investor return gap in funds and ETFs, from trusted sources)?
- Updated base rates: the full SEBI F&O study for FY25, recent ESMA or ČNB CFD loss statistics, and a dated table of the mandatory CFD loss-rate warnings of brokers that serve Czech clients.

## Review flags (quote archive backfill, 2026-12-10)

The quote archive `data/sources.md` was backfilled on 2026-12-10 after the run, from sources
re-opened that afternoon. Findings above were not changed. Flags for the 21:00 review:

- Row 16: "324 traders" is not stated on the abstract page [13], the only part of the source
  the run opened.
- Row 11: source [4] says "Individuals and others" and that the ₹61,000 crore loss (like the
  profits) is "before accounting for transaction costs"; the row's wording is narrower.

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Verified (seed = folder name): #1, #5, #10 (decision-relevant for D1) and random #3, #14:
  all confirmed against the live sources. Exempt from the artefact check (started before
  2026-12-10 12:00).
- Confidence caps of PROTOCOL 4.3 applied: #2 lowered to low and #3 to medium (working-paper
  version opened), #5 to medium (third-party copy). The headline conclusion (most retail
  short-term traders lose; about 1 % persistently profitable) stays high through the
  regulator rows #7, #8, #10, #12.
- #11 reworded: SEBI says "individuals and others" and the FY24 figures are before
  transaction costs (flag from the quote-archive backfill).
- #16: "324 traders" is not on the abstract page that was opened; treat the sample size as
  unverified.

## Sources

1. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T., Zhang, K., "Do Day Traders Rationally Learn About Their Ability?", working paper, October 2017 (published as "Learning, Fast or Slow", *Review of Asset Pricing Studies* 10(1), 2020, 61–93). https://faculty.haas.berkeley.edu/odean/papers/day%20traders/day%20trading%20and%20learning%20110217.pdf, accessed 2026-12-10, full text.
2. Chague, F., De-Losso, R., Giovannetti, B., "Day trading for a living?", working paper, 13 June 2020 (SSRN 3423101; FGV EESP TD 525). Copy opened: https://ebicapital.nl/wp-content/uploads/2022/05/day-trading.pdf (third-party copy of the SSRN version, footer "Electronic copy available at: https://ssrn.com/abstract=3423101"), accessed 2026-12-10, full text.
3. ESMA, "ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors", press release, 27 March 2018. https://www.esma.europa.eu/node/84933, accessed 2026-12-10, official page.
4. SEBI, "Updated SEBI Study Reveals 93% of Individual Traders Incurred Losses in Equity F&O between FY22 and FY24", PR No. 22/2024, 23 September 2024. https://www.sebi.gov.in/sebi_data/attachdocs/sep-2024/1727086965496.pdf, accessed 2026-12-10, full text (press release; full study not opened).
5. SEBI, "SEBI study finds that 7 out of 10 individual intraday traders in equity cash segment make losses", PR No. 13/2024, 24 July 2024. https://www.sebi.gov.in/sebi_data/attachdocs/jul-2024/1721818619980.pdf, accessed 2026-12-10, full text (press release; full study not opened).
6. Wiecki, T., Campbell, A., Lent, J., Stauth, J. (Quantopian), "All that glitters is not gold: Comparing backtest and out-of-sample performance on a large cohort of trading algorithms", 2016 (SSRN 2745220). Copy opened: https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf (third-party copy of the SSRN paper), accessed 2026-12-10, full text.
7. Barber, B. M., Odean, T., "Trading Is Hazardous to Your Wealth: The Common Stock Investment Performance of Individual Investors", *Journal of Finance* 55(2), April 2000, 773–806. https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/individual_investor_performance_final.pdf, accessed 2026-12-10, full text.
8. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T., "The Cross-Section of Speculator Skill: Evidence from Day Trading", working paper, May 2011 (published in *Journal of Financial Markets* 18, 2014, 1–24). https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf, accessed 2026-12-10, full text (abstract and introduction used).
9. Česká národní banka, "Upozornění na rizika spojená s obchodováním s rozdílovými smlouvami (CFD)", 9 March 2020. https://www.cnb.cz/cs/dohled-financni-trh/vykon-dohledu/upozorneni-pro-verejnost/Upozorneni-na-rizika-spojena-s-obchodovanim-s-rozdilovymi-smlouvami-CFD, accessed 2026-12-10, official page.
10. XTB, Czech website, mandatory CFD risk warning. https://www.xtb.com/cz, accessed 2026-12-10, official page (used only for XTB's own loss-rate disclosure).
11. Interactive Brokers Ireland, CFD product page, mandatory risk warning. https://www.interactivebrokers.ie/en/trading/products-cfds.php, accessed 2026-12-10, official page (own disclosure only).
12. IG, website, mandatory risk warning. https://www.ig.com/en, accessed 2026-12-10, official page (own disclosure only; the entity the warning refers to was not checked).
13. Jordan, D. J., Diltz, J. D., "The Profitability of Day Traders", *Financial Analysts Journal* 59(6), November 2003. https://rpc.cfainstitute.org/research/financial-analysts-journal/2003/the-profitability-of-day-traders, accessed 2026-12-10, abstract only.

Leads not accessed (for a later run):

- S&P Dow Jones Indices, SPIVA Europe Scorecard (year-end 2025 and mid-year 2026): spglobal.com returned 403. Useful context: share of professional active funds that trail their index.
- Published versions of [1] and [8] (Oxford Academic, ScienceDirect, eScholarship returned HTML instead of the PDF).
- FGV repository copy of [2] (bot protection page).
- Full SEBI study reports behind PR 22/2024 and PR 13/2024 (PDF location not found on sebi.gov.in).
- BIS Bulletin No 69, "Crypto shocks and retail losses" (2023), https://www.bis.org/publ/bisbull69.pdf: found but not opened; relevant to Q-019.
- Barber, Lee, Liu, Odean, "Just How Much Do Individual Investors Lose by Trading?" (Taiwan, 2009): not searched for in this run.
