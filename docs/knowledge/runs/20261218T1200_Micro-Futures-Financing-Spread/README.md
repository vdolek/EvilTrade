# Financing spread of micro equity-index futures over €STR / SOFR

- Run: 20261218T1200_Micro-Futures-Financing-Spread
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-149   Decisions: D1, D4
- Research question: What implied financing spread over €STR / SOFR do Eurex micro EURO STOXX 50 / DAX and CME micro S&P 500 futures carry (from primary settlement prices, index levels, dividend expectations and rates, plus published studies of equity-futures basis), and does it put the overlay's net edge above or below zero?
- Devil's advocate: no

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
