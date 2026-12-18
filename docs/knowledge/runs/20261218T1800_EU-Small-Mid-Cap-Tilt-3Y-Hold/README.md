# European small and mid cap tilt held over 3 years: does it beat VWCE?

- Run: 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-155   Decisions: D1, D3, D2
- Research question: Does a slow, cost-aware long-only tilt (value plus profitability, optionally
  momentum) in European small and mid caps, rebalanced rarely and held mostly over 3 years
  (tax-exempt), beat VWCE in return at 250 000 to 1 000 000 CZK after spreads, costs and Czech
  tax, judged on post-publication evidence and a pre-registered own test on free factor data?
- Devil's advocate: no
- Length: about 3 300 words of text with tables (soft limit 3 000); not split because the own test, the live ETF record and the implementation (cost and tax) analysis together decide one question.

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The tilt does **not** beat VWCE in return for this user.
Expected: in the hold-out 2010-01 to the latest month, long-only European small-cap value and
small-cap profitability portfolios (Ken French Developed Europe 2x3 sorts, value-weighted, in USD)
trail the Developed-market total return (proxy for VWCE) by roughly **1 to 4 points a year
gross**, because the region bet (Europe against a US-heavy world index) dominates any factor
premium after 2010; measured against the European market itself the factor premium is small and
positive (about 0 to 2 points a year gross) and is roughly halved or removed by realistic
small-cap spreads and turnover. The 3-year holding needed for tax exemption weakens the signal
further. Expected D1 effect: none (no second "yes" candidate); at most a passive diversifier.

**Why this prior.** (1) Run 20261217T1100 (reviewed): published anomalies lose about half after
publication and the remaining premia sit in illiquid stocks where costs eat them; slow tilts are
the only small-investor lead. (2) Run 20261215T0600 (reviewed): the only long-only factor tilt
with a live record above the index (momentum ETF) has t = 0.57 and trailed over the last 5
years. (3) Run 20261213T0600 (reviewed): regional rotation lost to MSCI ACWI after 2009 (median
−3.9 points a year), i.e. non-US equity lagged strongly. (4) General knowledge, to be verified:
the value premium was weak or negative in 2010–2020 in most regions.

**What would refute or change it.**
- The tilt **beats VWCE** if all of: (a) the hold-out (2010-01 onward) gross CAGR of the primary
  variant V3 exceeds the Developed-market CAGR by more than the implementation drag computed in
  this run (costs plus tax drag; expected about 0.5 to 1.5 points a year); (b) the in-sample
  (1990-07 to 2009-12) difference is also positive; (c) the result is not driven by one sub-period
  (positive in at least half of rolling 5-year windows of the hold-out).
- "Partial": beats the European market net of costs but not the Developed market (then it is a
  regional diversifier, not a return edge against VWCE).
- Literature that would move me: peer-reviewed post-publication evidence that European small-cap
  value / profitability premia are large (above 3 points a year) and survive realistic costs for
  long-only portfolios, or a live UCITS small-cap value ETF that beat MSCI World / ACWI after fees
  since launch.

**Own test, fixed now (PROTOCOL 4.7).**
- Data: Ken French Data Library, free, monthly, USD, July 1990 onward: `Europe_6_Portfolios_ME_BE-ME`,
  `Europe_6_Portfolios_ME_OP`, `Europe_6_Portfolios_ME_Prior_12_2`, `Europe_3_Factors` (market),
  `Developed_3_Factors` (VWCE proxy: Mkt-RF + RF). Downloaded by a script; raw files not committed
  (only checksums and derived results).
- Variants (value-weighted portfolios of the "Small" half; in French's international sorts "Small"
  is roughly the bottom 10 % of a region's market capitalisation, i.e. small and lower mid caps):
  - V1 small value: `SMALL HiBM`.
  - V2 small robust profitability: `SMALL HiOP`.
  - V3 (primary) 50/50 V1 and V2, rebalanced each July.
  - V4 (secondary) small winners: `SMALL HiPRIOR` (momentum; monthly reformation, so it cannot be
    held 3 years; reported for completeness).
- Comparisons: each variant against (i) the Developed market total return (VWCE proxy) and
  (ii) the European market total return. Monthly, compounded; CAGR, volatility, maximum drawdown,
  Sharpe; difference in CAGR with a t-statistic of the monthly difference; rolling 5-year windows.
- Split: in-sample 1990-07 to 2009-12, hold-out 2010-01 to the latest month. No parameter is
  tuned; the variants are fixed above. All four logged in `trials.md`; deflated Sharpe ratio with
  the register's trial count.
- Currency: all series in USD; the CAGR difference is the same for a CZK investor because both
  legs are converted at the same rate (ratio of growth factors is currency-invariant).
- Implementation drag, computed separately: annual reformation turnover (from the literature,
  e.g. Novy-Marx and Velikov) times round-trip cost for European small and mid caps at IBKR
  (commission from the official price list, spread from published evidence); tax: realised gains
  within 3 years at 15 % (no 100 000 CZK exemption, U-14) versus a 3-year holding rule with an
  assumed signal-decay haircut, stated as an assumption.
- Success criterion: as in "What would refute or change it" (a) to (c).

**Search plan.**
- Peer-reviewed: Fama and French (2012, JFE) international size/value/momentum; Fama and French
  (2017, JFE) international five-factor; Jacobs and Müller (2020, JFE) anomalies across the globe
  after publication; McLean and Pontiff (2016, JF); Novy-Marx and Velikov (2016, RFS) trading
  costs; Asness et al. (2018, JFE) "Size matters, if you control your junk"; Jensen, Kelly and
  Pedersen (2023, JF) global replication; long-horizon / holding-period decay of value signals.
- Live record: SPDR MSCI Europe Small Cap Value Weighted UCITS ETF (and any other European or
  global small-cap value UCITS ETF) factsheet against MSCI Europe Small Cap / MSCI World.
- Costs: IBKR Ireland European stock commissions (official page); published bid-ask spreads of
  European small and mid caps (ESMA, exchange statistics, academic).
- Tax: Income Tax Act § 4(1)(w) time test (zakonyprolidi.cz), already covered by earlier runs.
- **Opposite answer:** searches for "European small cap value premium outperformance since 2010",
  "size premium Europe recent", "small cap value beats market after costs out of sample", to find
  the strongest evidence that the tilt works.

## TL;DR

A slow European small and mid cap tilt does **not** beat VWCE for this user. In the pre-registered
own test on free Ken French data, the primary variant (50/50 small-cap value and small-cap
profitability, held a year, value-weighted, before any cost) earned 9.29 % a year from 2010-01 to
2026-10 against 10.79 % for the Developed-market proxy of VWCE, and was ahead in only 37 of 143
rolling 5-year windows; the factor premium is real against the *European* market (+1.81 points a
year, t = 1.30), but the region bet against a US-heavy world index was larger. The only live
product, the SPDR MSCI Europe Small Cap Value Weighted UCITS ETF, earned about 7.9 % a year in USD
in 2016 to 2025 against about 12.0 % for developed markets. The secondary momentum variant (small
winners, monthly reformation) was ahead on paper (+3.7 points, t = 1.77, deflated Sharpe ratio
0.36), but it cannot be held 3 years, so it is taxed yearly and pays small-cap spreads 2 to 4
times a year; its break-even is 9.6 % to 11.1 % gross against 7 %, which only the unhaircut
hold-out clears. Q-155 closes "no"; momentum stays a low-confidence lead, not a D1 candidate.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | In French's international sorts "small" means the bottom 10 % of a region's June market cap (small and lower mid caps), returns in USD with dividends; portfolios are value-weighted and reformed each June (momentum: each month). | [2] | "Construction", six portfolios developed and momentum developed | primary | high |
| 2 | Own test, hold-out 2010-01 to 2026-10 (202 months): V3 (50/50 small value and small robust profitability) 9.29 % a year, vol 18.6 %, max drawdown −35.0 %; Developed market 10.79 %, vol 14.5 %, −25.5 %. Difference −1.36 points a year (log), t = −0.63; ahead in 37 of 143 rolling 5-year windows; 2017 to 2026 −2.37 points, 2 of 59 windows. In-sample (1990-11 to 2009-12) +4.60 points (t = 1.92). Before any cost or tax. | [1], data/tilt_test.txt | "Hold-out 2010-01.." and sub-period blocks | own | low |
| 3 | Against the European market the same V3 earned +1.81 points a year in the hold-out (t = 1.30, 109 of 143 windows) and +3.33 in-sample; V1 (small value alone) only +0.85 in the hold-out and trailed the Developed market by 2.32 points (30 of 143 windows). The European market itself trailed the Developed market by about 3.5 points a year (7.33 % vs 10.79 %). | [1], data/tilt_test.txt | as #2 | own | low |
| 4 | Small winners (V4, momentum, reformed monthly): hold-out 15.00 % a year against 10.79 %, +3.73 points (t = 1.77, 125 of 143 windows); 2017 to 2026 +1.87 (t = 0.66). Deflated Sharpe ratio of the hold-out active return 0.36 with 50 trials (register plus this run). Gross paper portfolio, no costs. | [1], data/tilt_test.txt, data/dsr_and_live.txt | hold-out blocks; DSR table | own | low |
| 5 | SPDR MSCI Europe Small Cap Value Weighted UCITS ETF (TER 0.30 %, EUR): calendar net returns 2016 to 2025 "4.0 13.0 -18.2 26.9 -3.5 28.3 -14.3 16.2 5.2 25.3" %; 10-year net 8.87 % a year to 30 Sep 2026 (index 8.91 %). | [5], [6] | PRIIPs past-performance chart; factsheet "Annualised Returns" | primary | high |
| 6 | Converted to USD with year-end EUR/USD, the ETF compounded 7.92 % a year in 2016 to 2025 against 11.98 % for the French Developed market and 8.88 % for the French European market. | [5], [10], [1], data/dsr_and_live.txt | own conversion | own (on primary inputs) | low |
| 7 | 1991 to 2010 in Europe: value premium among small stocks 0.69 % a month (t = 3.81), momentum among small stocks 1.34 % a month (t = 5.29), both long-short and larger than among big stocks; "no size premium in any region". | [7] | Table 1, Europe; p. 460 | peer-reviewed (third-party copy) | medium |
| 8 | Across 241 anomalies in 39 markets, the US is "the only country with a reliable post-publication decline in long/short returns" (US decline 62 % / 66 %); international anomalies did not decay after publication. | [3] | Abstract; introduction p. 2 | peer-reviewed (accepted manuscript) | medium |
| 9 | Annually rebalanced value and profitability strategies have about 2 % to 3 % monthly turnover and cost 0.03 % to 0.05 % a month (US, long-short); momentum turns over 34.5 % a month and costs 0.65 % a month, about half its 1.33 % gross spread. | [4] | Table 3, Panels A and B; p. 18 | peer-reviewed (author version) | medium |
| 10 | Institutional market impact averages 21.27 bps per trade in small caps against 11.21 bps in large caps (1998 to 2011, 19 developed markets); the momentum factor's trading costs are about 3.51 % a year. | [9] | p. 15 (Table II); p. 24 (Table VI) | working-paper | low |
| 11 | IBKR Ireland charges 0.05 % of trade value (Tiered, minimum EUR 1.25, maximum EUR 29) on German, French and UK shares, plus exchange and clearing fees; UK purchases pay 0.5 % stamp duty reserve tax. | [8], [12] | Germany / France / UK tables; GOV.UK Overview | primary | high |
| 12 | A gain on a security is exempt once the holding period exceeds 3 years (ITA § 4(1)(u), version valid 1 Aug to 31 Dec 2026). | [11] | § 4(1)(u) | primary | high |
| 13 | With 0.25 % half-spread, 0.125 % fees per side (0.05 % commission plus a 30 % UK weight × 0.5 % stamp duty spread over both sides) and yearly tax with no exemption, a momentum book turned over 2 or 4 times a year needs 9.55 % or 11.05 % gross a year (10.08 % / 11.58 % at 20 % volatility) to tie with VWCE's 7 % over 3 years; a 3-year-hold value book needs 7.10 %. | `tools/benchmark.py`, data/grid_v4.txt, data/grid_v3.txt | 7 % scenario, 3 years | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the test measured, and deviations

The pre-registered design ran as written, with two deviations. (1) The common sample starts in
**1990-11**, not 1990-07, because the momentum file starts then; the in-sample period is
1990-11 to 2009-12. (2) The deflated Sharpe ratio needs the variance of trial Sharpe ratios; I used
the variance of this run's four variants (0.0055 monthly), a crude proxy, and the register's
honest count (46 before this run, 50 with it). Neither changes a conclusion.

The comparison is in USD, but the result holds for a CZK investor: both legs are converted at the
same rate, so the ratio of growth factors (and the sign of every difference) is unchanged. The
Developed-market return is a proxy for VWCE (FTSE All-World also holds about 10 % emerging
markets); emerging markets trailed developed ones after 2010, so real VWCE earned somewhat less
than the proxy and the true gap is somewhat smaller than measured here (not enough to change the
sign: the live ETF trailed even the European market, see #6).

### Why the tilt fails against VWCE: two separate bets

The tilt is two bets stacked: a **factor** bet (small value / profitability against the European
market) and a **region** bet (Europe against a world index that is about two thirds US). The own
test separates them. The factor bet paid in the hold-out (+1.81 points a year for V3, +2.62 for
profitability alone, +0.85 for value alone) [#3], consistent with Fama and French's 1991 to 2010
small-stock value premium in Europe [#7] and with Jacobs and Müller's finding that anomalies did
not decay after publication outside the US [#8]. But the European market trailed the Developed
market by about 3.5 points a year over the same period [#3], so the net was −1.4 points [#2]. The
in-sample period looked the other way round (+4.6 points), because Europe and value both did well
from 2000 to 2007. That reversal between periods is exactly what a pre-registered hold-out is for.

The live ETF confirms it independently of French's data and before any own cost assumption: the
only European small-cap value UCITS product with a 10-year record compounded about 7.9 % a year in
USD against about 12.0 % for developed markets (2016 to 2025) [#5, #6]. It tracked its index to
within a few hundredths of a point [#5], so the shortfall is the index, not the fund.

### Implementation for the user (if built anyway)

- **3-year holding and tax.** The time test (§ 4(1)(u)) exempts gains on shares held over 3 years
  [#12]; VWCE gets the same exemption, so the tilt gains no tax advantage over the benchmark; it
  only avoids a tax disadvantage, and only if it trades less than once every 3 years per name. A
  value or profitability portfolio held 3 years without reformation drifts towards the market;
  French's portfolios are reformed yearly, so the test's numbers are an **upper bound** for a
  3-year buy-and-hold version (signal decay not measured; no free data on 3-year holding).
- **Costs.** For annually reformed value and profitability, costs are small (about 0.03 % to 0.05 %
  a month in the US literature [#9]; 0.26 % a year in this run's model at one third of the book a
  year [#13]). They do not matter because the gross result is already negative.
- **Momentum.** V4 is the only variant ahead of the benchmark on paper [#4], but it needs monthly
  reformation: Novy-Marx and Velikov measure 34.5 % monthly turnover and costs of about half the
  gross spread for momentum [#9], Frazzini, Israel and Moskowitz about 3.5 % a year for the
  momentum factor and higher impact in small caps [#10]. A Czech private investor also pays 15 %
  on every year's gain, because nothing is held 3 years (the user cannot count on the 100 000 CZK
  exemption, U-14). The break-even is 9.6 % to 11.1 % gross against VWCE's 7 % [#13]. The hold-out
  paper excess (+4.2 points in CAGR terms) clears 2 round trips a year and barely 4; the 2017 to
  2026 excess (+2.1) clears neither. The DSR of 0.36 means the paper result is not distinguishable
  from the best of 50 tries. A retail book of 20 to 40 names would also track the paper portfolio
  (hundreds of names) with large idiosyncratic error.
- **Account size.** At 250 000 CZK and 30 names an order is about 8 300 CZK (about EUR 330), so
  IBKR's EUR 1.25 minimum is about 0.38 % per side; at 500 000 CZK it falls to the 0.05 % rate
  only from EUR 2 500 per order. 500 000 to 1 000 000 CZK is the sensible size if anything is
  built (low).

### Strategy evidence checklist (PROTOCOL 4.4)

1. **Sample:** Developed Europe (16 countries), small stocks (bottom 10 % of market cap),
   1990-11 to 2026-10, monthly, USD; live ETF 2016 to 2025 (EUR).
2. **Out-of-sample:** yes, pre-registered hold-out 2010-01 to 2026-10; no parameters tuned.
3. **Costs:** paper portfolios are gross; costs added in `benchmark.py` (0.25 % half-spread,
   0.125 % fees per side, an assumption anchored on [#9], [#10], [#11]); the ETF record is net
   of TER and transaction costs.
4. **Post-publication:** the hold-out is after Fama and French (2012) and after the profitability
   papers (2013 to 2015); international anomalies did not decay [#8], so the hold-out is a fair
   post-publication test.
5. **Independent replication:** the ETF record (different index provider and weighting) agrees
   with the own test on the sign against developed markets.
6. **Multiple testing:** 4 variants logged in `trials.md`; DSR 0.001 to 0.36.
7. **EU retail access:** single shares at IBKR Ireland need no KID; the ETF has one (UCITS). No
   leverage or shorting.
8. **Account sizes:** feasible at 250 000 to 1 000 000 CZK; below about 250 000 CZK the minimum
   commission dominates for 30 names.
9. **Net against the benchmark:** V3 trails before costs; V4 needs 9.6 % to 11.1 % gross at 7 %
   (3 years) [#13].
10. **Return over time** (data/projection.txt, volatility 18 %, 7 % benchmark scenario):
    - V3 value plus profitability, 3-year holds, gross **4.6 / 5.6 / 9.3 %** (pessimistic = the
      2017 to 2026 shortfall of 2.4 points, base = the hold-out shortfall of 1.4, optimistic =
      half of the in-sample excess); a third of the book traded a year; tax-exempt. After 10
      years 500 000 CZK becomes **762 751 / 839 084 / 1 185 015 CZK** against 966 791 CZK; share
      of paths ahead 26 % / 32 % / 56 %. At 250 000 CZK 381 375 / 419 542 / 592 507 against
      483 396; at 1 000 000 CZK 1 525 501 / 1 678 168 / about 2.37 million against 1 933 582.
    - V4 small-cap momentum, gross **7.0 / 8.5 / 10.5 %** (pessimistic = no excess, as the DSR
      allows; base = the 2017 to 2026 paper excess minus a tracking haircut; optimistic = the
      hold-out paper excess with a small haircut); 3 round trips a year; taxed yearly. After 10
      years 500 000 CZK becomes **740 568 / 836 499 / 981 773 CZK** against 966 791 CZK
      (19 % / 28 % / 42 % of paths ahead); only the optimistic case ends level with buy and hold.
    Derivation: the paper results are gross and pre-tax; haircuts reflect the hold-out sub-period
    instability, the DSR and the gap between a 30-name book and the paper portfolio.

### Counter-arguments and limitations

- **Strongest case for the tilt:** the factor premium in European small caps is real and did not
  decay after publication [#7, #8], and the own test confirms it against the European market. If
  the US-over-Europe gap of 2010 to 2026 reverses (as in 2025, when the ETF earned 42 % in USD
  against 22 % [data/dsr_and_live.txt]), the tilt can win for years. But that is a regional view,
  which buy and hold of VWCE already holds at market weight; a long-horizon investor can buy it
  cheaply through ZPRX without a bot.
- **Data limits:** French's international data starts in 1990 (36 years, one region cycle);
  value-weighted "small" includes lower mid caps; profitability is "robust operating profitability",
  not the exact Novy-Marx measure; no data on 3-year holding decay.
- **Cost evidence is US or institutional;** a measured spread for EUR 1 000 to 5 000 orders in
  European small caps was not found (Q below).
- **Prior confirmed:** the pre-registered expectation (V3 1 to 4 points behind gross; factor
  premium 0 to 2 points against Europe) matched (−1.4 and +1.8). New: the momentum variant is
  stronger than expected on paper, but its implementation drag and yearly tax absorb most of it.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #5 ETF calendar returns | PRIIPs file re-downloaded, pdftotext | identical rows (fund and benchmark) | none |
| #2/#4 own test inputs | French momentum CSV re-downloaded | SHA-256 identical to data/inputs.sha256 | none |
| #8 Jacobs and Müller wording | PDF re-downloaded, line 17 | "the United States is the only country with" confirmed | none |
| #7 Fama and French Table 1 | copy re-downloaded | 1.34 / 5.29 and 0.69 / 3.81 confirmed | none |

Extra counter-evidence search: "European small cap momentum factor returns 2015 2025 decline
crowding evidence" found only US crowding research and a preprint, nothing on European small-cap
momentum (search log #17). Confidence caps: own calculations low; [3], [4] peer-reviewed alone
medium; [7] third-party copy medium; [9] working paper low; primary facts high. All within 4.3.

## Implications for EvilTrade

- **D1:** unchanged, "no active bot beats buy and hold for this user". Q-155 closes with "no"
  (low / medium): the slow European small/mid-cap tilt was the second slow lead of run
  20261217T1100 and it trails VWCE in the hold-out and in the live ETF record. The factor premium
  exists but is smaller than the region gap, and the tilt brings no tax advantage because VWCE also
  passes the 3-year test.
- **D3:** a monthly small-cap momentum book is the only variant ahead on paper; it is a swing-
  frequency stock bot with yearly tax and small-cap spreads. It does not meet the bar (DSR 0.36,
  break-even 9.6 % to 11.1 %); it is worth one more check only with measured spreads.
- **D2:** if the user wants European small-cap value exposure as a deliberate regional view, the
  UCITS ETF (TER 0.30 %, tracks to about 0.04 points) is cheaper than a self-built 30-name book
  and needs no bot; it is a diversifier with a 10-year record behind world equities, not a return
  edge.
- Benchmark comparison: [#13] and data/projection.txt; accounts 250 000 / 500 000 / 1 000 000 CZK.
- Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:

- 2026-12-18 | 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold | Strategies | D1, D3 | P3 | Does a
  long-only European small-cap momentum book of 20 to 40 names (monthly or quarterly, buy/hold
  spread) beat VWCE after measured spreads (Xetra / LSE order-book statistics for EUR 2 000 to
  10 000 orders) and yearly Czech tax? Paper hold-out +3.7 points, DSR 0.36, break-even 9.6 % to
  11.1 % gross.
- 2026-12-18 | 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold | Backtesting and data | D6 | P3 |
  Free source of measured quoted spreads for European small and mid caps by size band (Euronext
  market-quality reports, Deutsche Börse Xetra Liquidity Measure for SDAX names, ESMA statistics),
  to replace the 0.25 % half-spread assumption used for single-stock designs.

## Sources

1. Kenneth R. French Data Library, Europe 6 portfolios (ME × BE/ME, ME × OP, ME × Prior 12-2),
   Europe and Developed 3 factors, monthly CSV (Bloomberg 202610 database),
   https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-18,
   official page (data).
2. Kenneth R. French, Description of six portfolios (developed) and of momentum portfolios
   (developed), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios_developed.html,
   .../six_portfolios_momentum_developed.html, accessed 2026-12-18, official page.
3. Jacobs, H., Müller, S. (2020), Anomalies across the globe: Once public, no longer existent?,
   Journal of Financial Economics 135(1), 213-230; accepted version Oct 2018,
   https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/seminars/papers-fin-acc-res-seminars/17s/jacobs.pdf,
   accessed 2026-12-18, full text (author's accepted manuscript).
4. Novy-Marx, R., Velikov, M. (2016), A Taxonomy of Anomalies and Their Trading Costs, Review of
   Financial Studies 29(1), 104-147; author version Aug 2015,
   https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf, accessed 2026-12-18, full text.
5. State Street Global Advisors, PRIIPs past performance, SPDR MSCI Europe Small Cap Value Weighted
   UCITS ETF (IE00BSPLC298), 19 Feb 2026,
   https://www.ssga.com/library-content/products/fund-docs/etfs/emea/kid-supplement/PRIIPS%20Performance%20file_IE00BSPLC298.pdf,
   accessed 2026-12-18, official page.
6. State Street Global Advisors, Fact sheet, same fund, data 30 Sep 2026,
   https://www.ssga.com/library-content/products/factsheets/etfs/emea/israel/factsheet-is-en_gb-zprx-gy.pdf,
   accessed 2026-12-18, official page.
7. Fama, E.F., French, K.R. (2012), Size, value, and momentum in international stock returns,
   Journal of Financial Economics 105(3), 457-472, https://doi.org/10.1016/j.jfineco.2012.05.011;
   read as third-party copy https://www.johnhcochrane.com/s/Fama_French_size_value_momentum_JFE.pdf
   (publisher layout and footer), accessed 2026-12-18, third-party copy.
8. Interactive Brokers Ireland, Commissions: stocks, ETFs and warrants, Europe,
   https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, accessed 2026-12-18,
   official page.
9. Frazzini, A., Israel, R., Moskowitz, T.J. (2012), Trading Costs of Asset Pricing Anomalies,
   draft 5 Dec 2012, https://conference.nber.org/conf_papers/f68262/f68262.pdf, accessed
   2026-12-18, full text (working paper).
10. Federal Reserve Bank of St. Louis, FRED series DEXUSEU,
    https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU, accessed 2026-12-18, official page (data).
11. Zákon č. 586/1992 Sb., o daních z příjmů, § 4(1)(u), version 01.08.2026 to 31.12.2026,
    https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-18, official page (consolidated text).
12. GOV.UK, Tax when you buy shares, https://www.gov.uk/tax-buy-shares, accessed 2026-12-18,
    official page.

Leads not accessed: Bašić, Lohre, Martín-Utrera, Nolte, Nolte (2023), cost-optimised factor
portfolios, https://eprints.lancs.ac.uk/210994/3/BasicLohreMartinUtreraNolteNolte2023.pdf
(connection reset twice); Frazzini, Israel, Moskowitz (2018) "Trading Costs", SSRN 3229719 (not
opened); Euronext market-quality reports (older than 12 months); Asness et al. (2018) "Size matters,
if you control your junk" (not searched in time); Ken French Europe-specific description pages
(guessed URLs 404).
