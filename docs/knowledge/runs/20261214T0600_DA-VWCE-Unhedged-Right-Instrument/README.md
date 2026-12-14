# Devil's advocate: is unhedged VWCE at Trading 212 really the right instrument (D2)?

- Run: 20261214T0600_DA-VWCE-Unhedged-Right-Instrument
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-045   Decisions: D2, D4 (also BENCHMARK.md benchmark fund)
- Research question: Is unhedged VWCE (Xetra, EUR, via Trading 212) really the best instrument for this user, or does a cheaper or structurally better all-world UCITS ETF (Amundi Prime All Country World, SPDR ACWI IMI, iShares MSCI ACWI, Xtrackers MSCI AC World, a CZK-listed option) beat it net of TER, tracking difference, spread and tax?
- Devil's advocate: yes (target: D2 "unhedged VWCE at Trading 212 is the right instrument"; positive lean)
- Plan: today's plan row for 06:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **D2 survives in substance, with a cosmetic amendment.**
  (1) Among all-world UCITS ETFs, the differences that matter for this user are
  0.05 to 0.15 points a year (TER minus tracking difference plus spread), i.e. about 25 to
  150 CZK a year at 50 000 to 100 000 CZK, an order of magnitude smaller than the risk choices
  of D1. (2) VWCE's realised tracking difference is about zero (OCF 0.14 %), so a 0.07 % TER
  fund (Amundi Prime All Country World) is cheaper on paper but likely saves less than
  0.1 point net, has a shorter record and smaller size, and may have a wider Xetra spread.
  SPDR ACWI IMI (0.17 %) adds small caps; iShares MSCI ACWI (SSAC, 0.20 %) and Xtrackers
  MSCI AC World (0.17 % to 0.19 %?) are not cheaper. (3) Accumulating beats distributing for a
  Czech holder (no taxable dividend each year, simpler records). (4) No CZK-listed all-world
  ETF at the Prague Stock Exchange is cheaper or more liquid; the CZK-hedged KBC product was
  already rejected by run 20261213T1500. (5) Unhedged stays right: the koruna weakened in
  2022 when equities fell (expected).
  Expected verdict: VWCE remains a sound choice; Amundi Prime All Country World (or similar)
  is an acceptable equal alternative if Trading 212 lists it and its spread is comparable;
  the choice changes nothing in D1 to D7.
- Why this prior: run 20261210T1500 found VWCE's tracking difference about 0 over 1, 3 and
  5 years; run 20261211T1500 found VWCE's Xetra spread about 1 to 2 bps per side; run
  20261213T1500 found the Amundi fund at 0.07 % plus 0.05 % transaction costs and that
  hedging adds risk for a CZK investor. Fund-cost literature: TER is not the only determinant
  of tracking difference (securities lending, withholding-tax optimisation).
- What would refute or change it: (a) a fund with realised tracking difference at least
  0.15 points a year better than VWCE over 3 or more years, available at Trading 212, with
  Xetra spread no wider than about 5 bps per side; (b) evidence that VWCE's index (FTSE
  All-World, large and mid caps) is structurally worse than an IMI index (small caps), e.g. a
  persistent return gap; (c) a VWCE-specific risk (closure, merger, domicile change, tax
  status, securities lending exposure, a share-class issue) that a competitor avoids;
  (d) a Czech tax reason that favours another domicile or a distributing class; (e) a CZK
  instrument that removes the 0.15 % FX conversion at comparable cost; (f) the 2022 or other
  recent episode showing CZK strengthening while equities fell, which weakens the
  unhedged argument; (g) VWCE not purchasable as a fraction or via AutoInvest at Trading 212.
- Search plan:
  - Primary facts: official KIDs, factsheets and product pages of Vanguard (VWCE), Amundi
    (Prime All Country World, IE0003XJA0J9 / Xetra listing), SPDR (ACWI IMI, IE00B3YLTY66),
    iShares (MSCI ACWI, IE00B6R52259), Xtrackers (MSCI AC World, IE000F3YVY67?, or
    IE00BGHQ0G80); annual reports for securities lending and tracking difference; index
    factsheets (FTSE All-World, Solactive GBS GM L&M, MSCI ACWI IMI) for coverage.
  - Spread: Deutsche Börse ETF & ETP monthly statistics (Xetra Liquidity Measure per ETF).
  - Availability: Trading 212 instrument pages or help centre (if reachable); otherwise
    mark as unverified.
  - Tax: ZDP s. 4(1)(t),(u), s. 8 (dividends), s. 38f (foreign tax credit) only as far as
    accumulating vs distributing matters; prior runs already read these.
  - Literature: peer-reviewed work on ETF tracking difference / costs, small-cap inclusion
    (IMI vs standard), currency hedging for small open economies.
  - CZK option: Prague Stock Exchange ETF list, CZK-denominated funds.
  - Searches for the opposite answer: "VWCE tracking difference worse than", "Amundi Prime
    All Country World tracking difference", "SPDR ACWI IMI outperformance small caps",
    "koruna appreciated 2022 equity decline", "Vanguard FTSE All-World securities lending
    risk", "best all world ETF Europe cheaper than VWCE".
