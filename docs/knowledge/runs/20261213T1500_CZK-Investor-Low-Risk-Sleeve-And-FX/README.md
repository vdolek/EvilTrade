# Low-risk sleeve and currency choice for a CZK investor

- Run: 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-030, Q-045   Decisions: D2, D1
- Research question: For a CZK-based investor at Trading 212, which instruments can hold the low-risk part of a static or partial mix (CZK money-market or short bond UCITS, EUR money-market, cash interest), and does currency hedging (CZK- or EUR-hedged world ETF) lower risk at an acceptable cost compared with unhedged VWCE?
- Devil's advocate: no
- Plan: today's plan row for 15:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. **Low-risk sleeve.** No CZK-denominated money-market or short CZK government bond UCITS
     ETF is listed at Trading 212 (CZK funds exist only as Czech mutual funds sold by local
     banks and asset managers, not via Trading 212). The realistic CZK option inside the
     existing account is Trading 212's interest on uninvested CZK cash (taxable capital income
     under s. 8, no 100 000 CZK or 3-year exemption, rate roughly the CNB rate minus a margin).
     EUR money-market or overnight-rate ETFs (for example Xtrackers EUR Overnight Rate Swap,
     Amundi EUR Overnight Return, iShares EUR Ultrashort Bond) are available, cheap (TER about
     0.10 % to 0.15 %), count as securities for the exemptions, but carry EUR/CZK risk, which
     is small (EUR/CZK volatility about 3 % to 5 % a year) but not zero. Outside Trading 212
     a Czech bank savings account or a CZK money-market mutual fund is available at similar
     yield with higher fees or no exemption. Expected best answer: CZK cash interest at
     Trading 212 for the 1 000 to 5 000 CZK test (simplest), an EUR money-market ETF or CZK cash
     for the scaled account, with a 0.1 to 0.3 point yearly cost difference between them.
  2. **Currency hedging.** Hedging does **not** lower risk in a useful way for a CZK investor.
     The koruna tends to weaken in global equity crashes (2008 to 2009, 2020, 2022), so the
     unhedged world ETF's CZK drawdown is softened by the currency; a CZK-hedged fund would
     have deeper drawdowns in crashes, while lowering volatility only modestly in calm years.
     Peer-reviewed work (Campbell, Serfaty-de Medeiros and Viceira 2010) finds that the US
     dollar and euro are negatively correlated with world equities, so risk-minimising
     investors should hold them rather than hedge them. CZK-hedged world ETFs are rare or not
     listed at Trading 212; EUR-hedged world ETFs exist (TER about 0.30 % to 0.55 %) but hedge
     the USD into EUR, not into CZK, so they leave EUR/CZK risk. Hedging cost is roughly the
     interest differential plus the higher TER; it was positive or negative depending on the
     period. Expected verdict: stay unhedged (VWCE), do not use hedging as the risk tool.
  3. **Q-045.** VWCE is available at Trading 212; the cheapest all-world UCITS alternative is
     Amundi Prime All Country World (IE0003XJA0J9) with a TER below VWCE's 0.19 % / 0.22 %
     (expected about 0.07 % to 0.10 %), but a shorter history, smaller size and possibly wider
     spread; the TER saving is about 0.1 point a year, which may or may not survive spread and
     tracking difference.
- Why this prior: Czech asset managers sell CZK money-market funds as domestic mutual funds;
  I am not aware of a CZK money-market UCITS ETF on Xetra or the LSE. Trading 212 advertises
  interest on cash for several currencies. The negative correlation of the USD with equities is
  well documented, and the koruna is a small, risk-sensitive currency. Run 20261210T1500 noted
  that the koruna's appreciation cost the unhedged index about 1.3 to 2 points a year in CZK,
  which a hedged fund would have avoided, so hedging may have **raised** return over 2000 to
  2026; this is the main way the prior could be wrong on the cost side.
- What would refute or change it: (a) a CZK money-market or CZK bond UCITS ETF that is
  tradeable at Trading 212 (then the static mix can use it directly and stay inside the
  securities exemptions); (b) Trading 212 pays no interest on CZK cash or pays far below money
  market rates, or the interest is paid by a non-bank arrangement with different protection;
  (c) a CZK- or EUR-hedged world ETF available at Trading 212 whose CZK-measured volatility and
  maximum drawdown over 2000 to 2026 (or a proxy) are clearly lower than the unhedged index at
  a cost under about 0.5 point a year; (d) peer-reviewed evidence that emerging or small
  open-economy investors reduce equity risk by hedging foreign equity; (e) the Amundi fund has
  a materially worse tracking difference or spread that erases the TER saving.
- Search plan:
  - Primary facts: Trading 212 help centre and website (interest on cash, rates by currency,
    where the cash is held, qualifying money-market funds; instrument search for money-market
    and hedged ETFs), issuer KIDs and factsheets (Xtrackers, Amundi, iShares, Vanguard,
    SPDR, Invesco) for TER, currency, hedging and domicile; justETF only as a lead finder, not
    as evidence. CZK funds: Czech asset manager pages (fund KIDs) and CNB data on money-market
    rates. Tax: ZDP s. 8 (interest), s. 4(1)(t),(u) (version already read by run
    20261213T0300, re-open).
  - Data and calculation: MSCI ACWI net in USD, EUR and local currency (same MSCI service as
    run 20261212T1500), ECB EUR/CZK and EUR/USD, CZK and foreign short rates (Eurostat, ECB,
    FRED); compute CZK-measured volatility, maximum drawdown and return for unhedged,
    approximate CZK-hedged (local return plus CZK minus foreign short rate) and EUR-hedged
    variants, 2000 to 2026; correlation of CZK moves with equity returns; `benchmark.py`
    `--grid` and `--project` only if a hedged variant becomes a candidate.
  - Literature: Campbell, Serfaty-de Medeiros and Viceira (2010) "Global currency hedging";
    Schmittmann (IMF 2010) on currency hedging for different base currencies; Perold and Schulman
    (1988); work on hedging for small open economies or emerging-market investors.
  - Opposite-answer searches: "currency hedging reduces volatility foreign equity investors
    small open economy", "hedged equity lower drawdown emerging market investor", "CZK hedged
    ETF" and "Trading 212 money market fund CZK" (looking for evidence that hedging helps and
    that a CZK sleeve instrument exists).
