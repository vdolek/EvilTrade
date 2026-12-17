# Devil's advocate: can a strategy levered 2x to 3x beat buy and hold at equal risk?

- Run: 20261217T0600_DA-Leverage-Cannot-Beat-BH
- Status: complete
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-127 (P1, user), Q-018   Decisions: D1, D3, D6
- Research question: Devil's advocate against the negative lean "no strategy levered 2x to 3x (trend book, overnight or short-horizon rules with high Sharpe but low return at 1x, risk-parity style mixes) beats buy and hold of the benchmark at equal volatility or equal drawdown after financing, margin, roll costs, Czech tax and the 20 % stop with today's restart rule".
- Devil's advocate: yes (target: the negative lean above, part of D1 "no active bot beats buy and hold for this user")
- Length: about 3 300 words of text without the pre-registration, above the soft limit because the four leverage families share one data set, one cost model and one verdict; splitting would have repeated the framing and the tax grid.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** the target (negative lean) **survives**, but less cleanly
  than D1 suggests.
  1. Leverage at equal volatility turns the question into one about Sharpe ratios: a book levered
     to the benchmark's volatility beats it only if its Sharpe ratio after financing, roll and
     trading costs exceeds the equity index's by roughly (tax drag + extra costs) / volatility.
     Expected: the strongest published case (Asness, Frazzini and Pedersen, levered risk parity
     beating the market at equal volatility over 1926 to 2010) exists and is peer-reviewed, but
     rests heavily on the 1981 to 2020 bond bull market; Anderson, Bianchi and Goldberg-type
     critiques (borrowing costs, sub-period instability) cut it down; after 2010, and above all
     after 2022, a levered stock/bond mix trails equities at equal volatility.
  2. Time-series momentum at equal volatility: AQR's TSMOM factor had a Sharpe ratio of about 0.40
     after 2010 (run 20261216T0900), below equities, so levering it cannot beat equities after
     2010; and equal equity volatility needs about 4x to 5x notional, above the 3x the user
     allows.
  3. Equity plus a trend overlay (100 % equity + trend, Winton style) at 2x to 3x notional is the
     candidate most likely to break the target: expected to beat equities at equal volatility
     before 2010 and to roughly tie or trail after 2010.
  4. Czech tax: futures gains are taxed every year with no time test, while buy and hold is
     deferred and exempt after 3 years; expected drag 1 to 2 points a year at a 7 % index, enough
     to turn a small pre-tax win into a net loss.
  5. The 20 % stop: at equal volatility to equities a levered book hits the stop about as often as
     buy and hold (60 % to 80 % of 5-year windows); with one restart (run 20261217T0300, R2c) the
     stop costs it a similar 1 to 3 points a year.
  Expected verdict: no candidate beats buy and hold at equal risk after costs, tax and the stop in
  **both** the in-sample and the hold-out; at most one candidate wins before 2010 only.
- **Why this prior:** reviewed runs 20261215T0600 (active families are diversifiers, not return
  enhancers), 20261216T0900 (TSMOM Sharpe 0.40 after 2010 vs about 0.6 for equities; trend books
  already run at about 3.8x notional), 20261216T1800 (futures cash yield near zero below USD 100 000
  NAV; 2x buy and hold hits the stop in about 97 % of 5-year windows); unreviewed run
  20261217T0300 (no restart rule keeps 90 % of buy and hold); the 2022 stock/bond drawdown.
- **What would refute or change it:** (a) a candidate that, levered to the benchmark's
  volatility with leverage at most 3x, beats buy and hold by more than **1 point a year after
  financing and trading costs (before tax)** in both the in-sample and the hold-out of the own
  test, and still beats it after `benchmark.py` tax in the base case; then the target fails and
  D1 must change to "a levered diversified book may beat buy and hold at equal risk".
  (b) Peer-reviewed post-publication or live (net of fees) evidence that levered risk parity, a
  levered 60/40 or equity plus trend beat the equity index at equal volatility after 2010.
  (c) A live retail product (for example a UCITS "efficient core" 90/60 fund) whose net record
  beats its equity benchmark at similar volatility since launch. A win in only one sample, or a
  win before tax that disappears after tax, is reported as "target survives, weakened".
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Data: Kenneth French US market (Mkt-RF, RF) monthly 1926-07 onward; FRED GS10 (10-year
    Treasury constant maturity, monthly) 1953-04 onward, bond total return approximated by
    re-pricing a 10-year par bond at the next month's yield (coupon = last yield, maturity
    10 − 1/12 years) plus nothing else; AQR TSMOM factor monthly (as run 20261216T0900); French
    developed market as a second equity series where TSMOM is used. All returns as excess over
    RF, then the financing and cost model below.
  - Split: in-sample start of data to 2009-12; hold-out 2010-01 to latest. Nothing tuned; every
    parameter fixed here.
  - Candidates (each a row in `trials.md`):
    - **L1 levered 60/40**: 60 % US equity + 40 % 10-year bond, monthly rebalance, scaled each
      month so its trailing 36-month volatility equals the equity index's trailing 36-month
      volatility (both known at the decision date), gross notional capped at 3x.
    - **L2 risk parity (2 assets)**: equity and bond weights inverse to their trailing 36-month
      volatility, then scaled as L1, cap 3x.
    - **L3 TSMOM at 3x**: the AQR TSMOM factor scaled to 3x gross notional (factor × 3 / 3.84),
      the most the user would allow (equal equity volatility would need more).
    - **L4 equity + trend**: 1x equity (developed markets for the TSMOM sample) plus TSMOM at
      1x notional (factor ÷ 3.84 ... i.e. 2x total notional), no further scaling; also reported
      at 3x total (TSMOM at 2x notional).
  - Benchmark at equal risk: buy and hold (1x) and buy and hold scaled to the candidate's
    realised volatility over the same sample (financed at the same cost if above 1x).
  - Costs: leverage via futures financed at RF + **0.30 %** a year on notional above 1x
    (sensitivity 0 % and 0.60 %); trading 3 bps per unit of notional traded including 4 quarterly
    rolls a year; cash of the account earns RF (money-market ETF case) and, as sensitivity,
    RF − 2 points (cash at IBKR below USD 100 000 NAV, run 20261216T1800).
  - Stop: user's 20 % drawdown from the account's peak at month-end, exit at that close, with the
    R2c restart of run 20261217T0300 applied to the strategy's own shadow equity (re-enter at a
    month-end close above its 10-month average, at most one automatic restart per 5 years).
  - Measures: CAGR, volatility, Sharpe, maximum drawdown in each sample; excess CAGR over buy and
    hold at equal volatility; probabilistic Sharpe ratio of the candidate against equity's Sharpe;
    share of 5-year windows with a stop; full-sample CAGR with stop and R2c. Then `benchmark.py
    --grid` and `--project` (futures: `--active-small-sales-exemption 0`) with the pessimistic,
    base and optimistic gross return derived from the results.
  - Success criterion for "the target fails": point (a) above.
- **Search plan:** (1) the strongest case: Asness, Frazzini and Pedersen "Leverage aversion and
  risk parity" (FAJ 2012), Frazzini and Pedersen "Betting against beta" (JFE 2014), Asness "Why
  not 100 % equities" (JPM 1996), Hurst, Ooi and Pedersen "A century of evidence on trend-following"
  (JPM 2017), Bhansali and others on risk parity; (2) **opposite answer**: Anderson, Bianchi and
  Goldberg "Will my risk parity strategy outperform?" (FAJ 2012), Novy-Marx and Velikov "Betting
  against betting against beta" (JFE 2022), risk parity in 2022, critiques of leverage costs and
  volatility drag of daily leveraged ETFs; (3) live records: UCITS "efficient core" 90/60 ETF
  factsheet (WisdomTree), US risk-parity ETF and fund factsheets; (4) costs: IBKR margin and
  interest pages, CME or Eurex material on the financing implied in index futures (implied
  repo / basis); (5) Czech tax of futures versus ETFs from reviewed runs (20261215T1800). Key
  terms: "leverage aversion risk parity", "risk parity performance 2022", "implied financing
  rate equity index futures", "efficient core 90/60 performance", "betting against beta
  replication transaction costs".

## TL;DR

The target **survives, but weakened**: no levered design passes the pre-registered bar (more
than 1 point a year ahead of buy and hold at equal volatility in both samples **and** still
ahead after Czech tax in the base case). Levered stock/bond mixes, the textbook argument
(#1, #2), do not beat a 100 % equity index at equal volatility in the own test: a levered 60/40
roughly ties, two-asset risk parity trails by 0.9 to 3.4 points a year, and both lost heavily
from 2022 (#3, #4). Time-series momentum at the user's 3x cap trails after 2010 (#6). The one
real lead is **equity plus a trend overlay** (1x equity + time-series momentum at 2x notional,
3x gross): +7.9 points a year before 2010 and +1.4 after, before tax, at about the index's
volatility and with smaller drawdowns (#7), consistent with the peer-reviewed trend evidence
(#5). But the post-2010 edge is not significant, is about zero after 2016, disappears with
costlier financing or with IBKR's cash rule below USD 100 000 NAV (#7, #8, #10), falls below
the after-tax break-even once the user's 20 % stop is applied (#9), and the 58-market book
behind it cannot be built at 250 000 to 1 000 000 CZK (#11).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Strongest published case: US stocks and bonds 1926–2010, risk parity levered to the market portfolio's volatility earned **7.99 %** a year over T-bills against **3.84 %** for the value-weighted stock/bond market portfolio, both at **15.08 %** volatility (Sharpe 0.53 vs 0.25); the leverage constant is set to match "the ex post realized volatility". | [6] | Table 2, Panel A and notes | peer-reviewed | medium |
| 2 | The same edge shrinks with the financing rate: financed at LIBOR (62.3 bps over T-bills) the RP-minus-market excess return is **1.81 %** with t = **1.29** (not significant); the authors note futures give leverage "at an implicit cost that is lower than LIBOR". | [6] | Table B1, Panel A; Appendix B | peer-reviewed | medium |
| 3 | Counter-evidence: "after accounting for market frictions, a risk parity strategy levered to match market volatility underperforms the market on the basis of both return and risk-adjusted return"; results depend materially on start and end dates. | [7] | abstract | abstract (peer-reviewed) | medium (with #1 for "the levered-RP edge is fragile to costs and sample") |
| 4 | Own, US monthly, equal volatility to the US equity index, financing RF + 0.30 %, ex-ante scaling: levered 60/40 **+0.04** (1956–2009) and **+0.35** points a year (2010–2026, t = 0.31); two-asset risk parity **−0.88** and **−3.39**; since 2022 **−6.68** (60/40) and **−18.33** points a year (risk parity, maximum drawdown −50.5 %). | [1], [2], [4] | `out_spread0.003_cashpen0.txt`, rows L1, L2 | own | low |
| 5 | Adding time-series momentum to a stock/bond portfolio "reduced the maximum portfolio drawdown, lowered portfolio volatility, and increased portfolio returns" over 1880–2016 (20 % allocation, trend net of fees and costs). | [8] | text introducing Exhibit 7; Exhibit 7 notes | peer-reviewed | medium |
| 6 | Own, AQR TSMOM factor at the user's 3x cap (≈ 0.78 of the published factor): **+9.96** points a year over developed-market buy and hold at equal volatility in 1990–2009, **−4.78** in 2010–2026 (Sharpe 0.26 vs 0.70). | [1], [3], [5] | rows L3 | own | low |
| 7 | Own, developed equity 1x + TSMOM at 2x notional (L4b, 3x gross): CAGR **12.64 %** vs **11.12 %** for buy and hold in 2010-01 to 2026-05 at similar volatility (14.93 % vs 14.65 %), edge at equal volatility **+1.36** points (t = 0.73), in 1990–2009 **+7.93** (t = 5.12); 2016–2026 **+0.02**. Sensitivity of the 2010–2026 edge: **+2.02** (financing at RF), **+0.70** (RF + 0.60 %), **−0.85** (account cash 2 points below RF, IBKR rule). L4 (TSMOM at 1x notional): +3.91 / +0.91. | [1], [3], [5] | rows L4, L4b in all four `out_*.txt` | own | low |
| 8 | Own: deflated Sharpe ratio of the active return (L4b minus buy and hold at equal volatility) with the honest trial count of 41: **0.34** full sample (L4 0.43); hold-out active Sharpe +0.18 a year, PSR(>0) 0.77. Not significant. | [1] | end of `out_spread0.003_cashpen0.txt` | own | low |
| 9 | Own: with the user's 20 % stop and the R2c restart of run 20261217T0300 (unreviewed), L4b 2010–2026 CAGR **11.55 %** vs 11.12 % for unstopped buy and hold (1 stop); `benchmark.py` (futures, no exemptions, 4 round trips) puts the break-even at **8.14 %** gross in the 7 % scenario over 3 years (203 bps per round trip); gross 6.2 / 7.4 / 8.4 % turns 500 000 CZK into **827 325 / 911 135 / 986 732 CZK** after 10 years vs **966 791 CZK**, P(above benchmark) 26 % / 36 % / 44 %. | [1] | `out_spread0.003_cashpen0.txt`; `grid.txt`; `projection.txt` | own | low |
| 10 | IBKR Ireland pays no interest on the first USD 10 000 and scales the rate with NAV below USD 100 000: example "NAV = €80,000 / Cash = €20,000" earns **0.843 %** (rates of 11 Dec 2026). | [10] | "EUR Interest Rate Comparison"; rates table | primary | high |
| 11 | The lead is a 58-market futures book; at 500 000 CZK and 1x a diversified trend book holds about 3 contracts in total and no bond future fits even at 1 000 000 CZK (reviewed run 20261216T0900, #7), so a 2x-notional trend sleeve means roughly 6 micro contracts: a different, far less diversified strategy than the one tested. | [12], own | run 20261216T0900 Key finding 7 | own (on reviewed primary contract data) | low |
| 12 | The low-risk factor that would justify levering "safe" equities is fragile: "For each dollar invested in BAB, the strategy commits on average $1.05 to stocks in the bottom 1% of total market capitalization". | [9] | abstract | abstract (peer-reviewed) | medium |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Framing.** At equal volatility, leverage only rescales a strategy's Sharpe ratio. A book
levered to the index's volatility beats the index in return if and only if its Sharpe ratio,
after financing above the cash rate, roll and trading costs, exceeds the index's by enough to
also pay the extra tax that a futures account owes every year (futures have no 3-year time test,
reviewed run 20261215T1800). With an index at 15 % volatility, the 1.14-point gap between the
7 % scenario and the 8.14 % break-even (#9) means the levered book needs a Sharpe about 0.08
higher than the index **after** costs, sustained for decades. That is the bar every candidate
below is measured against.

**1. Levered stock/bond mixes (risk parity, levered 60/40).** This is the strongest textbook
case and it is real in its own terms (#1): over 1926–2010 the levered risk-parity portfolio
beat the stock/bond market portfolio at the same volatility. Three things weaken it for this
user. (a) The comparison is against a 68/32 stock/bond market portfolio with a Sharpe of 0.25,
not against a 100 % equity index; the user's benchmark is equity. (b) The edge depends on
financing (#2) and on a bond bull market: with ex-ante scaling to equity volatility and a
modest financing spread, the own test finds a tie for levered 60/40 and a loss for risk parity
in 1956–2009 and in 2010–2026 (#4); the 1956 start misses the 1930s, when bonds helped most.
(c) Since 2022 stock/bond correlation turned positive and the levered bond leg lost: −6.7 and
−18.3 points a year against equities (#4). Anderson, Bianchi and Goldberg reach the same
conclusion from 1926–2010 with frictions (#3). Verdict for this family: **target survives**.

**2. Trend book levered to the cap.** Time-series momentum already runs at about 3.84x notional
(reviewed run 20261216T0900). At the 3x cap it is *below* the published factor, has about
10 % volatility, and beat buy and hold at equal volatility only before 2010 (#6). After 2010 its
Sharpe (0.26) is far below equities' (0.70), so no leverage can help. **Target survives.**

**3. Equity plus a trend overlay.** This is where the target is weakest. Keeping the index at
1x and adding trend on top (L4, L4b) does not need the trend book to beat equities on its own;
it needs trend's return to be positive after financing and its correlation with equities to be
low or negative in bear markets. Hurst, Ooi and Pedersen find exactly this over 137 years
(#5), and Winton's live trend-enhanced equity UCITS (reviewed run 20261216T0900, #2) is a
commercial version. In the own test L4b beat buy and hold at nearly the same volatility in
both samples and had a smaller maximum drawdown (#7). Under base costs it clears the
pre-registered 1-point hurdle in the hold-out (+1.36). But:
- it fails the second half of the criterion: with the user's stop and restart the hold-out edge
  shrinks to about +0.4 points, below the 1.14-point after-tax break-even; only the unstopped,
  base-cost case (8.4 % gross in a 7 % world) ends 10 years marginally ahead (#9), with a 44 %
  chance of beating buy and hold in the volatility simulation;
- the hold-out edge is statistically nil (t = 0.73, DSR 0.34 on the full sample, #8) and comes
  from 2010–2015 and 2022 (trend's good years); 2016–2026 is +0.02 (#7);
- the cost assumptions decide the sign: financing 0.3 points dearer or IBKR's cash rule (#10)
  turns it to +0.70 or −0.85 (#7);
- the tested object is AQR's 58-market, gross-of-cost factor with an assumed turnover; the user
  could hold about 6 micro contracts of trend (#11). Fewer markets mean a lower Sharpe; the
  research has no evidence on a 4-to-8-market version;
- in-sample is not honest: the factor was published in 2012 with 1985–2009 data, so only the
  hold-out counts, and that is where the edge is small.
Verdict for this family: **target survives, weakened**: the best candidate the project has
found, but not a demonstrated edge over buy and hold after the user's tax, stop and size.

**4. Other candidates named in the plan.** Overnight or short-horizon rules: no free data to
test at 2x to 3x here, and their 1x evidence (reviewed run 20261216T0300) was not re-examined;
by the framing above, leverage helps only if their after-cost Sharpe exceeds the index's, which
that run did not establish. Betting
against beta: its live usability rests on tiny stocks (#12) and needs short selling of single
stocks, outside the user's instruments. Daily-reset 2x/3x UCITS ETFs: not tested; they lever
the index itself (same Sharpe, path-dependent decay), so they cannot beat the index at equal
risk by construction (own inference, lead not accessed).

**Strategy evidence checklist (PROTOCOL 4.4) for L4b (equity 1x + trend 2x notional).**
1. Sample: developed-market equities (French) and AQR TSMOM (58 futures and forwards), monthly,
1990-07 to 2026-05. 2. Hold-out 2010-01 onward; nothing tuned; parameters fixed in the
pre-registration. 3. Financing RF + 0.30 % on notional above 1x (0 % and 0.60 % as sensitivity),
3 bps per unit traded, 4 rolls a year, assumed TSMOM turnover 0.5 a month; the factor itself is
gross of costs. 4. Post-publication (2012 onward): about +1 point a year before tax, about zero
since 2016. 5. Replication: the trend-plus-traditional-portfolio result is in Hurst et al. (#5)
and in live products; no independent replication of the 2x overlay. 6. 41 trials, DSR 0.34.
7. Accessible to EU retail only as a self-run futures book (IBKR; micro-contract access is
today's 15:00 question) or partly via trend UCITS funds; needs leverage above the user's 1x
(his OK required). 8. Not feasible as tested at 250 000 to 1 000 000 CZK (#11). 9. Net vs
benchmark: below in the base case with the stop; about level without it (#9). 10. Return over
time, gross a year in a 7 % index world: pessimistic **6.2 %** (cash at IBKR), base **7.4 %**
(hold-out with the stop and R2c), optimistic **8.4 %** (hold-out without the stop, base costs);
volatility about 15 %, maximum drawdown −25 % (hold-out) to −47 % (1990–2009), 4 round trips a
year on 3x notional, position fraction 1. `--project`: after 10 years 250 000 / 500 000 /
1 000 000 CZK become 413 662 / 455 568 / 493 366, 827 325 / 911 135 / 986 732 and
1 654 649 / 1 822 271 / 1 973 464 CZK vs 483 396 / 966 791 / 1 933 582 for buy and hold
(`data/projection.txt`; 1, 3, 5 years there too). The range is the hold-out, with no further
haircut for live decay, so it is optimistic for a 6-contract version.

**Counter-arguments against this run's verdict.** (a) Hurst et al. (#5) and the AFP evidence
(#1) are long, peer-reviewed and out-of-sample relative to earlier literature; 16 years of
hold-out is short, and trend's 2026 is strong (reviewed run 20261216T0900, #4), so a fairer
judge might call L4b "probably ahead before tax". (b) The equal-volatility benchmark here uses
the realised volatility of the same sample, a mild look-ahead that favours neither side much
(ratios 0.95 to 1.02). (c) Holding the equity leg as a UCITS ETF instead of futures would keep
the 3-year time test on that leg and shrink the tax drag to the overlay; `benchmark.py` cannot
model a split account, so the tax result here is pessimistic for that design (Inbox).
(d) The bond series is a constant-maturity yield proxy built from monthly averages, not a
traded total return; it understates intra-month moves.

**Deviations from the pre-registration.** The stop/restart was applied to the account's own
equity as registered; the equal-risk benchmark was not itself stopped (registered as "buy and
hold"). L4 was registered with a garbled note ("factor ÷ 3.84 ... i.e. 2x total notional"); it was
run as 1x equity + TSMOM at 1x notional, as the text intends. A deflated Sharpe on the active
return was added (the registered PSR against equity's Sharpe is also reported). The search for
live 90/60 and risk-parity fund records failed (sites blocked), so evidence (c) of the
refutation list could not be checked.

**Prior versus result.** Hypothesis 1 confirmed (levered stock/bond mixes do not beat equities
at equal volatility after 2010, and 2022 was severe). 2 confirmed. 3 partly refuted in the
target's disfavour: equity plus trend beat in the hold-out before tax (+0.9 to +1.4), more than
the expected "tie or trail". 4 confirmed via the grid. 5 partly refuted: L4b hit the stop less
often than buy and hold (13.8 % vs 66.7 % of 5-year windows in the hold-out), because trend
gains offset equity falls.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 AFP Table 2 RP row 7.99 % / 15.08 / 0.53 | [6] re-downloaded, string search | `RP 7.99* 4.78 5.50* 4.30 15.08 0.53` found | none |
| #2 LIBOR row and "implicit cost that is lower than LIBOR" | [6] re-downloaded | row found; sentence found across a two-column line break | none |
| #3 ABG "levered to match market volatility underperforms ..." | [7] re-fetched | found verbatim | none |
| #7 L4b hold-out row | `data/out_spread0.003_cashpen0.txt` | matches | none |
| Confidence caps | 4.3 | own rows low; peer-reviewed full text medium (single study each); abstracts medium; IBKR primary high (fact of record) | none |

Extra counter-evidence search ("trend following overlay ... after 2010 ... disappointing"):
returned industry commentary only (Cambridge Associates: managed futures "subpar results since
early 2009"; an adviser blog finding a stock/managed-futures blend less attractive after 2010).
Not admissible as evidence, but consistent with the own result that the overlay's post-2010
edge is small; no change.

## Implications for EvilTrade

- **D1:** unchanged in direction ("no active bot beats buy and hold for this user", medium),
  with one qualification for the review: the only design that came close is **equity plus a
  levered trend overlay** at about equal risk, which beat buy and hold before tax in both
  samples under base costs but not after the user's tax, stop and contract granularity. It is
  a lead for at most one more pre-registered test, not a reason to build.
- **D3 / D6:** levered stock/bond mixes and levered trend alone can be dropped. If the user
  ever approves more than 1x, only the overlay design is worth testing, with the equity leg in a
  UCITS ETF (time test) and the overlay in micro futures, and with idle cash in a money-market
  ETF (today's 12:00 run).
- **Q-127:** answered for the tested families; at 2x buy and hold itself hits the stop in about
  97 % of 5-year windows (reviewed run 20261216T1800), so plain leverage of the index is out.
- **Questions for the user:** None now. If the granular overlay test (Inbox 1) passes, the user
  would be asked whether leverage up to 3x gross notional is acceptable for that design.

## Open questions

Appended to the Inbox of `open-questions.md`:

1. Granular equity-plus-trend overlay at the user's sizes: equity 1x in a UCITS ETF plus a
   trend overlay of 4 to 8 micro futures (equity indices, gold, crude, 10-year rates, EUR/USD)
   at 1x to 2x notional, pre-registered on free data (2010 onward as hold-out); does it keep the
   +0.9 to +1.4 points a year that the 58-market factor showed, after costs, Czech tax on the
   overlay only, the 20 % stop and the IBKR cash rule? (D1, D3, D6; P1, the only open lead
   that could flip D1)
2. Split-account tax model: extend `benchmark.py` (or a run-level script) to tax an ETF leg
   with the 3-year time test and a futures overlay yearly, so overlay designs are not judged by
   the all-futures tax model. (D1, BENCHMARK; P2)
3. Implied financing spread of Eurex and CME micro equity-index futures over €STR / SOFR,
   measured from primary prices: the overlay's edge changes sign between 0 % and 0.6 % a year.
   (D1, D4; P3)

## Sources

1. Own calculation: `data/leverage_equal_risk.py` (inputs via `data/fetch_inputs.sh`, sha256 in `data/inputs.sha256`), outputs `data/out_*.txt`; `tools/benchmark.py` outputs `data/grid.txt`, `data/projection.txt`; harness `psr`, `dsr`. 2026-12-17.
2. Kenneth R. French Data Library, F-F Research Data Factors (monthly, CRSP 202610), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, downloaded 2026-12-17, full data.
3. Kenneth R. French Data Library, Developed 3 Factors (monthly), same library, downloaded 2026-12-17, full data.
4. Federal Reserve Bank of St. Louis, FRED series GS10, https://fred.stlouisfed.org/series/GS10 (CSV endpoint in `fetch_inputs.sh`), downloaded 2026-12-17, full data.
5. AQR Capital Management, "Time Series Momentum: Factors, Monthly", https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx, downloaded 2026-12-17, full data (provider's data set).
6. Asness, C. S., Frazzini, A. and Pedersen, L. H., "Leverage Aversion and Risk Parity", Financial Analysts Journal 68(1) (2012) 47-59, https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/Leverage-Aversion-and-Risk-Parity.pdf (authors' firm copy of the published article), accessed 2026-12-17, full text.
7. Anderson, R. M., Bianchi, S. W. and Goldberg, L. R., "Will My Risk Parity Strategy Outperform?", Financial Analysts Journal 68(6) (2012) 75-93, https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93, accessed 2026-12-17, abstract only.
8. Hurst, B., Ooi, Y. H. and Pedersen, L. H., "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management (Fall 2017), https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf, accessed 2026-12-17, full text (exhibit tables are images; only text and notes quoted).
9. Novy-Marx, R. and Velikov, M., "Betting against betting against beta", Journal of Financial Economics 143(1) (2022) 80-106, https://econpapers.repec.org/RePEc:eee:jfinec:v:143:y:2022:i:1:p:80-106, accessed 2026-12-17, abstract only.
10. Interactive Brokers Ireland, "Interest Rates", https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, rates as of 11 Dec 2026, accessed 2026-12-17, official page.
11. Unreviewed run used for the restart rule: [20261217T0300_Restart-Rule-After-DD-Stop](../20261217T0300_Restart-Rule-After-DD-Stop/README.md) (R2c), marked "(unreviewed)"; it does not raise any confidence here.
12. Reviewed runs: [20261216T0900_DA-Self-Run-Futures-Trend-Bot](../20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md) (TSMOM notional 3.84x, contract granularity, Winton), [20261216T1800_Account-Size-Returns-And-DD-Stop](../20261216T1800_Account-Size-Returns-And-DD-Stop/README.md) (stop hit rates at 2x, IBKR cash), [20261215T1800_CZ-Tax-Active-Instruments](../20261215T1800_CZ-Tax-Active-Instruments/README.md) (futures tax), [20261216T0300_Short-Horizon-Edges-At-500k-1M](../20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md).

Leads not accessed: WisdomTree U.S. / Global Efficient Core (90/60) official performance pages (Cloudflare block; fetch tool refused); RPAR risk parity ETF N-CSR on SEC EDGAR (needs a declared automated user agent with contact details); CME "Quantifying and hedging equity financing risk" (2025) and the Berkeley CDAR "implied futures financing rate" paper (blocked or unreachable); NBER w26773 on the equity futures basis (HTML instead of PDF); Anderson, Bianchi and Goldberg full text (CDAR unreachable); Cheng and Madhavan (2009) on leveraged ETFs (JOIM login); Babu et al., "You can't always trend when you want" (no primary copy found).
