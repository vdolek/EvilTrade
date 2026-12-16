# Short-horizon edges at 250 000 to 1 000 000 CZK

- Run: 20261216T0300_Short-Horizon-Edges-At-500k-1M
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Inbox P1 (direction change 2, "which strategies of any horizon"), Q-106, Q-107   Decisions: D1, D3
- Research question: At 250 000 to 1 000 000 CZK with IBKR micro and mini futures costs (about 2 to 3 bps per round trip, several markets in parallel, leverage at most 1x), does any intraday or swing strategy have independent, post-publication, net-of-cost evidence of beating buy and hold in return after Czech tax, and does the larger account change the "edge below cost" verdict of run 20261215T0300?
- Devil's advocate: no
- Length: about 3 300 words incl. tables (soft limit 3 000); not split because the cost side (account size) and the edge side must be read together for the verdict.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** No. No intraday or swing (2 to 250 round trips a year) rule
  on liquid futures has independent, post-publication, net-of-cost evidence that it beats a
  buy-and-hold equity index **in return** at leverage of at most 1x. The larger account changes
  three things only: (a) a 1x position can be built from several micro contracts without the
  lumpiness of one contract, (b) several markets can run in parallel (more independent bets,
  higher Sharpe ratio of a diversified book), (c) fixed costs (market data, minimums) become
  negligible. It does **not** lower the cost per round trip in bps, and it does not create an
  edge. The "edge below cost" verdict of run 20261215T0300 stands. A second structural reason
  is expected: at 1x, a rule that is in the market only part of the day (or long and short)
  gives up most of the equity premium that buy and hold collects, so it must earn more per hour
  in the market than the index earns per hour held; diversification across markets raises the
  Sharpe ratio but not the return at 1x notional, unless volatility is targeted above the
  index (not allowed at 1x for low-volatility markets like bonds).
- **Why this prior:** run 20261215T0300 (reviewed) found last-half-hour momentum's in-sample
  edge equal to its 2 to 3 bps cost and its out-of-sample predictability gone; run
  20261215T0600 (reviewed) found no family with a post-publication return edge over equities;
  McLean and Pontiff show 58 % post-publication decay; costs per round trip do not fall with
  account size at IBKR (per-contract commissions).
- **What would refute or change it:** (1) a peer-reviewed or several consistent working papers
  showing an intraday or swing rule on index, rate, commodity or FX futures with net-of-cost
  out-of-sample returns after 2015 above about 2 to 4 bps per round trip and an annual net
  return at 1x above the equity index; Q-106 (Aleti, Bollerslev and Siggaard 2025) or Q-107
  (Rosa 2022 thresholded signal) holding after 2020 would be the most likely candidates;
  (2) evidence of a calendar or event effect (overnight drift, FOMC pre-announcement drift,
  turn of the month) that persists after publication and can be traded with micro futures at
  1x while also keeping most of the equity premium; (3) evidence that capacity or cost really
  improves between 100 000 and 1 000 000 CZK (for example tiered commissions or exchange fee
  rebates at retail volume). Base-rate evidence (futures day-trader statistics) could only
  strengthen the prior.
- **Search plan:**
  - Kinds of sources: peer-reviewed journals (JFE, RFS, JF, JFQA, Management Science, J. Futures
    Markets, JBF), NBER/SSRN/arXiv working papers on author or institution pages, regulator
    statistics (CFTC, ESMA, AMF, Brazilian CVM) on retail futures traders, IBKR and CME/Eurex
    fee pages and contract specifications.
  - Key terms: "intraday momentum" futures out-of-sample transaction costs; "factor zoo"
    intraday predictability Aleti Bollerslev Siggaard; Rosa intraday momentum thresholds;
    "overnight drift" Boyarchenko Larsen Whelan; FOMC pre-announcement drift post-publication;
    short-term reversal futures; "time series momentum" short horizon / weekly; intraday
    momentum international markets (Li Sakkas Urquhart, Elaut Frömmel Lampaert); day traders
    futures Brazil (Chague De-Losso Giovannetti), Taiwan futures day traders; IBKR tiered
    futures volume tiers; CME micro contract fees.
  - Searches for the opposite answer: "profitable intraday strategy futures after transaction
    costs out of sample 2024", "intraday momentum persists after publication", "overnight drift
    still exists 2024", "machine learning intraday futures net returns positive".
  - Calculations: `tools/benchmark.py --grid` and `--project` at 250 000, 500 000 and
    1 000 000 CZK with derivatives tax (`--active-small-sales-exemption 0`) for any candidate
    that remains, and a break-even in bps per round trip. No own backtest is planned in this
    run (no intraday data in the repository yet; the 06:00 and 12:00 runs build data and
    harness); if one is done after all it will be logged in `trials.md` and reported as a
    deviation.

## TL;DR

The prior is confirmed: no intraday or swing rule found has independent, post-publication,
net-of-cost evidence of beating buy and hold **in return** at leverage of at most 1x, and the
larger account does not change the "edge below cost" verdict of run 20261215T0300. IBKR futures
costs are per contract, so 2.16 bps per round trip on the Micro-EURO STOXX 50 is the same at
250 000 and at 1 000 000 CZK, and even a daily round trip at 1 000 000 CZK (252 contracts a month)
stays in IBKR's highest-fee volume tier (#11, #12, #13). The larger account helps only with
granularity (a 1x position of 3 to 6 micro contracts instead of one lumpy contract) and with
running several markets, but at 1x that raises the Sharpe ratio, not the return. The best-documented
short-horizon effects all earn **less** than holding the index at 1x even before costs (#1 to #4),
and the one that survives costs, the overnight "buy the dip" rule, does so with a return about
half of buy and hold's (#2). As an overlay that keeps 1x equity exposure, last-half-hour momentum
needs 3.0 bps per round trip to match the benchmark after Czech tax and earned 2.6 bps in sample
before any post-publication decay (#15, #16).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | US S&P 500 futures, overnight drift: the 2:00 to 3:00 ET hour averages "3.7%" a year ("1.48 basis points per day"); long only that hour has Sharpe "1.1" before costs and "−0.5" after bid-ask spreads; 1:30 to 3:30 has "1.3" before and "0.3" after. | [1] | pp. 3-4 | working-paper (FRBNY staff report; published RFS 2023 version not opened) | low |
| 2 | Same paper, 2004 to 2020, **with** transaction costs (annualised %): holding the E-mini 8.95 (Sharpe 0.42); overnight drift −0.59; 1:30 to 3:30 1.91; "buy the dip" (1:30 to 3:30 only after negative closing order flow) 4.04 with Sharpe 1.10 and beta 0.02; it "does not beat a passive position in the market". | [1] | Table IX (b); p. 29 | working-paper | low |
| 3 | Market intraday momentum, futures, Dec 1974 to May 2020, **before costs**: last-half-hour timing on the return until 30 minutes before close earns 6.86 % a year (std dev 3.96) on equity index futures, 2.16 % on bonds, 4.34 % on commodities, 0.85 % on currencies; equity buy and hold 8.76 % (std dev 17.29). "we do not consider transaction costs". | [2] | Table 6, Panels A to D; p. 386 | peer-reviewed | medium |
| 4 | Intraday time-series momentum in 16 developed markets, cash indices, Oct 2005 to Dec 2017, no costs: Germany 4.105 % a year against buy and hold 7.253 %; France 5.149 % against 4.836 %; the out-of-sample R² against the historical mean is negative for Germany (−0.64), France (−0.35) and the US (−3.10). | [3] | Table 5; Table 4 | peer-reviewed (accepted manuscript) | medium (with #3 for "intraday rules earn a few percent a year at low volatility, often below buy and hold") |
| 5 | Factor-zoo intraday signals (Q-106): ML forecasts give "sizeable out-of-sample Sharpe ratios and alphas after accounting for transaction costs" on liquid ETFs; most of the performance comes from "periods of high economic uncertainty". Sample, cost level and return level not readable. | [4] | Abstract | abstract (peer-reviewed) | low (abstract only, no return figure; cannot support a return claim) |
| 6 | Last-half-hour momentum driven by the overnight return: "The predictability disappears in the out‐of‐sample period"; a strategy "with thresholds delivers higher returns than a strategy that is always active" (Q-107). | [5] | Abstract | abstract (peer-reviewed) | medium |
| 7 | The pre-FOMC announcement drift (a calendar effect tradable with index futures) "essentially disappeared after 2015" (sample extended to December 2019). | [6] | Abstract | abstract (peer-reviewed) | medium |
| 8 | Daily-horizon (swing) ML long-short across 60 futures, nearly 10 years: "statistically significant out-of-sample break-even transaction costs of 6.3 bp". Market-neutral long-short book; needs many contracts. | [7] | Abstract | abstract (peer-reviewed, MDPI) | low (abstract only; return level and post-2018 data not readable) |
| 9 | Daily-rebalanced deep-learning trend model on 88 futures, out of sample 1995 to 2015, volatility target 15 %: beats classic trend rules only with costs "up to 2-3 basis points". | [8] | Abstract; Section V.C | working-paper (ML preprint) | low |
| 10 | Base rate, retail futures day traders: Brazil, all who started 2013 to 2015 and kept going 300+ days, "97% of them lost money, only 0.4% earned more than a bank teller"; Taiwan, 3 470 day traders lost on average "61,500 (26,700) New Taiwan dollars after (before) transaction costs" (Oct 2007 to Sep 2008). | [9], [14] | Abstracts | abstract (working paper; peer-reviewed JBF) | medium |
| 11 | IBKR Ireland, Micro DAX and Micro ESTX50: "≤ 1,000" contracts a month EUR 0.25 tiered / EUR 0.40 fixed per contract; the next tier starts at "1,001 - 10,000" contracts a month. US E-micro (MES, MNQ ...) "≤ 1,000 USD 0.25 /contract". | [10] | Futures commission tables (Europe, US) | primary | high |
| 12 | Micro-EURO STOXX 50: "EUR 1" per index point, tick "0.5" = "EUR 0.50"; SX5E 6008.30 (15.12.2026); EUR 24.490 CZK (CNB 15.12.2026). | [11], [13], [12] | Contract values table; data file; fixing #240 | primary | high |
| 13 | One FSXE contract = 147 143 CZK. At 1x: 250 000 CZK holds 1 contract (0.59x), 500 000 CZK 3 (0.88x), 1 000 000 CZK 6 (0.88x). A daily round trip uses 42 / 126 / 252 contracts a month: all in the ≤ 1 000 tier, so no volume discount at any of the user's sizes. | [10] to [13], own calc | `data/granularity_and_overlay.txt` | own (recomputes primary inputs) | high |
| 14 | Cost per round trip (fixed EUR 0.40 a side plus one tick spread): 2.16 bps, independent of account size. `benchmark.py` (futures taxed yearly, no exemption) gives identical break-evens at 250 000, 500 000 and 1 000 000 CZK: a standalone strategy needs 5.4 to 8.6 bps gross per round trip at 250 to 125 round trips in the 7 % scenario over 3 years (grid 2.0 to 11.4 bps across 0 to 10 %). | own calc with [10], [11] | `data/grid_fsxe_large.txt` | own | low |
| 15 | Long-or-flat overlay that stays within 1x (hold FSXE at 1x, go flat in the last half hour when the signal is negative): in-sample gross gain (6.86 + 0.44)/2 − 0.44 = 3.21 % a year, about 125 round trips costing 2.70 % a year. Break-even in the 7 % scenario is 10.76 % gross, i.e. the overlay must add 3.76 points = **3.0 bps per round trip**; in sample it adds **2.6 bps**. | [2], own calc | `data/granularity_and_overlay.txt`, `data/project_longflat_overlay.txt` | own | low |
| 16 | `--project` for that overlay (gross 7.0 / 8.35 / 10.21 %, 125 round trips, volatility 20 %): after 10 years 1 000 000 CZK becomes 1 426 989 / 1 593 076 / 1 850 399 CZK against 1 933 582 CZK for the benchmark; the optimistic, unhaircut case is ahead only in year 1. Same ratios at 250 000 and 500 000 CZK. | own calc | `data/project_longflat_overlay.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**What the larger account changes, and what it does not.** Run 20261215T0300 assumed one
Micro-EURO STOXX 50 contract at 50 000 to 100 000 CZK (1.5 to 3x exposure). At 250 000 to
1 000 000 CZK the account can hold 1 to 6 contracts at or below 1x (#13), so the lumpiness and
the hidden leverage disappear. That is a real improvement in risk, not in return. Costs are per
contract, and the IBKR volume tiers start at 1 001 contracts a month (#11), which even a daily
round trip at 1 000 000 CZK does not reach (#13). The break-even in bps per round trip is therefore
identical at all three sizes (#14). Larger US micro contracts are worse fits: with the S&P 500
at 6 893 and USD at 22.815 CZK (FRED, CNB, values only; the CME multiplier pages were not
accessible, so this is low confidence), one Micro E-mini S&P 500 is about 0.79 million CZK and one
Micro Nasdaq-100 about 1.18 million CZK, so at 500 000 CZK neither fits under 1x. Diversifying an
intraday book across index, bond, commodity and FX futures is possible only with small contracts
(E-micro FX, micro treasury contracts exist on the IBKR list, #11) and, at 1x total notional,
spreads the same capital over more bets: Sharpe ratio up, return per unit of notional down.
The bond and FX intraday effects are smaller still (2.16 % and 0.85 % a year before costs, #3).

**The 1x cap is the binding constraint, not cost.** Every documented short-horizon effect
reviewed here is a return earned in a small slice of the day at low volatility: 3 to 7 % a year
at 3 to 6 % volatility (#2, #3, #4). That is an excellent Sharpe ratio and a poor return. At 1x,
buy and hold collects the whole equity premium (8.76 % in the futures sample, #3; 8.95 % in the
E-mini 2004 to 2020, #2) because it is exposed 24 hours a day. A rule that is in the market for
30 minutes or two hours has to earn more than the index earns in all the other hours, and none
does, even before costs. The papers that want a competitive return scale the strategy up (Lim et
al. target 15 % volatility on futures with daily rebalancing, #9; Zarattini et al. cap at 4x,
run 20261215T0300 #7), which the user's rule (PROTOCOL 4.6) does not allow without evidence and
his confirmation. The only way to stay at 1x and still collect the equity premium is to keep a
core long position and add a long-or-flat timing layer; that is calculated in #15 and #16.

**The overlay calculation.** Holding the micro future at 1x and stepping aside in the last half
hour when the intraday signal is negative stays within 1x and keeps the equity premium. Using the
peer-reviewed in-sample numbers (#3) the layer adds 3.21 % a year before costs and costs 2.70 %
a year at 2.16 bps per round trip. Because the futures account is taxed every year at 15 % with
no exemption, while the benchmark ETF held for more than 3 years is exempt, the whole account has
to earn 10.76 % gross to match a 7 % benchmark (#15). The unhaircut in-sample edge falls short
(2.6 against 3.0 bps per round trip); after the usual 58 % post-publication decay (McLean and
Pontiff, reviewed in run 20261215T0300) or with the out-of-sample disappearance reported by
Rosa (#6), it is clearly negative (#16). Unmodelled items all go against the strategy: quarterly
rolls, a EURO STOXX 50 core instead of a global index, interest on the collateral at below the
benchmark rate, and the 20 % drawdown stop, which an equity-like 1x book hits in ordinary bear
markets (the E-mini's 19.35 % volatility, #2 Table IX, makes a 20 % peak-to-trough fall common).

**Calendar and event effects.** The overnight drift is real and persistent before costs, but its
simple form loses money after spreads (#1). The pre-FOMC drift disappeared after 2015 (#7). The
"buy the dip" overnight rule is the one short-horizon result here that survives spreads in the
source (#2): 4.04 % a year with a Sharpe ratio of 1.10 and almost no beta, traded between 1:30 and
3:30 ET, which is 7:30 to 9:30 Prague time, convenient for a European bot. It is a candidate
**complement** (low correlation, PROTOCOL 4.6), not a way to beat buy and hold: at 1x it earns
about half the index return, and it cannot be stacked on a 1x core without exceeding 1x for two
hours a day. Its evidence is a single working paper through 2020; it has no independent
replication or post-publication test, and commissions were not modelled (only the spread).

**Swing horizon.** The few net-of-cost daily-horizon futures results are machine-learning
long-short books on 60 to 88 futures (#8, #9): break-even costs of 2 to 6 bps, samples ending in
2015 to 2019, market-neutral returns, and position counts that a 1 000 000 CZK account cannot hold
in most of those markets without exceeding 1x (one full-size commodity or bond contract is often
larger than the account). They are evidence that cost-efficient futures trading can harvest
small signals, not evidence that a retail account can beat an equity index in return.

**Base rate.** Retail futures day traders lose: 97 % of persistent Brazilian index-futures day
traders lost money, and Taiwanese futures day traders lost on average even before costs (#10).
Together with the Taiwan stock evidence in run 20261215T0300 (under 1 % persistently profitable)
the base rate is unambiguous.

**Strategy checklist (PROTOCOL 4.4), for the long-or-flat last-half-hour overlay on FSXE.**
1. Sample: equity index futures, Dec 1974 to May 2020 (#3); international cash indices 2005 to 2017 (#4).
2. Out of sample: Li et al. negative R² for Germany and the US (#4); Rosa: predictability disappears (#6).
3. Costs: not in the source (#3); added here at 2.16 bps per round trip (#14).
4. After publication (Gao et al. 2018): no net-of-cost evidence found; Rosa's out-of-sample result is negative.
5. Independent replication: yes for the in-sample effect (#3, #4), not for net profitability.
6. Multiple testing: thresholds and signal choices multiply variants; Rosa's threshold finding is itself a search over thresholds. Not addressed in a deflated way.
7. EU retail access: Eurex micro futures at IBKR, no short selling of securities needed, free Eurex L1 data (run 20261215T0300); KID for retail not checked here.
8. Feasible at 250 000 to 1 000 000 CZK: yes at ≤ 1x (#13), not at 2 000 to 100 000 CZK.
9. Net against the benchmark: behind in the base and pessimistic cases at every size and horizon; the optimistic case is about −0.5 points a year over 3 to 10 years (#16).
10. Return over time: gross 7.0 / 8.35 / 10.21 % (pessimistic: edge gone; base: 58 % haircut; optimistic: in-sample), volatility about 20 % (equity core), maximum drawdown that of the index (the E-mini fell more than 50 % in 2008, not measured here), 125 round trips a year, position fraction 1. `--project` (#16): at 500 000 CZK after 10 years 713 494 / 796 538 / 925 199 CZK against 966 791 CZK.

**Counter-arguments.** (a) Aleti, Bollerslev and Siggaard (#5) is a strong peer-reviewed result
with out-of-sample, after-cost Sharpe ratios; if its sample runs past 2020 and its signals
transfer to Eurex futures it could beat the 3.0 bps hurdle. Its abstract says the gains
concentrate in high-uncertainty periods and does not report a return level, and its signals need
real-time cross-sectional factor data, which a natural person does not have cheaply; it stays
the strongest open lead (Q-106). (b) Rosa's thresholded variant (#6) may have a higher edge per
trade with fewer trades, which helps against a per-trade cost; that is testable once intraday
data exists (Q-107, 06:00 and 12:00 runs). (c) The 1x rule is the user's choice; with leverage
the Sharpe ratios of #2 and #3 would translate into returns above the index. That is a risk
decision for the user, not a research finding, and the 20 % drawdown stop and the 15 % yearly
tax would still apply.

**Deviations from the pre-registration.** None in substance. The planned regulator statistics on
retail futures traders (CFTC, ESMA) were replaced by two academic data sets (#10), because no
regulator publication on retail futures day-trading outcomes was found quickly; the CME contract
pages were not accessible. No own backtest was run. The prior was confirmed, with the added
finding that the 1x cap, not cost, is the binding constraint for intraday rules at these sizes.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 Table IX (b) returns 8.95 / 4.04 and "does not beat a passive position" | [1] PDF downloaded again, `pdftotext` | Row "Mean 8.95 0.38 −0.05 −0.59 1.91 4.04" found verbatim; sentence found (line break after "does") | None |
| #3 η(rROD) 6.86, Buy & Hold 8.76 | [2] PDF downloaded again | Both rows found verbatim | None |
| #11 IBKR Micro ESTX50 "≤ 1,000 EUR 0.25 /contract EUR 0.40 /contract" | [10] page fetched again | String present | None |
| Confidence caps | all rows | #1, #2 working paper → low; #5 abstract → lowered to low because it has no return figure; #8 abstract MDPI → low; #13 recomputes primary inputs → high allowed by 4.3 | #5 and #8 set to low |

Extra counter-evidence search: "0DTE options dealer gamma hedging intraday momentum S&P 500
2023 2024 last half hour return predictability" (search log #34): only an undergraduate thesis,
an exchange blog and vendor material, none showing a stronger post-2020 last-half-hour effect.
The conclusion stands.

## Implications for EvilTrade

- **D3 (horizon):** "intraday not viable" is confirmed at 250 000 to 1 000 000 CZK with a new,
  stronger reason: under the user's 1x leverage cap, intraday rules earn less than buy and hold
  even before costs, and the cost per round trip does not fall with account size. Swing
  (daily-horizon) evidence exists only for leveraged or market-neutral multi-futures books.
- **D1 (active part):** no change; "no active bot beats buy and hold for this user" stays the
  lean for short horizons. The overnight "buy the dip" rule (4 % a year, Sharpe about 1.1,
  beta about 0, 2004 to 2020) is worth one pre-registered own backtest as a **low-correlation
  complement**, reported separately as PROTOCOL 4.6 asks, not as a success.
- **D6 (account size):** for short-horizon strategies the size recommendation is "no size makes
  them beat buy and hold"; 500 000 CZK is the smallest size at which a near-1x Eurex micro
  position (3 contracts, 0.88x) is possible, if a test is wanted.
- **Benchmark:** break-even 3.0 bps per round trip for the long-or-flat overlay and 5.4 to 8.6
  bps for a standalone intraday rule (7 % scenario, 3 years), at all three sizes.
- Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:
- 2026-12-16 | 20261216T0300_Short-Horizon-Edges-At-500k-1M | Strategies | D1, D6 | P2 | Does the overnight "buy the dip" rule (long S&P 500 or EURO STOXX 50 micro futures 1:30 to 3:30 ET only after negative closing order flow; 4.04 % a year net of spread, Sharpe 1.10, beta 0.02 in 2004 to 2020, Boyarchenko, Larsen and Whelan) survive after 2020 and with IBKR commissions, as a low-correlation complement within 1x? Needs a free proxy for closing order flow and intraday data; candidate for the first pre-registered own backtest.
- 2026-12-16 | 20261216T0300_Short-Horizon-Edges-At-500k-1M | Strategies | D3 | P2 | Q-106 still open: obtain the full text of Aleti, Bollerslev and Siggaard (Management Science 2025): sample end, cost level, return level at 1x and whether the factor data needed in real time is available to a natural person. Only remaining intraday lead with peer-reviewed after-cost out-of-sample evidence.
- 2026-12-16 | 20261216T0300_Short-Horizon-Edges-At-500k-1M | Risk management | D1, D3 | P3 | Is there any evidence-based case for relaxing the 1x cap only for intraday positions (no overnight exposure), given that short-horizon rules have high Sharpe ratios but low returns at 1x? Only relevant if the user wants to revisit his leverage rule; the 20 % drawdown stop and yearly tax still apply.

## Sources

1. Boyarchenko, N., Larsen, L. C., Whelan, P., "The Overnight Drift", Federal Reserve Bank of New York Staff Report 917, Feb 2020, revised Aug 2022 (published Review of Financial Studies 36(9), 2023, 3502-3547), https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf, accessed 2026-12-16, full text (working-paper version).
2. Baltussen, G., Da, Z., Lammers, S., Martens, M., "Hedging demand and market intraday momentum", Journal of Financial Economics 142 (2021) 377-403, https://www3.nd.edu/~zda/intramom.pdf, accessed 2026-12-16, full text (co-author's page, publisher layout).
3. Li, Z., Sakkas, A., Urquhart, A., "Intraday time series momentum: global evidence and links to market characteristics", Journal of Financial Markets 57 (2022) 100619, https://centaur.reading.ac.uk/95566/1/Accepted-Version.pdf, accessed 2026-12-16, full text (accepted manuscript, University of Reading repository).
4. Aleti, S., Bollerslev, T., Siggaard, M., "Intraday Market Return Predictability Culled from the Factor Zoo", Management Science 71(9), 2025, 7731-7751, https://econpapers.repec.org/RePEc:inm:ormnsc:v:71:y:2025:i:9:p:7731-7751, accessed 2026-12-16, abstract only.
5. Rosa, C., "Understanding intraday momentum strategies", Journal of Futures Markets 42(12), 2022, 2218-2234, https://econpapers.repec.org/RePEc:wly:jfutmk:v:42:y:2022:i:12:p:2218-2234, accessed 2026-12-16, abstract only.
6. Kurov, A., Wolfe, M. H., Gilbert, T., "The disappearing pre-FOMC announcement drift", Finance Research Letters 40 (2021) 101781, https://ideas.repec.org/a/eee/finlet/v40y2021ics1544612320315956.html, accessed 2026-12-16, abstract only.
7. Waldow, F., Schnaubelt, M., Krauss, C., Fischer, T. G., "Machine Learning in Futures Markets", Journal of Risk and Financial Management 14(3), 2021, 119, https://ideas.repec.org/a/gam/jjrfmx/v14y2021i3p119-d516207.html, accessed 2026-12-16, abstract only.
8. Lim, B., Zohren, S., Roberts, S., "Enhancing Time Series Momentum Strategies Using Deep Neural Networks", arXiv 1904.04912v3, 27 Sep 2020, https://arxiv.org/pdf/1904.04912, accessed 2026-12-16, full text.
9. Chague, F., De-Losso, R., Giovannetti, B., "Day trading for a living?", FGV EESP Textos para Discussão 525, Feb 2020, https://econpapers.repec.org/RePEc:fgv:eesptd:525, accessed 2026-12-16, abstract only.
10. Interactive Brokers Ireland, "Commissions Futures" (Europe and US tables), https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php, accessed 2026-12-16, official page.
11. Eurex, "Micro-EURO STOXX 50 Index Futures", contract specifications, https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510, accessed 2026-12-16, official page.
12. Česká národní banka, kurzy devizového trhu 15.12.2026 #240, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-16, official page.
13. STOXX, EURO STOXX 50 historical data, https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt, accessed 2026-12-16, official page (data file).
14. Kuo, W.-Y., Lin, T.-C., "Overconfident individual day traders: Evidence from the Taiwan futures market", Journal of Banking & Finance 37(9), 2013, 3548-3561, https://econpapers.repec.org/RePEc:eee:jbfina:v:37:y:2013:i:9:p:3548-3561, accessed 2026-12-16, abstract only.
15. Federal Reserve Bank of St. Louis, FRED series SP500 and NASDAQ100, https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500, accessed 2026-12-16, official page (context only, Analysis).

Leads not accessed:
- Aleti, Bollerslev, Siggaard (2025) full text, https://doi.org/10.1287/mnsc.2023.01657 (no open copy found).
- Rosa (2022) full text, https://doi.org/10.1002/fut.22375 (Wiley).
- Waldow et al. (2021) full text, https://www.mdpi.com/1911-8074/14/3/119 (403 to direct download).
- Chague et al. full text, https://repositorio.fgv.br/bitstreams/0f00dd78-6909-4f91-84d5-aef8803e6436/download (returned HTML).
- Kuo and Lin (2013) working paper, https://repository.hku.hk/bitstream/10722/184789/1/content.pdf (proxy 502).
- CME Micro E-mini contract specifications (cmegroup.com, connection refused).

## Review note (2026-12-16, review 20261216T2100)

The overlay projection (#16, `data/project_longflat_overlay.txt`) treats the held future as earning
the index return. Run 20261216T1800 shows that an IBKR futures account earns almost no interest on
its cash below a NAV of USD 100 000 while the future's price deducts it, so at 250 000 CZK the held
future trails the index by up to 4 to 5 points a year unless idle cash sits in a money-market ETF.
The overlay's 10-year results are therefore optimistic; with the cash effect they are 1.36 / 1.50 /
1.72 million CZK at 1 000 000 CZK (run 20261216T1800 #5). The conclusion (no short-horizon rule beats
buy and hold at 1x) is unchanged and strengthened. All checked claims confirmed.
