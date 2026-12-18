# Devil's advocate: does equity plus a small trend overlay of micro futures beat buy and hold?

- Run: 20261218T1500_DA-Equity-Plus-Trend-Overlay
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-147 (P1)   Decisions: D1, D3, D6
- Research question: Devil's advocate against the positive lean "equity 1x in a UCITS ETF plus a
  trend overlay of 4 to 8 micro futures at 1x to 2x notional beats buy and hold for this user":
  pre-registered on free data with 2010 onward as hold-out, after costs, financing spread, the
  IBKR cash rule, Czech tax on the overlay only, and the 20 % stop with one restart (U-23).
  Does the target survive?
- Devil's advocate: yes (target: the positive lean above, the last open lead that could flip D1)
- Length: about 3 100 words with the tables, slightly over the soft limit; not split because the
  own test, the after-tax model and the buildability check together decide one P1 question.

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The target does **not** survive. A 5-market time-series
momentum (TSMOM) overlay built from free data (US equity, European equity, US 10-year, Bund
10-year, EUR/USD) earns, in the hold-out 2010-01 to the latest month, a net overlay excess of
about **0 to +1 point a year** (share of account equity, after trading and roll costs and the
equity-futures financing spread, before tax) at 2x notional, below the **+1.93 points a year**
that run 20261218T0300 (unreviewed) found a split account at 500 000 CZK needs to tie with buy
and hold after Czech tax and the IBKR cash rule. Expected D1 effect: the last P1 lead closes;
D1 stays "no active bot beats buy and hold for this user".

**Why this prior.** (1) Run 20261217T0600 (reviewed): the 58-market AQR factor as a 2x overlay
gave +1.36 points a year before tax in 2010–2026 and about +0.02 in 2016–2026, not significant
(DSR 0.34). Five markets have less breadth, so a lower Sharpe is expected. (2) Run
20261218T0300 (unreviewed): the split account needs about +1.9 points a year of overlay excess
because margin cash earns about zero at IBKR below USD 100 000 NAV. (3) Run 20261218T1200
(unreviewed): net long equity-index futures currently pay about 0.3 to 0.7 % a year over the
overnight rate. (4) The published post-2010 managed-futures record is weak compared with its
pre-2010 record.

**What would refute or change it.**
- The target survives if **all** of: (a) V1's hold-out net overlay excess is at least
  +1.93 points a year (or the break-even recomputed in this run with the same tools, if it
  differs); (b) the after-tax split-account projection at 500 000 CZK over 10 years with that
  excess is at least buy and hold's; (c) with the 20 % stop and one R2 restart (U-23,
  `max_restarts=1`) the hold-out pre-tax ending wealth of equity plus overlay is at least that of
  unstopped buy and hold; (d) the in-sample excess is also positive.
- "Survives weakened" if the hold-out net excess is positive but below the break-even, or if (a)
  holds only under the optimistic cost set.
- "Fails" if the hold-out net excess is zero or negative.
- Literature that would move me: peer-reviewed or regulator evidence that a trend overlay with
  few markets (fewer than 10) kept most of the diversified factor's benefit after 2010, or an
  independent post-2010 managed-futures index record clearly above cash after fees.

**Own test, fixed now (PROTOCOL 4.7).**
- Data: `tools/backtest/futures_data.py` sources (run 20261218T0900, unreviewed), fetched to a
  cache outside the repository: Ken French US and Developed Europe daily factors (equity excess
  returns), FRED DGS10 and DTB3, Bundesbank 10-year Bund yields (monthly series; daily not used
  so that all markets share one monthly frequency), ECB 3-month Euribor (monthly), Fed/ECB EUR/USD
  and Bundesbank USD/DEM before 1999. Everything is converted to **monthly** synthetic futures
  excess returns: US equity = Mkt-RF; European equity in EUR = Europe USD total return converted
  to EUR minus 3-month Euribor; bonds = `bond_future_excess_from_yield` (10-year par bond from
  month-end yields minus 3-month bill / Euribor); EUR/USD = spot return + Euribor − T-bill.
  Sample 1994-01 to the latest common month. Hold-out: **2010-01 onward**. In-sample: first
  month with a valid signal and volatility estimate (needs 24 months) to 2009-12.
- Signal (Moskowitz, Ooi and Pedersen 2012, monthly form): sign of the past 12-month cumulative
  excess return of each market, observed at month end t, held over month t+1. Volatility per
  market: exponentially weighted standard deviation of monthly excess returns, half-life 12
  months, at least 24 months of history, annualised. Raw weight w_i = sign_i × (0.40 / σ_i) / N.
- **V1 (primary):** N = 5 markets, raw weights scaled down so gross notional Σ|w_i| ≤ **2.0**
  (never scaled up). **V2:** same with cap **1.0**. **V3 (add-on, descriptive):** V1 plus crude
  (EIA held contract 2, real NYMEX, to 2024-03) and gold (World Bank monthly average price minus
  T-bill, signal lagged one extra month), N = 7, cap 2.0, sample ends 2024-03. Only V1 decides the
  verdict; V2 and V3 are reported. No other variant, lookback or parameter will be tried; any
  extra run is logged as a trial and labelled exploratory.
- Costs (base): 3 bps of notional per unit of |Δw| traded, plus 4 rolls a year per market at
  2 bps of |w| (round trip) per roll; equity-futures financing spread charged on **net long**
  equity-index notional only (long pays, short receives) at **0.30 % a year** (period-matched
  level, run 20261218T1200 unreviewed suggests 0.1 to 0.4 % for long backtests), sensitivity
  0 % and 0.65 %. Pessimistic cost set: 6 bps per unit traded, 4 bps per roll, spread 0.65 %.
- Account (for the stop test, monthly, pre-tax): equity leg = 70 % US + 30 % Developed Europe
  total return in USD, rebalanced monthly (proxy for a developed-world ETF); account return =
  equity return + overlay net excess − margin drag, with margin drag = c × (T-bill), c = 0.489
  (share held as IBKR cash for margin and buffer at a 10 % buffer, run 20261218T0300) as
  base and 0.343 (5 % buffer) as sensitivity. Stop: 20 % drawdown from peak, R2 restart on a
  month-end close above the 10-month average, at most one restart (`max_restarts=1`), compared
  with unstopped buy and hold of the same equity leg.
- After tax: `tools/backtest/cz_tax.split_account_projection` and the break-even search of run
  20261218T0300 (`data/reproject.py`), with V1's hold-out net excess as `overlay_excess`, for
  250 000, 500 000 and 1 000 000 CZK; `benchmark.py --grid` for the futures leg with
  `--active-small-sales-exemption 0`; `--project` with pessimistic / base / optimistic gross.
- Statistics: Sharpe of the overlay excess and of the account's active return; deflated Sharpe
  ratio with the honest trial count from `trials.md` plus this run's trials; t-statistic of the
  hold-out mean.
- Granularity check: number of micro contracts needed at 2x notional per account size, from the
  contract notionals in runs 20261217T1500 (reviewed) and 20261216T0900 (reviewed).

**Search plan.**
- Kinds of sources: peer-reviewed trend-following and managed-futures papers (JFE, JPM, FAJ,
  J. Portfolio Management, J. Alternative Investments), central bank or regulator work on CTA
  performance, index methodology pages (SG CTA, BarclayHedge) only as data descriptions, and the
  earlier EvilTrade runs.
- Key terms: "time series momentum post-publication performance", "trend following 2010s
  underperformance", "managed futures performance after 2008", "trend following number of
  markets diversification", "crisis alpha trend following equity drawdowns", "Hurst Ooi
  Pedersen century of evidence", "You can't always trend when you want", "trend following
  overlay equity portfolio".
- **Searches for the opposite answer** (that the overlay does beat buy and hold): "trend
  following works with few markets", "managed futures 2022 performance record", "trend overlay
  equity portfolio improves return", "time series momentum robust out of sample 2010-2024".

## TL;DR

The target **formally survives, weakened, but does not beat buy and hold in any buildable form**.
On free data the pre-registered 5-market trend overlay (V1, 2x notional) earned **+1.81 points a
year** of net excess in the 2010–2026 hold-out (t = 0.78), just below the **+1.90 points** the
split account needs to tie with buy and hold after Czech tax and the IBKR cash rule, and about
**+0.20** since 2016 (#1, #2). On the actual year-by-year hold-out path, where loss years earn no
tax credit, the 500 000 CZK account beat buy and hold in only **2 of 7** ten-year windows (#3).
The user's 20 % stop with one restart stopped the account twice (2011-09, 2016-01) and left it flat
from 2016, with 5.27 % a year against 12.12 % for unstopped buy and hold (#4). The overlay also
cannot be built at 250 000 to 1 000 000 CZK: the bond legs carry most of its risk and no contract
small enough was found (#13). D1 stays "no active bot beats buy and hold for this user".

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | V1 (5 markets, 12-month sign, 40 %/σ, gross notional capped at 2x), net of 3 bps per unit traded, 4 rolls at 2 bps and a 0.30 % spread on net long equity notional: overlay excess **+9.27** points a year in-sample 1996–2009 (t = 3.07), **+1.81** in the hold-out 2010-01 to 2026-10 (t = 0.78, volatility 9.55 %), **+0.20** from 2016, **+3.52** from 2022. Pessimistic costs: +1.36 (hold-out). Costs and spread together cost 0.39 points a year. | [1] | `overlay_test.txt`: V1_base, V1_pessimistic, V1_base_detail | own | low |
| 2 | Break-even overlay excess for the split account (ETF share 0.511, futures part 0.489 at a 10 % buffer, index 7 %, 10 years, Czech tax, IBKR cash rule): **+1.75 / +1.90 / +2.07** points a year with a 0 / 0.30 / 0.65 % spread on the futures-held equity leg, identical at 250 000, 500 000 and 1 000 000 CZK; for a 1x overlay (V2) **+0.95**. | [1] | `after_tax.txt`, "Break-even" | own (recomputes run 20261218T0300's tool, unreviewed) | low |
| 3 | With V1's actual yearly hold-out excess (tax paid in gain years, no loss carry-forward), 500 000 CZK ends 10 years between **−20.2 %** and **+2.0 %** relative to buy and hold (966 791 CZK); **2 of 7** windows (2010–2019, 2013–2022) are ahead. With the constant hold-out mean it ends at 960 862 CZK (−0.6 %). | [1] | `after_tax.txt`, last two blocks | own | low |
| 4 | Equity leg (70 % US + 30 % Europe) plus V1 with the 20 % stop and one R2 restart (U-23), hold-out: 2 stops (2011-09, 2016-01), 1 restart (2012-01), flat since 2016-01; CAGR **5.27 %** vs **12.12 %** for unstopped buy and hold; buy and hold under the same rule **5.46 %**. Without the stop: **12.80 %** vs 12.12 % (pre-tax, USD). | [1] | `overlay_test.txt`, "account" | own | low |
| 5 | V3 (V1 plus crude and gold, to 2024-03): hold-out **+2.43** points a year (V1 on the same months +1.94), from 2016 **−0.99**. Commodities lift the in-sample far more (+12.31). | [1] | V3_base, V1_base_same_period_as_V3 | own | low |
| 6 | Hold-out contribution by market (V1, gross): US equity +1.33, European equity +0.28, US 10-year +0.87, Bund +1.03, **EUR/USD −1.26** points a year; the two bond legs carry the largest average weights (0.48 and 0.62 of equity). Overlay correlation with the equity leg: −0.10 (full sample), 0.004 (hold-out). | [1] | V1_market_contribution_pp_yr; V1_base_detail | own | low |
| 7 | Honest trial count 46; hold-out PSR(>0) of the net excess 0.78; deflated Sharpe ratio 0.00 / 0.06 / 0.44 with an assumed cross-trial Sharpe dispersion of 0.5 / 0.25 / 0.1 a year. Not significant under any assumption. | [1] | stats_V1_base | own | low |
| 8 | Strongest published support: over 1880–2016 with 67 markets, "allocating 20% of the capital from a 60/40 portfolio to the time-series momentum strategy ... reduced the maximum portfolio drawdown, lowered portfolio volatility, and increased portfolio returns"; roll costs "are not accounted for in our simulations". | [2] | text before Exhibit 7; Data; cost paragraph | peer-reviewed | medium |
| 9 | Counter-evidence on the signal itself: asset-by-asset regressions "reveal little evidence of TSM, both in- and out-of-sample"; the strategy's profit is "virtually the same" as a sample-mean strategy. | [4] | abstract | abstract (peer-reviewed) | medium |
| 10 | Out-of-sample support: time-series momentum "has worked across" 82 securities not studied before (EM equity, swaps, EM FX, exotic commodities, CDS, volatility) and 16 equity factors. | [5] | abstract | abstract (peer-reviewed) | medium (with #8 for "trend works out of sample in diversified books") |
| 11 | Breadth matters: in a trend simulation the Sharpe ratio "increases until approximately 50 markets have been added". A 5-market book sits at the low end of that curve. | [6] | Figure 2 caption | working-paper (industry study) | low |
| 12 | The live CTA record (BTOP50, largest programmes, net of fees): **14.88 %** (2022), **−1.85 %** (2023), **5.50 %** (2024), **3.06 %** (2025), **10.99 %** (2026, estimate as of 18 Dec 2026). | [7] | YTD column | primary (index page; describes the index only) | high (as values printed); not evidence for a 5-market book |
| 13 | The smallest Bund future found is Euronext's mini Bund (MBUN, "€ 25,000 nominal value"); Eurex's micro suite has only equity index products (EURO STOXX 50, DAX, SMI). At 500 000 CZK (about EUR 20 400) V1's average Bund weight of 0.62 is about EUR 12 700 of exposure, about half of one mini contract; at 1 000 000 CZK about one contract. Eurex FGBL is EUR 100 000. | [8], [9], [1] | MBUN specification; micro product list; `overlay_test.txt` weights | primary (specs); own (sizing) | high (specs); low (sizing) |

Every row has its excerpt in `data/sources.md` (own rows point to the output files).

## Analysis

**What was tested.** The plan asked for the strongest buildable version of the last open lead:
keep the equity at 1x in a UCITS ETF (exempt after 3 years) and add a small trend book of micro
futures. Run 20261217T0600 (reviewed) found +1.36 points a year before tax in 2010–2026 for the
58-market AQR factor as a 2x overlay. This run rebuilt the overlay from free data on the five
markets run 20261218T0900 (unreviewed) judged usable (US and European equity, US 10-year, Bund,
EUR/USD), with the exact Moskowitz–Ooi–Pedersen sizing rule ([3], 40 % position volatility),
capped at 2x and 1x of account equity, and charged costs, the equity-futures financing spread of
run 20261218T1200 (unreviewed) and, for the comparison, the split-account tax and cash model of
run 20261218T0300 (unreviewed). Those three runs are unreviewed: their numbers are inputs, not
evidence, and they do not raise any confidence here.

**Result against the pre-registered bar.**
- (a) Hold-out net excess ≥ break-even: **no**, +1.81 against +1.90 (#1, #2). Only the
  optimistic cost set (no spread anywhere: +1.92 against +1.75) clears it.
- (b) After-tax 10-year projection ≥ buy and hold at 500 000 CZK: **no**, 960 862 against
  966 791 CZK with the mean; on the actual path 2 of 7 windows (#3).
- (c) With the 20 % stop and one restart, hold-out ≥ unstopped buy and hold: **no**, 5.27 %
  against 12.12 % a year (#4).
- (d) In-sample excess positive: **yes**, strongly (+9.27, t = 3.07).
By the pre-registered labels the target **survives weakened** (positive hold-out excess below the
break-even, and (a) holds only under optimistic costs). In plain words: it is a near-tie before
the stop and before granularity, and a clear loss after either.

**Why the path matters more than the mean.** The overlay's yearly excess swings between −12.8 %
and +19.4 % of equity in the hold-out (`overlay_test.txt`, yearly table). Futures gains are taxed
every year at 15 % and a loss year gives nothing back (no carry-forward for § 10 income, reviewed
run 20261215T1800). With a volatile overlay, that asymmetry alone costs several points over
10 years: windows with a mean of +1.26 and +1.63 ended 11.6 % and 9.4 % behind (#3). A constant-mean
projection, which `benchmark.py --project` and run 20261218T0300 both use, overstates the overlay.

**Why the stop kills it.** The equity leg is still 1x equity, so it inherits equity drawdowns, and
the overlay adds its own (9.5 % volatility, largely uncorrelated, #6). In 2011 and again in
January 2016 the combined account fell 20 % from its peak; under U-23 the second stop waits for the
user, so the simulation stays flat for ten years (#4). Unstopped buy and hold under the same rule
does no better (5.46 %): the cost is the rule, not the overlay. This matters beyond Q-147: any
equity-like bot judged against **unstopped** buy and hold carries this handicap (run 20261218T0300,
unreviewed, found the same: R2-1 keeps 0.50 of buy and hold's 10-year result after 2010).

**Breadth and buildability.** Published support is for diversified books: 67 markets in [2], 58
in the AQR factor, and an industry study puts the saturation near 50 markets (#11). Five markets
earned about the same hold-out excess as the 58-market factor did at the same notional (+1.81
against +1.36 before tax, but the AQR factor is gross of costs), so breadth did not hurt in this
sample; but one market (EUR/USD) cost 1.26 points and two bond legs earned most of the rest (#6),
which is exactly the concentration risk a 5-market book cannot diversify. The bond legs are also
the ones that cannot be held: no Eurex micro bond future exists, the smallest Bund contract found
is EUR 25 000 nominal on Euronext (#13; access at IBKR and a KID not checked), and the CME micro
10-year yield contract page was blocked. At 250 000 to 500 000 CZK a real book would hold one or
two equity micro contracts and perhaps one FX contract: an equity-and-FX trend book, which in this
test lost money on FX after 2010. Whole-contract rounding was not simulated (deviation, below).

**Strategy evidence checklist (PROTOCOL 4.4) for V1 inside the split account.**
1. Sample: synthetic futures excess returns from French (US, Developed Europe), FRED (DGS10,
   DTB3, DEXUSEU), Bundesbank (Bund yield, USD/DEM) and ECB (Euribor 3-month) data, monthly
   1994-02 to 2026-10; first signal month 1996-01. 2. Hold-out 2010-01 onward; nothing tuned;
   three variants fixed in the start commit. 3. Costs: 3 bps per unit traded, 4 rolls a year at
   2 bps, spread 0.30 % on net long equity notional (0.65 % and 0 % sensitivity; pessimistic 6 bps,
   4 bps, 0.65 %); split-account cash at IBKR's rule; tax 15 % yearly on futures. 4. After the
   idea's publication (2012): about +1.8 points before tax, about zero from 2016. 5. Independent
   replication: the trend premium is replicated out of sample ([2], [5]); counter-evidence on the
   signal ([4]); no replication of a 5-market overlay. 6. 46 trials; DSR 0.00 to 0.44 (#7).
   7. EU retail: equity micro futures yes (reviewed run 20261217T1500); bond legs not available at
   this size (#13); commodities legally uncertain (run 20261218T0600, unreviewed); needs leverage
   above 1x (2.5x gross), which needs the user's OK. 8. Not feasible as tested at 250 000 to
   1 000 000 CZK (#13). 9. Net vs benchmark: −0.6 % after 10 years with the mean, −20 % to +2 % on
   the actual path, far behind with the stop. 10. Return over time, gross a year in a 7 % index
   world, as one account taxed as futures (`benchmark.py` cannot split; pessimistic for the ETF
   leg): pessimistic **6.0 %** (2016-onward excess +0.20), base **7.6 %** (hold-out +1.81), optimistic
   **8.2 %** (with commodities, +2.43), each minus the margin drag 0.489 × 2.443 % ESTR (1.19 points);
   volatility 15 %; 4 round trips on 2.489x notional. After 10 years 500 000 CZK becomes
   **806 253 / 917 801 / 964 333** CZK against **966 791** (P(above) 24 / 36 / 42 %); 250 000 and
   1 000 000 CZK scale linearly (`data/projection.txt`, also 1, 3, 5 years). The split-tax version
   (#3) is the better estimate. No extra live haircut was applied, so even the base is optimistic.
   Grid (`data/grid.txt`, futures, no exemptions): break-even 8.14 % gross in the 7 % scenario over
   3 years, **203.4 bps per round trip** at 4 round trips, 8.66 % with 20 % volatility; the full
   0/4/7/10 % and 1/3-year grid is in the file.

**Counter-arguments (the strongest case for the target).**
- The hold-out shortfall is 0.09 points a year, far inside the noise (t = 0.78). A fair judge
  could call the pre-stop result a tie, and V3 with commodities (+2.43) clears the bar (#5).
- The live CTA record has been good recently: BTOP50 +14.88 % in 2022 and +10.99 % (estimate) in
  2026 (#12), and trend works out of sample in many markets (#10). A hold-out ending in a strong
  trend year could look better in a year.
- The margin geometry is conservative: a margin loan against the ETF, or bond and FX futures with
  lower margins than FSXE's 9.6 %, would raise the ETF share and lower the break-even (open
  question of run 20261218T0300).
- Synthetic futures from spot and yields are not the traded contracts (run 20261218T0900:
  correlation about 0.9 for equity and bond trend signals); the monthly 12-month sign is one of many
  trend rules, and faster or blended signals may do better (not tested to keep the trial count honest).
Against these: the bar was set before the test; costs here exclude whole-contract rounding,
slippage beyond 3 bps and any live decay; and the buildable book has no bond legs.

**Deviations from the pre-registration.**
- The break-even was recomputed (+1.90 rather than +1.93) because the overlay's own costs are
  inside the measured excess, so the futures cost in the split model covers only the futures-held
  equity leg; the spread on that leg was added as a sensitivity (0 / 0.30 / 0.65 %). Both were
  allowed by the registration ("or the break-even recomputed in this run").
- The V2 projection uses its own account geometry (futures part 0.244 for 1x notional); my first
  draft used the 2x geometry by mistake and was corrected before reporting.
- Added after seeing the first results, as diagnostics (not new trials): the stop events and
  buy and hold under the same stop, the per-market contributions, 5-year rolling windows (63 of 143
  stopped windows beat unstopped buy and hold), DSR under three dispersion assumptions, and the
  actual-path after-tax windows.
- The Bund monthly series equals the daily month-end values on all 352 overlapping months (check in
  `overlay_test.txt`), so using the monthly file loses nothing.
- Whole-contract granularity was assessed from contract sizes (#13), not simulated.
- `benchmark.py --project` takes a whole-account gross; I used the equity return plus the excess
  minus the margin drag, taxed as futures, which is pessimistic for the ETF leg; the split-tax
  result (#3) is reported alongside.

**Prior versus result.** Expected 0 to +1 point and a clear miss; found +1.81, a near-miss before
tax and stop. The prior was too pessimistic on the mean and right on the decision.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #8 Hurst et al. allocation result and roll-cost caveat | AQR PDF downloaded again, text extracted | "allocation reduced the maximum portfolio drawdown, lowered portfolio volatility, and increased portfolio returns." and "not accounted for in our simulations" found word for word | none |
| #13 mini Bund size | Euronext spec page fetched again | "€ 25,000 nominal value" found | none |
| #12 BTOP50 values | BarclayHedge page fetched again | 2023 row ends "-1.85%", 2024 row starts "1.17% 4.65%" as archived | none |
| #2 break-even model | `after_tax.py` check line | own re-code equals `cz_tax.split_account_projection` (969 936 CZK both) | none |

Extra counter-evidence search (search log #17, for the target): found only press and fund
marketing about strong 2025–2026 managed-futures returns, none on few-market or retail-size books;
nothing changes the verdict. Confidence caps: every own row is low; peer-reviewed abstracts medium
(#9, #10); #8 medium (one peer-reviewed article); #11 industry study low; specs high as facts of
record and dated today.

## Implications for EvilTrade

- **D1 (does an active bot beat buy and hold for this user):** unchanged, strengthened. The last
  P1 lead (Q-147) closes as "no buildable design beats buy and hold": the overlay is a near-tie
  before tax on a book the user cannot hold, and behind after Czech tax, the 20 % stop and
  granularity. Next: Q-143 (final synthesis) and the direction conversation (U-13 a).
- **D3 (horizon):** a monthly trend overlay is the slowest active candidate and still fails;
  nothing here argues for faster horizons.
- **D6 (validation):** the actual-path, no-carry-forward tax model changed the answer by up to
  20 % of the result; constant-mean projections should not be used alone for volatile overlays.
  The 20 % stop with one restart costs an equity-like account about half its 2010–2026 return
  whether or not it trades (#4); the synthesis should state this plainly.
- **Benchmark:** break-even 203.4 bps per round trip (futures grid); overlay break-even +1.90 points
  a year at all three sizes.
- **Low-correlation complement:** the overlay alone has about zero correlation with equities in
  the hold-out (#6) and +1.8 points a year net before tax at 9.5 % volatility; as a complement it
  is weak and not buildable at these sizes.
- Questions for the user: None.

## Open questions

- 2026-12-18 | 20261218T1500_DA-Equity-Plus-Trend-Overlay | Risk management | D6, D1 | P2 | The user's 20 % stop with one restart (U-23) left both buy and hold and the overlay account flat from 2016 in the own test (about 5.3 to 5.5 % a year vs 12.1 % unstopped, 2010–2026): should the final synthesis (Q-143) propose to the user a stop that is relative to buy and hold, or no automatic stop for an ETF-based core, since the stop and not the strategy decides the result?
- 2026-12-18 | 20261218T1500_DA-Equity-Plus-Trend-Overlay | Markets and products | D2, D1 | P3 | Can a Czech retail client at IBKR Ireland hold Bund and US 10-year exposure in units of about EUR 5 000 to 25 000 (Euronext mini Bund MBUN with a KID, CME Micro 10-Year Yield futures)? Only matters if a later run revives a futures overlay.

## Sources

1. Own calculation: `data/overlay_test.py` -> `data/overlay_test.txt`; `data/after_tax.py` ->
   `data/after_tax.txt`; `tools/benchmark.py` -> `data/grid.txt`, `data/projection.txt`. Inputs
   downloaded 2026-12-18 with `tools/backtest/futures_data.py fetch` (Kenneth R. French data library,
   US and Developed Europe daily factors, 202610 database; FRED DGS10, DTB3, DEXUSEU; Deutsche
   Bundesbank 10-year Bund yield monthly and daily, USD/DEM; ECB Euribor 3-month; EIA NYMEX WTI
   contracts 1 and 2; World Bank CMO monthly gold), full data, not committed (licences).
2. Hurst, B., Ooi, Y. H. and Pedersen, L. H., "A Century of Evidence on Trend-Following
   Investing", Journal of Portfolio Management 44(1), Fall 2017,
   https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf,
   accessed 2026-12-18, full text (authors' firm copy of the published article; exhibits are images).
3. Moskowitz, T. J., Ooi, Y. H. and Pedersen, L. H., "Time series momentum", Journal of Financial
   Economics 104(2), 2012, 228–250, https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf,
   accessed 2026-12-18, full text (author's page).
4. Huang, D., Li, J., Wang, L. and Zhou, G., "Time series momentum: Is it there?", Journal of
   Financial Economics 135(3), 2020, 774–794,
   https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794, accessed 2026-12-18,
   abstract only.
5. Babu, A., Levine, A., Ooi, Y. H., Pedersen, L. H. and Stamelos, E., "Trends Everywhere",
   Journal of Investment Management 18(1), 2020,
   https://www.aqr.com/Insights/Research/Journal-Article/Trends-Everywhere (journal page
   https://www.joim.com/trends-everywhere/, login), accessed 2026-12-18, abstract only.
6. Tricker, E. and Mitchell, M., "Market Diversification", Graham Capital Management Research
   Note, August 2017,
   https://www.grahamcapital.com/wp-content/uploads/2023/12/Market-Diversification_Graham-Research_August-2017.pdf,
   accessed 2026-12-18, full text (industry study).
7. BarclayHedge, "BTOP50 Index",
   https://portal.barclayhedge.com/cgi-bin/indices/displayHfIndex.cgi?indexCat=Barclay-Investable-Benchmarks&indexName=BTOP50-Index,
   accessed 2026-12-18, official page.
8. Euronext, "Fixed income mini futures – Bund 10yr" (MBUN) contract specification,
   https://live.euronext.com/en/resources/contracts-specifications/fixed-income-mini-futures-bund-10yr,
   accessed 2026-12-18, official page.
9. Eurex, "Product Overview" (micro products), https://www.eurex.com/micro, accessed 2026-12-18,
   official page.
10. Earlier runs. Reviewed: [20261217T0600_DA-Leverage-Cannot-Beat-BH](../20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md),
    [20261217T1500_Micro-Futures-Access-EU-Retail](../20261217T1500_Micro-Futures-Access-EU-Retail/README.md),
    [20261215T1800_CZ-Tax-Active-Instruments](../20261215T1800_CZ-Tax-Active-Instruments/README.md).
    Unreviewed (inputs only, marked as such): [20261218T0300_Futures-Cash-Restart-Split-Tax-Tools](../20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md),
    [20261218T0600_Commodity-Futures-Licence-CZ](../20261218T0600_Commodity-Futures-Licence-CZ/README.md),
    [20261218T0900_Free-Continuous-Futures-Data-Overlay](../20261218T0900_Free-Continuous-Futures-Data-Overlay/README.md),
    [20261218T1200_Micro-Futures-Financing-Spread](../20261218T1200_Micro-Futures-Financing-Spread/README.md).

Leads not accessed: Babu et al., "You can't always trend when you want" (no primary copy); CME
Micro 10-Year Yield futures specification (cmegroup.com blocked the request); Eurex micro factsheet
PDF (redirect); SSRN 3386035 (Cloudflare).

## Review note (2026-12-18, review 20261218T2100)

`data/overlay_test.py` re-run on freshly fetched inputs reproduces every number except the deflated Sharpe ratios, which move slightly (hold-out 0.057 / 0.435 instead of 0.064 / 0.444) because `trials.md` grew to 53 trials after this run; `data/after_tax.py` reproduces `after_tax.txt` identically. Row 13: the US 10-year leg might be buildable with CME Micro 10-Year Yield futures (a lead this run listed as not accessed; cmegroup.com also blocked the review); the Bund leg stays unbuildable below about 1 000 000 CZK and the verdict does not depend on it (the overlay misses the break-even before any granularity problem). Recorded as Q-169.
