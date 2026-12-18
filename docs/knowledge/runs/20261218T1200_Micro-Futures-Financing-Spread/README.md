# Financing spread of micro equity-index futures over €STR / SOFR

- Run: 20261218T1200_Micro-Futures-Financing-Spread
- Status: complete
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-149   Decisions: D1, D4
- Research question: What implied financing spread over €STR / SOFR do Eurex micro EURO STOXX 50 / DAX and CME micro S&P 500 futures carry (from primary settlement prices, index levels, dividend expectations and rates, plus published studies of equity-futures basis), and does it put the overlay's net edge above or below zero?
- Devil's advocate: no
- Length: about 2 900 words of text without the pre-registration and the source list, at the upper limit because the European and US measurements share one cost model and one conclusion for the overlay.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. A long equity-index future embeds financing at roughly the risk-free overnight rate plus a
     positive spread that varies over time. Expected levels for the front (quarterly) contract in
     2023 to 2026: **S&P 500 (ES/MES) about +0.3 to +0.7 % a year over SOFR**, with spikes above
     1 % around year-ends and in the longer-dated contracts; **EURO STOXX 50 and DAX about
     +0.1 to +0.5 % a year over €STR**, lower than the US. Micro contracts are priced at the same
     level as the standard contracts (same index, arbitrage), so the spread is the same, but the
     bid/ask spread per roll is wider.
  2. Published evidence (peer-reviewed or central bank) finds that the equity-futures implied
     financing spread is positive on average, rises with demand for leverage by asset managers
     and with dealers' balance-sheet costs, and is time-varying (tens of bps typical, about
     100 bps or more in stress or at year-ends).
  3. Total return futures markets (Eurex EURO STOXX 50 TRF, CME S&P 500 TRF/AIR) quote this
     spread directly and should agree with the basis-implied level within about 0.1 to 0.2 points.
  4. Consequence for the overlay: run 20261217T0600 found the equity plus trend overlay's edge
     changes sign between 0 % and 0.6 % a year of financing spread, with 0.3 % as the base case.
     Expected: the measured spread is **close to or above the 0.3 % base case for US contracts
     and somewhat below it for Eurex**; a long-only equity-index futures leg pays it, a short leg
     receives it, and bond, FX and commodity futures carry no equity financing spread at all. Net:
     the base-case assumption is about right, the overlay edge stays near zero (no sign change in
     its favour), D1 unchanged.
- **Why this prior:** cost-of-carry pricing (exchange guides read in run 20261218T0300 #6);
  my recollection of the literature on the "equity futures basis" and "implied financing rate"
  (for example Hazelkorn, Moskowitz and Vasudevan on futures basis deviations, CME commentary on
  the rise of the S&P 500 implied financing spread since 2022), which I must now verify; and
  the run 20261217T0600 sensitivity.
- **What would refute or change it:** (a) primary-price measurements on several dates showing a
  spread at or below about 0.1 % a year for the contracts the overlay would use (the overlay's
  edge gets stronger, D1 lead stays alive) or at or above about 0.6 % (the edge goes to zero or
  negative, D1 strengthens); (b) published evidence that the spread is negative on average for
  European index futures; (c) evidence that the spread for micro contracts systematically differs
  from the standard contracts.
- **Search plan:**
  1. Primary prices: Eurex settlement prices for FESX / FSXE and FDAX / FDXS, EURO STOXX 50 and DAX
     index levels (STOXX, Deutsche Börse), Eurex EURO STOXX 50 index dividend futures (FEXD) for
     expected dividends, Eurex total return futures (TESX) "TRF spread" settlement; CME ES / MES
     settlement and S&P 500 TRF / AIR quotes, S&P 500 dividend index futures (SDA). Rates from ECB
     (€STR) and New York Fed (SOFR). Compute implied financing = (ln(F / (S − PV dividends)) / T)
     minus the term rate, on as many dates as the free data allow; code and inputs in `data/`.
  2. Literature: "equity futures basis" "implied financing rate" "futures-implied repo",
     Hazelkorn Moskowitz Vasudevan, BIS Quarterly Review on equity futures basis and leverage,
     Federal Reserve / ECB notes, CME "equity financing" papers, Eurex TRF documentation.
  3. **Opposite answer:** search for evidence that the implied financing spread is near zero or
     negative (for example "negative equity futures basis", "futures trade below fair value",
     European index futures "rich/cheap", short-dated arbitrage keeping the spread at zero), and
     for evidence that the spread does not matter for trend followers who are long and short.
  4. Feed the measured range into the run 20261217T0600 / 20261218T0300 sensitivity of the overlay
     with `benchmark.py` (`--active-small-sales-exemption 0`), and report the grid and break-even.

## TL;DR

The financing priced into equity-index futures is not a constant 0.3 % but a regime: on Eurex's
own settlement data the EURO STOXX 50 spread over €STR averaged about **0.1 % a year in
2017 to 2023** (negative in 2020 to 2022) and about **0.6 to 0.7 % a year in 2024 to 2026**
(daily front contract), with the spread locked at a quarterly roll averaging 0.8 % (#3, #4).
On 2026-12-17 the March 2027 contract settled at **53 bps** and the one-year contract at 79 bps
(#2). For the S&P 500 an industry study reports 0.3 % on average in 2021 to 2023 and a peak above
1.4 % in December 2024 (#7), and my own measurement on CME prices gives about **0.3 to 0.55 %**
for the March 2027 contract this week, identical for micro and standard contracts (#10). For the
overlay this matters less than run 20261217T0600 assumed, because only **net long equity-index
futures** pay the spread: a trend overlay on top of a full ETF position loses about 0.1 to 0.3
points a year, but a buildable split account that must hold part of its base equity as futures
loses 0.3 to 0.7 points (#13). The spread does not flip the overlay's sign by itself; it adds a
second, currently unfavourable cost to a design that already needed about +1.9 points a year of
excess return to tie with buy and hold (run 20261218T0300, unreviewed). D1 unchanged.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Eurex defines the financing in an index total return future as €STR plus the TRF spread: "This spread represents the additional rate required by the seller over €STR until expiry"; quoted as an annualised rate in bps. | [3] | p. 9 "Product Structure (2/2)"; p. 10 | primary | high |
| 2 | Daily settlement on 2026-12-17 (€STR **2.443 %**): EURO STOXX 50 TRF March 2027 **53.0** bps, June 2027 **97.0**, December 2027 **79.0**; STOXX Europe 600 TRF March 2027 **59.5**; MSCI World TRF (USD funding **4.180 %**) December 2027 **40.0**. | [2] | TRF_PARAM_COMPL_20261217.csv, columns SettlSpread, FundingRate | primary | high |
| 3 | Own, from Eurex history 2016-12 to 2026-12: EURO STOXX 50 TRF spread of the front quarterly contract (8 to 100 days left), yearly mean in bps: 2017 **30.7**, 2018 9.7, 2019 18.6, 2020 **−0.6**, 2021 −6.5, 2022 **−7.6**, 2023 22.1, 2024 **61.4**, 2025 **66.5**, 2026 **68.2**; 90th percentile up to 168 (2025). Mean 2017–2023 about 9.5, 2024–2026 about 65. | [1] | `data/trf_spreads_out.txt`, "daily front quarterly" | own (recomputes primary data) | medium |
| 4 | Own, same data: spread locked by a quarterly roller (contract at about 91 days to maturity), 41 rolls 2016–2026: mean **39.4** bps, median 35.0, range **−40.0 to 168.0**; yearly means 2024 **88.2**, 2025 **80.4**, 2026 **81.5**. One-year December contract at 365 days: 17.5 to 42.5 bps for 2017–2023 starts, 59.5 / 89.5 / 80.5 / 79.0 for 2024–2027. | [1] | `data/trf_spreads_out.txt`, "quarterly roll" and "one-year" | own (recomputes primary data) | medium |
| 5 | Own: STOXX Europe 600 TRF quarterly-roll spread 2024–2026 mean **68.8** bps (n = 10); MSCI World TRF (USD funding) only **16 to 40** bps, but on 3 roll dates and in a thinly traded contract. | [1] | `data/trf_spreads_out.txt`, TXXP and TMWO | own | low |
| 6 | Eurex's term-structure chart at end of November 2026 shows the EURO STOXX 50 TRF spread rising from about 30 bps (Dec-26) to about 80 (Dec-27) and about 113 (Dec-35). | [3] | p. 7 chart, values read from the plotted points | primary (read from chart) | medium |
| 7 | S&P 500 financing spread, estimated from futures versus fair value: "peaked at over 1.4% in December 2024, much higher than the average of 0.3% seen between 2021 and 2023". | [4] | p. 1, "Futures Pricing and Implied Financing", Figure 1 text | working-paper (industry study) | low |
| 8 | The same study attributes the elevated spread to "abnormally large demand for financing capacity exceeding constrained supply", i.e. dealer balance-sheet scarcity, not a free arbitrage. | [4] | p. 3 | working-paper (industry study) | low |
| 9 | Peer-reviewed: the futures-cash basis "comoves with dealer and investor futures positions" and "negatively predicts futures and spot returns"; persistent imbalances give "an annual premium of 5% to 6%" (to liquidity providers). | [5] | abstract | abstract (peer-reviewed) | medium |
| 10 | Own: CME March 2027 E-mini and Micro E-mini S&P 500 against the index at the same minute, 2026-12-14 to 17: daily median **32.8 to 42.5** bps over the 3-month SOFR futures rate (4.315 %), **46.3 to 56.0** over overnight SOFR (4.18 %); dividend estimate ±0.03 % of the index moves it by about ±12 bps; MES within 0.4 bps of ES. | [7], [9] | `data/es_implied_spread_out.txt` | own (vendor prices) | low |
| 11 | Own: forward spread March→June 2027 from ESM27/ESH27 calendar, 2026-12-14 to 18: about **35 to 73** bps over the March 2027 SOFR futures rate (4.615 %), depending on the dividend assumption. | [7] | own run, see Analysis | own | low |
| 12 | Peer-reviewed: rates implied from option box spreads exceed Treasury yields by a convenience yield of "about 40 basis points", larger below three months; the measured "spread" depends on which risk-free rate it is measured against. | [6] | abstract | abstract (peer-reviewed) | medium |
| 13 | Own: yearly drag = net long equity-futures notional × spread. At the 2024–2026 European level (65 bps): **0.21** points for a 5-market overlay on top of a full ETF base (0.32x net long), **0.53** for the 500 000 CZK split account of run 20261218T0300 (0.81x), **0.65** for a held 1x index future; at 2017–2023 levels (10 bps) 0.03 / 0.08 / 0.10. In run 20261217T0600's model (spread on all 2x trend notional) the hold-out edge falls 2.2 points per 1 % of spread and crosses zero at **0.92 %**. | own | `data/overlay_drag_out.txt` | own | low |
| 14 | Held index future at 1x, cash split, index 7 %, 10 years, 500 000 CZK (`benchmark.py --futures-exposure 1 --cash-model split`): **841 377** CZK at spread 0, **821 236** at 0.30 %, **798 288** at 0.65 %, **786 712** at 0.83 %, against **966 791** for buy and hold. | own | `data/held_future_spread.txt` | own | low |

## Analysis

**What the spread is.** A long index future earns the index's price change plus (implicitly) its
dividends and pays a financing rate: the overnight rate plus a spread. Eurex's total return
futures make that spread a traded, settled number (#1), so for European indices it can be read
from primary exchange data instead of being inferred from dividend guesses. The standard EURO
STOXX 50 future and its micro version price the same implied repo, because a TRF converts into a
futures price with the same basis and dealers arbitrage the two (own inference from #1 and the
TRF's design as a "listed solution for implied repo trading" [3]; not separately measured on FESX
settlement prices, which were not reachable).

**Europe.** Ten years of daily settlements (#3, #4) show two regimes. From 2017 to 2023 the front
contract's spread averaged about 0.1 % a year and was negative in 2020 to 2022, when banks were
paid to take index risk off clients' hands. From 2024 it moved to about 0.6 to 0.7 % a year, with
quarterly roll levels near 0.8 % and spikes above 1.5 % around year-end rolls. The term structure
at end of November 2026 (#6) and the 17 December settlements (#2: 53 bps for March, 79 bps for a
year) say the market expects the high regime to persist. The STOXX Europe 600 shows the same level
(#5).

**United States.** No primary settlement data were reachable (CME blocks scripts; leads below).
The industry study (#7, #8) and my own minute-matched measurement (#10, #11) agree on the order of
magnitude: about 0.3 % on average before 2024, much higher in 2024, and about 0.3 to 0.55 % for
the March 2027 contract this week. The US number is less certain than the European one, mainly
because of the dividend estimate (±12 bps) and the choice of reference rate (term SOFR versus
overnight, about 13 bps; and #12 shows "risk-free" itself is ambiguous by tens of bps). Micro and
standard contracts price identically (#10), so the micro size changes only commissions and the
bid/ask cost of each roll, which earlier runs already model.

**Why it is not free money for the other side.** A high spread means someone could buy the
stocks and sell the futures, earning the spread. That trade needs balance sheet, which banks ration
(#8), and the peer-reviewed evidence (#9) treats the basis as a price of liquidity demand that is
paid to those who supply it. For EvilTrade this cuts one way: a small retail account cannot be on
the receiving side at scale (it would need to hold the stock basket and short futures), so as a
long futures user it **pays** the premium.

**Effect on the overlay (Q-147) and on the held-future designs.** Only equity-index futures carry
this spread, only long positions pay it, and short positions receive it. Bond, FX and commodity
futures have their own carry and are outside this run. That makes the relevant number the account's
**net long equity-futures notional** (#13):
- Overlay on top of a full ETF base: trend holds two equity markets at 0.4x each and is long about
  70 % of the time (assumption), so it pays the spread on about 0.3x: 0.2 to 0.3 points a year now,
  about 0.03 in the 2017–2023 regime. Small against the overlay's uncertain edge.
- Split account as run 20261218T0300 (unreviewed) found it must be built (part of the base equity
  as futures because margin cash cannot sit in the ETF): about 0.8x net long, so 0.5 to 0.7 points a
  year now. That account already needed about +1.9 points a year of overlay excess return at
  spread 0 (run 20261218T0300 #13, unreviewed); with today's European spread the bar rises to
  roughly **+2.4 to +2.6** points (own, simple addition, low).
- Run 20261217T0600's model charged the spread on all 2x of trend notional, which overstates the
  drag; in that model the sign flips only at about 0.92 % (#13), not between 0 % and 0.6 % as the
  plan stated (the sign change there came from IBKR's cash rule, not the spread).
- Held index future instead of the ETF: at 0.65 % the 10-year result at 500 000 CZK falls from
  841 377 to 798 288 CZK against 966 791 for buy and hold (#14). In the current regime the futures
  spread alone is several times an ETF's TER (benchmark model 0.14 %); in the 2017–2023 regime
  futures were cheaper. Dividend withholding leakage of the ETF, which may partly offset this, was
  not examined.

**Benchmark grid** (`benchmark.py --grid --round-trips 4 --active-small-sales-exemption 0`,
defaults of BENCHMARK.md; `data/grid.txt`): in the 7 % scenario over 3 years the break-even gross
return of a futures-taxed active account is **8.21 %** (205.3 bps per round trip), 10 % scenario
10.01 % (250.3 bps); 0 % scenario 0.01 % (0.3 bps). The financing spread is an additional
yearly cost on the active side on top of these break-evens, in proportion to the net long
equity-futures exposure. Parameters for `--project`: `--futures-exposure 1 --cash-model split
--strategy-returns 0.07 --horizons 10 --round-trips 4 --active-small-sales-exemption 0`,
`--financing-spread` 0 / 0.003 / 0.0065 / 0.0083 (sources #3, #4), everything else default.

**Strategy checklist (4.4).** Not applicable: this run measures a cost input; it does not assess a
strategy. No rule was tested on history, so nothing was added to `trials.md`.

**Counter-arguments and limitations.**
- The high regime may end. 2017–2023 averaged near zero and was negative for three years (#3); the
  peer-reviewed view (#9) is that the basis moves with leverage demand, which is cyclical. A
  10-year model should use a range (0.1 % to 0.8 %), not today's level.
- High spreads predict low subsequent index returns (#9), so part of the cost may be offset in
  the price path. That is a market-wide effect, not something a small account can harvest.
- The European numbers are settlement spreads of TRFs. For quarterly months other than December
  liquidity is lower (open interest March 2027 about 225 000 contracts against 539 000 for
  December 2026 [3] p. 6) and settlements may partly be "theoretic (fair)" spreads [3] p. 10.
- The US measurement rests on vendor prices and an own dividend estimate (SPY's March-quarter
  distribution grown 6 %, plus SPY's expense ratio of about 0.09 % a year assumed from memory, not
  verified); with ±0.03 % of the index the result moves about ±12 bps.
- The net-long share (70 %) and the two-of-five equity markets in the overlay are assumptions.

**Deviations from the pre-registration.** The search plan's FESX/FDAX settlement prices and
dividend futures could not be read (JavaScript pages); Eurex's TRF conversion files replaced them
and are better (the spread is settled directly). DAX was not measured. CME, NBER and Berkeley
sources were blocked. Prior: point 1 **partly refuted**: Europe is *above*, not below, the US
level now (0.6 to 0.8 % against 0.3 to 0.55 %), while the long-run European mean (about 0.4 % at
rolls) is near the 0.3 % base case. Point 2 confirmed (time-varying, spikes, balance-sheet
explanation). Point 3 not tested for the US (no TRF prices reachable). Point 4 confirmed in
direction: no sign change in the overlay's favour; D1 unchanged.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 settlement spreads 2026-12-17 | [2] CSV re-read with a filter on TESX/TXXP/TMWO | matches (53.0, 97.0, 79.0, 59.5, 40.0; FundingRate 2.443 / 4.180) | none |
| #3 / #4 yearly means | [1] recomputed by `trf_spreads.py` from the zip (checksum in `data/inputs.sha256`) | matches `trf_spreads_out.txt` | added the daily-front function to the script so the table is reproducible |
| #7 D. E. Shaw 1.4 % / 0.3 % | [4] pdftotext line 80 | word for word: "The series peaked at over 1.4% in December 2024, much higher than the average of 0.3% seen between 2021 and 2023." | none |
| #1 definition | [3] raw text (non-layout pdftotext, lines 566 to 569) | matches the quote archive | none |

Extra counter-evidence search (log #21): looked for evidence of a near-zero or negative US
financing spread in 2024 to 2026; found none in allowed sources. The European data itself is the
strongest counter-evidence to "the spread is always positive" (negative 2020 to 2022, #3), and it
is reported. Confidence caps: own rows that only recompute Eurex primary data are medium; own rows
on vendor prices or with assumptions are low; abstract-only peer-reviewed rows medium; the industry
study low. All within PROTOCOL 4.3.

## Implications for EvilTrade

- **D1 (does an active bot beat buy and hold):** unchanged, slightly strengthened. The spread does
  not decide the overlay's sign on its own, but in the current regime it adds about 0.2 points
  (overlay on a full ETF base) to 0.7 points (split account, held futures) a year of cost to a
  design that was already behind.
- **D4 (venue and instruments):** holding the base equity exposure through index futures instead of
  a UCITS ETF is currently more expensive than the ETF (0.6 to 0.8 % against a TER of about
  0.14 %), on top of the tax disadvantage. Any design should keep the base equity in the ETF and use
  futures only for the overlay.
- **Tools:** `tools/benchmark.py --financing-spread` defaults to 0 (run 20261218T0300). Suggested
  for the review: use **0.0065** for EUR index futures as the current base case, with sensitivity
  0.001 (2017–2023 regime) and 0.0085 (quarterly-roll level 2024–2026), and 0.004 for US index
  futures; apply it only to net long equity-index notional.
- **For the 15:00 run (Q-147):** charge the spread on net long equity-futures exposure only, month
  by month from the signal (long pays, short receives), at 0.65 % (current) with 0.1 % and 0.85 %
  as sensitivities; for a backtest over 1990 to 2026 a period-matched level of about 0.1 to 0.4 % is
  more honest than today's.

Questions for the user: None.

## Open questions

- 2026-12-18 | 20261218T1200_Micro-Futures-Financing-Spread | Markets and products | D1, D6 | P2 | For the Q-147 overlay: what carry do long Bund / 10-year T-note futures and EUR/USD futures pay beyond repo and the rate differential (futures richness in the Treasury basis trade, cross-currency basis), measured from primary settlement data, and does it change the overlay's net edge?
- 2026-12-18 | 20261218T1200_Micro-Futures-Financing-Spread | Platforms and fees | D4 | P3 | Net yearly cost of index exposure via futures versus a UCITS ETF for a Czech holder: futures financing spread (this run) against ETF TER plus dividend withholding leakage (US 15 % at fund level) for S&P 500, EURO STOXX 50 and an all-world ETF.

## Sources

1. Eurex, "TRF Conversion Parameters History" (Equity_Index_TRF_Conversion_Parameters.csv in
   TRF_Conversion_Parameters_History.zip), from https://www.eurex.com/ex-en/data/trading-files/total-return-futures-conversion-parameters,
   file dated 2026-12-18, accessed 2026-12-18, official data file (full). Raw data not committed; checksum in `data/inputs.sha256`.
2. Eurex, TRF_PARAM_COMPL_20261217.csv, https://www.eurex.com/resource/blob/5840704/72e258c7cfb3216f2c303e975f2e9a21/data/TRF_PARAM_COMPL_20261217.csv,
   accessed 2026-12-18, official data file (full).
3. Eurex, "STOXX Total Return Futures – Listed Solution for Implied Repo Trading", November 2026,
   https://www.eurex.com/resource/blob/257552/f8dce1b280a96c7532b615fec7b0dc71/data/presentation-stoxx-total-return-futures.pdf,
   accessed 2026-12-18, full text (official).
4. D. E. Shaw & Co., "Imbalance Sheet: Supply, Demand, and S&P 500® Financing", January 2025,
   https://deshaw.com/assets/articles/DESCO_Imbalance_Sheet_20250123.pdf, accessed 2026-12-18, full text (industry study).
5. Hazelkorn, T., Moskowitz, T. and Vasudevan, K., "Beyond Basis Basics: Liquidity Demand and
   Deviations from the Law of One Price", Journal of Finance 78(1), 2023, 301–345,
   https://econpapers.repec.org/RePEc:bla:jfinan:v:78:y:2023:i:1:p:301-345 (doi 10.1111/jofi.13198), accessed 2026-12-18, abstract only.
6. van Binsbergen, J., Diamond, W. and Grotteria, M., "Risk-Free Interest Rates", Journal of
   Financial Economics 143(1), 2022, 1–29, https://econpapers.repec.org/RePEc:eee:jfinec:v:143:y:2022:i:1:p:1-29,
   accessed 2026-12-18, abstract only.
7. Yahoo Finance chart API (query1.finance.yahoo.com/v8/finance/chart): ESH27.CME, MESH27.CME,
   ESM27.CME, ^GSPC (1-minute, 2026-12-14 to 18), SPY dividends, SR3Z26.CME, SR3H27.CME; accessed
   2026-12-18, vendor data used only as input to own calculations (not committed; checksums in `data/inputs.sha256`).
8. European Central Bank, €STR, https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT, accessed 2026-12-18, official page.
9. Federal Reserve Bank of New York, SOFR, https://markets.newyorkfed.org/api/rates/secured/sofr/last/5.json, accessed 2026-12-18, official page.

Leads not accessed: CME Group, "Funding the US equity market to new heights" (2026),
"Quantifying and hedging equity financing risk" and "Naming and taming equity financing risk"
(2025) (IP block for scripts, HTTP 503 for the fetch tool); NBER w26773 full text (bot block);
Berkeley CDAR "The Implied Futures Financing Rate" (unreachable); SSGA "Back to the index futures"
(2024, HTML instead of PDF); Eurex FESX / FDAX / FEXD settlement prices (JavaScript pages).
