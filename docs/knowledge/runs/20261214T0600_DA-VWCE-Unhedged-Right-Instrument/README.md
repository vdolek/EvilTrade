# Devil's advocate: is unhedged VWCE at Trading 212 really the right instrument (D2)?

- Run: 20261214T0600_DA-VWCE-Unhedged-Right-Instrument
- Status: complete
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-045   Decisions: D2, D4 (also BENCHMARK.md benchmark fund)
- Research question: Is unhedged VWCE (Xetra, EUR, via Trading 212) really the best instrument for this user, or does a cheaper or structurally better all-world UCITS ETF (Amundi Prime All Country World, SPDR ACWI IMI, iShares MSCI ACWI, Xtrackers MSCI AC World, a CZK-listed option) beat it net of TER, tracking difference, spread and tax?
- Devil's advocate: yes (target: D2 "unhedged VWCE at Trading 212 is the right instrument"; positive lean)
- Plan: today's plan row for 06:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).
- Length: about 3 300 words of text outside tables and the source list, slightly over the soft limit, because the fund comparison, the FX episodes and the tax point all bear on one decision (D2); split, neither half could judge the target.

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

## TL;DR
The target survives: no all-world UCITS ETF found beats VWCE by enough to matter for this user.
The only cheaper broad funds, Amundi Prime All Country World (0.07 % plus 0.05 % transaction costs)
and SPDR MSCI ACWI (0.12 %), differ from VWCE (0.14 % since 28 July 2026, realised tracking
difference about 0 over 5 years at a higher fee) by about ±0.15 points a year at most, i.e. about
±1 500 to 2 400 CZK on 100 000 CZK after 10 years, which is smaller than the year-to-year noise
between the indexes themselves (0.7 points in 2025) and is partly offset by VWCE's tighter Xetra
spread (2.7 against 6.2 bps per round trip). Accumulating beats distributing for a Czech holder
(about 0.25 points a year of tax on dividends), and the Prague Stock Exchange offers no unhedged
CZK all-world ETF. The unhedged choice also stands, with one honest caveat: in the 2025 tariff shock
the koruna strengthened while equities fell, so the currency cushion is usual, not guaranteed.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | VWCE: OCF "0.14%", physical sampling ("representative sample"), total assets "$88,844" million, share class "$62,185" million, 3,574 stocks against 4,199 in the FTSE All-World. | [1] | Factsheet 31 Oct 2026, p. 1 "Key ETF facts", p. 3 "Characteristics" | primary | high |
| 2 | VWCE net of expenses against the FTSE All-World, annualised to 31 Oct 2026: 1 y "12.29%" vs "12.21%", 3 y "22.19%" vs "22.19%", 5 y "10.10%" vs "10.10%"; rolling 12-month differences −0.09 to +0.08 points. | [1] | p. 2 "Annualised performance", "Rolling 12-month performance" | primary | high (figures) |
| 3 | VWCE's OCF fell "from 0.19% to 0.14%" with effect from 28 July 2026, so the zero tracking difference of the last 5 years was earned at a fee 0.05 to 0.08 points higher than today's. | [2] | Vanguard CH insight article, paragraph 2 | primary | high (with #1) |
| 4 | Amundi Prime All Country World Acc (IE0003XJA0J9): tracks Solactive GBS Global Markets Large & Mid Cap (about 85 % of free float), direct replication, may lend securities; costs 0.07 % plus 0.05 % estimated transaction costs; class launched 05/06/2024; Xetra ticker WEBN (EUR); fund assets 7 086.82 million USD (29 May 2026). | [3], [4] | KID "What is this product?", "Composition of costs"; factsheet 31/05/2026 p. 1, p. 3 | primary | high |
| 5 | Amundi's realised tracking is good but short: Dist class (same fund) 2025 "22,79%" vs index "22,78%", since 21/02/2024 "57,16%" vs "56,80%" (+0.36 points cumulative, about +0.1 a year); the Acc factsheet prints no index row; ex-post tracking error 0.07 % (1 y). | [4], [5] | Factsheets 31/05/2026, p. 1 "Performances glissantes", "Performances calendaires", "Indicateurs de risque" | primary | high (figures), low (as a forecast: under 3 years) |
| 6 | Xetra Liquidity Measure, mean of Jan to Oct 2026 (bps per EUR 100 000 round trip): VWCE 2.74 (2.14 to 3.58), iShares MSCI ACWI 3.77, SPDR MSCI ACWI 4.81, SPDR ACWI IMI 5.94, Amundi WEBN 6.22 (4.00 to 10.21, narrowing to 4.00 in October), Invesco FTSE All-World 6.74. Xetra AuM Oct 2026: VWCE EUR 55 789.56 m, WEBN 3 392.4 m. | [6] | Monthly xlsx, sheet "Exchange Traded Funds", column "Xetra Liquidity Measure (XLM)*"; `data/xlm_2026.txt` | primary | high |
| 7 | SPDR MSCI ACWI (SPYY): TER "0.12%", fund net vs MSCI ACWI net 5 y "10.17" vs "10.10", 10 y "12.32" vs "12.39". SPDR MSCI ACWI IMI (SPYI): TER "0.17%", 8 013 constituents, 5 y "9.86" vs "9.66", 10 y "11.97" vs "12.10". | [7], [8] | Factsheets 31 Oct 2026 (performance 30 Sep 2026), "Annualised Returns" | primary | high |
| 8 | iShares MSCI ACWI (IUSQ): TER "0.20%", net assets "USD 35,015,529,027"; yearly differences to its index 2016 to 2025 between −0.7 and +0.2 points (mean about −0.07); securities lending return 0.03 %. | [9] | Product page, "Key Facts", "Calendar Year" table | primary | high |
| 9 | The indexes themselves differ more than the fees: MSCI ACWI IMI net trailed MSCI ACWI net by 0.31 points a year over 10 years (11.64 vs 11.95) and 0.36 over 5 years; in 2025 the Solactive GBS GM L&M net index returned 22.78 %, MSCI ACWI 22.34 %, MSCI ACWI IMI 22.06 %. | [10], [11], [5] | MSCI factsheets Nov 30 2026 "Index performance — net returns", "Annual performance"; Amundi Dist factsheet | primary | high (figures); the comparison is own (low) |
| 10 | Among passive funds on the same index, the expense ratio is "the major determinant" of later returns; choosing the lowest-cost ETF gained "5 basis points per year" over the average ETF (US data). | [16] | Section VII and Conclusions | peer-reviewed (author's version) | medium |
| 11 | Own calculation, 7 % gross, half spread = XLM/2 on entry and exit: after 10 years on 100 000 CZK, Amundi against VWCE is −1 440 CZK if Amundi's drag equals its TER and VWCE's its realised TD (base), −2 415 CZK pessimistic (TER plus transaction costs), +1 296 CZK optimistic (both at their fees); SPDR MSCI ACWI +1 340 CZK on realised TD, −2 387 CZK on fee. All alternatives lie within ±4 000 CZK (±2 % of the final value). | own, [1] to [9] | `data/compare.py`, `data/compare.txt` | own | low |
| 12 | `benchmark.py --project` (VWCE modelled at 0.14 % TER): Amundi as the held fund ends +217 / +698 / +2 665 CZK ahead at 50 000 CZK after 10 years (pessimistic / base / optimistic); the tool ignores Amundi's wider spread. | own | `data/benchmark_runs.txt` | own | low |
| 13 | Unhedged MSCI ACWI net held in CZK versus the same index in local currencies (a proxy for a hedge before carry): Q1 2020 −13.3 % vs −20.0 %; 2022 to September −14.6 % vs −21.7 %; 2025 tariff shock (Jan to Apr) −12.7 % vs −5.6 %; calendar 2025 +3.6 % vs +19.7 %. | own, [13] | `data/fx_episodes.txt` | own | low |
| 14 | The Prague Stock Exchange lists only two ETFs: "BLSP WORLD ETF CZK" (IE000YC7FPB6, the CZK-hedged developed-markets fund already rejected by run 20261213T1500) and "WOOD PX ETF" (Czech index); on 14 Dec 2026 the BLSP quote was 207/208 CZK (about 0.5 % wide). | [14] | pse.cz ETFs page, closing data table | primary | high |
| 15 | Distributions of a fund whose units are securities are capital income under ZDP § 8(1)(a); the separate tax base is taxed at 15 % (§ 16a(1)). Own estimate: a distributing all-world class costs about 0.25 points a year in tax (1.66 % dividend yield × 15 %), plus a yearly filing item. | [15], [10] | § 8(1)(a), § 16a(1), version 157; MSCI ACWI "Div Yld 1.66" | primary (law), own (drag) | high (wording), low (drag; application of § 16a to this income not traced in full) |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the devil's advocate looked for
The target, from D2, is "unhedged VWCE at Trading 212 is the right instrument". It would fall if a
cheaper or structurally better all-world UCITS ETF beat it by a margin that survives tracking
difference, spread and tax (pre-registration, refutation criterion a: at least 0.15 points a year
better realised over 3 or more years, available at Trading 212, spread at most about 5 bps per side),
if a structural feature (index, small caps, domicile, lending, share class) made VWCE worse, or if
the unhedged argument broke on recent episodes.

### Cost: the strongest challenger is small and unproven
Two funds are cheaper on paper. **Amundi Prime All Country World** charges 0.07 % plus an estimated
0.05 % of transaction costs (#4), and **SPDR MSCI ACWI** 0.12 % (#7). VWCE charges 0.14 %, but only
since 28 July 2026 (#3); its zero tracking difference over 1, 3 and 5 years (#2) was achieved at
0.19 % to 0.22 %. In other words VWCE gained about 0.2 points a year before costs against its
benchmark, most likely through the way FTSE nets dividend withholding tax in its benchmark against
what an Irish fund actually pays (an inference, not verified in this run). At 0.14 % the same
mechanism would leave VWCE slightly ahead of its index.

That makes the comparison of realised tracking differences shaky, because each fund is measured
against a different index with different withholding assumptions. The Amundi distributing class
beat its Solactive net index by about 0.1 points a year since February 2024 (#5) and the SPDR fund
by 0.07 over 5 years (#7), which is no better than VWCE's 0 at a higher fee. No fund meets criterion
(a). The peer-reviewed benchmark for "pick the cheapest ETF on the same index" is about 5 bps a year
(#10), which is the right order of magnitude here.

In money (#11, #12): after 10 years on 100 000 CZK the choice between VWCE and Amundi is worth
between −2 400 and +1 300 CZK depending on assumptions, about ±1 % of the final value. For the
2 000 to 5 000 CZK test it is tens of korunas. These amounts are below the noise between the
indexes themselves: in a single year (2025) the three index families differed by 0.7 points
(#9). Over 10 years the small-cap index (ACWI IMI) trailed the standard one by 0.3 points a year,
so "more stocks" is not a structural advantage either; it is a factor exposure that happened to
lose recently (the size-premium literature lead could not be opened, search log #23).

### Liquidity favours VWCE
VWCE has the tightest Xetra spread of all all-world ETFs (2.74 bps per EUR 100 000 round trip,
#6) and the largest assets. Amundi's spread averaged 6.22 bps, though it narrowed to 4.0 in October
as its Xetra assets tripled during 2026. For a buy-and-hold investor who buys a few times a year
this difference is at most 1 to 2 bps per purchase, negligible against the fee difference; for the
overlay variant of U-10 (one switch a year) it is still below 0.04 points a year.

### Structural points checked
- **Domicile and tax.** All candidates are Irish UCITS funds; for a Czech natural person the sale
  of their units falls under the same § 4(1)(t),(u) rules (earlier runs), so domicile does not
  separate them. **Accumulating beats distributing**: dividends would be taxed every year at 15 %
  (#15), about 0.25 points a year, and add a filing item; the accumulating class defers that until
  sale and then, after 3 years, makes it exempt.
- **Securities lending.** iShares lends on average about 4 % to 10 % of the fund for a 0.03 % return (#8); the
  Amundi KID allows lending (#4); whether VWCE lends could only be found on a broker page (rejected,
  search log #24). At the user's sizes the counterparty risk is collateralised and second-order.
- **An odd sentence in the Amundi KID.** It says the fund "uses a hedging strategy which reduces the
  impact of changes between the currency of the Index and the currency of the share class" (#4). Both
  are USD and the factsheet shows returns equal to the unhedged index (#5), so this looks like generic
  wording, but it is a reason to prefer the fund whose documents are unambiguous.
- **Size and age.** VWCE: USD 88.8 bn, launched 2019 (#1). Amundi: USD 7.1 bn, class launched June
  2024 (#4). Closure or merger risk is low for both; the shorter record is the main weakness.
- **CZK listing.** None useful: the only global ETF in Prague is the CZK-hedged fund (#14), with a
  quoted spread of about 0.5 %, already rejected by run 20261213T1500 because hedging adds risk for a
  CZK investor.

### Unhedged: still right, but the cushion is not guaranteed
In the two sharp declines of 2020 and 2022 the koruna weakened against the basket and cut the CZK
loss by about 8 to 9 points against a local-currency (hedge-like) holding (#13). In the 2025 tariff shock
the opposite happened: the koruna strengthened and the CZK loss (−12.7 %) was more than twice the
local-currency loss (−5.6 %), and over 2025 as a whole the koruna's rise cost about 13.5 points of
return. This repeats the reviewed finding of run 20261213T1500 (hedged better in 2001 to 2003 and in
2025, worse in 2011, 2020 and 2022). The unhedged choice survives because no CZK-hedged all-world
product exists at a reasonable cost (#14) and the long-run evidence of that run shows equal volatility
and deeper hedged drawdowns after 2009; but the bot's reports should not promise that the koruna will
cushion every fall.

### Counter-arguments and limitations
- The strongest case against VWCE is simple arithmetic: 0.07 % is half of 0.14 %. If Amundi's
  realised drag stays at its fee and VWCE's tracking advantage disappears after the fee cut, Amundi
  gains about 0.07 points a year (+1 300 CZK on 100 000 CZK after 10 years). That is a real but tiny
  gain, not a reason to change the benchmark.
- Availability at Trading 212 could not be verified for any fund (instrument pages return 403,
  search log #15). Earlier runs assumed VWCE is available; that also remains unverified from a primary
  page. The user can check both in the app in a minute.
- Tracking differences are reported against different indexes and periods (30 Sep, 31 Oct and
  31 May 2026), and Amundi's acc class prints no index comparison; the comparison is therefore low
  confidence.
- The XLM is for a EUR 100 000 order; small orders at Trading 212's internaliser are filled at or
  inside the reference quote (run 20261211T1500), so XLM/2 overstates the cost for all funds alike.

### Deviations from the pre-registration
- Planned Xtrackers MSCI AC World (IE00BGHQ0G80) turned out to be a screened (ESG) index with a
  0.25 % fee and the widest spread; dropped as not like for like. SPDR MSCI ACWI (SPYY), not in the
  plan, was added from the Deutsche Börse screen.
- The prior expected VWCE's zero tracking difference at a 0.14 % fee; the fee was 0.19 to 0.22 %
  for most of that window (#3), which strengthens VWCE. Otherwise the prior was confirmed: differences
  of 0.05 to 0.15 points a year, no fund meets refutation criterion (a), accumulating is better, no
  CZK listing helps. Criterion (f) partly happened (2025), as already known from run 20261213T1500.
- The CNB exchange-rate files could not be fetched (proxy); the FX episodes use MSCI's CZK and
  local-currency index levels instead, which measure the same thing for the index basket.

### Strategy checklist (PROTOCOL 4.4)
Not a strategy run: the question is which fund implements the benchmark, with 0 round trips. Points
1 to 6 are not applicable. Point 7: all candidates are UCITS ETFs with a KID, accumulating classes,
fractions possible at Trading 212 in principle (earlier runs); availability at Trading 212
unverified. Point 8: feasible at all four sizes. Point 9 and 10: `benchmark.py --project` with
the Amundi fund as "strategy" (gross 6.872 / 6.925 / 7.139 % against the 7 % scenario, i.e. the
index return after Amundi's pessimistic, base and optimistic drag; 0 round trips; all other
parameters default, VWCE at 0.14 %): after 10 years 2 000 CZK becomes 3 876 / 3 895 / 3 974 CZK
against 3 867 CZK, 50 000 CZK becomes 96 896 / 97 378 / 99 344 against 96 679 CZK
(`data/benchmark_runs.txt`). The grid (`--grid --round-trips 0 1`) shows that holding any fund costs
0 bps of trading per year and one switch between funds costs about 0.04 points (two half spreads of
0.02 %); the break-even gross return of a held alternative is 6.83 % against the 7 % scenario at
1 year and every account size (100 000 CZK at 1 year: 5.83 %, because the tool taxes the benchmark's
sale above the 100 000 CZK limit but not the 0-trip "strategy", an artefact). Return over time is the
benchmark's own row in BENCHMARK.md; no new row is needed.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 VWCE tracking difference about 0 | [1] downloaded again, raw text compared | "Fund (Net of expenses) ... 12.29% 22.19% 10.10%" and "Benchmark ... 12.21% 22.19% 10.10%" match the archive | none |
| #5 Amundi realised tracking | [5] downloaded again | "Portefeuille ... 57,16%", "Indice ... 56,80%", "Ecart ... 0,36%", 2025 "22,79% / 22,78% / 0,01%" match | none |
| #6 Xetra spreads | [6] recomputed from the ten raw xlsx files with `xlm.py` | VWCE mean 2.74, WEBN 6.22, SPYY 4.81 (an earlier draft used 4.01, the October value, for SPYY; corrected to the 10-month mean) | `compare.py` corrected |
| Extra counter-evidence search | "Vanguard FTSE All-World UCITS ETF fee cut ... 2026" (search log #25) | found the 28 July 2026 fee cut: it favours VWCE, not the challenger | finding #3 added |
| Confidence caps | all rows against PROTOCOL 4.3 | own rows low; #10 a single peer-reviewed paper, medium; #5 high only for the figures; #9 comparison low | none |

## Implications for EvilTrade
- **D2** keeps its leading option and **survives this devil's-advocate run (positive direction)**:
  keep VWCE, accumulating, unhedged, bought on Xetra in EUR. Suggested wording for the review:
  "Cheaper all-world alternatives (Amundi Prime All Country World 0.07 %, SPDR MSCI ACWI 0.12 %) are
  acceptable equivalents, worth at most about ±0.15 points a year; VWCE has the tightest Xetra spread
  and the longest record; avoid distributing classes (about 0.25 points a year of tax)."
- **BENCHMARK.md** (review only): VWCE's OCF of 0.14 % is now confirmed as the post-cut fee (since
  28 July 2026); its realised tracking difference was about 0 at the old 0.19 to 0.22 %, so the tool's
  `--ter 0.14` is slightly conservative. No parameter change needed.
- **D1, D4, D6, D7**: unchanged. For the bot design, the instrument is a parameter: the reconciler and
  tax records should key on ISIN, so that a later switch to an equivalent fund is a configuration change.
  A switch of an existing holding is a taxable sale unless held over 3 years or within the 100 000 CZK
  limit, so do not switch funds for 0.07 points.
- Questions for the user: none to decide. A one-minute check in the Trading 212 app would close the
  gap: is VWCE (Xetra, EUR) available for manual orders and AutoInvest, and is Amundi Prime All Country
  World (WEBN) listed?

## Open questions
- 2026-12-14 | 20261214T0600_DA-VWCE-Unhedged-Right-Instrument | Markets and products | D2, D4 | P3 | Are VWCE (IE00BK5BQT80, Xetra EUR) and Amundi Prime All Country World Acc (IE0003XJA0J9, WEBN) available at Trading 212 for app orders, Pies and AutoInvest, as fractions? (Trading 212 instrument pages return 403 from the research container; the user can check in the app.)
- 2026-12-14 | 20261214T0600_DA-VWCE-Unhedged-Right-Instrument | Markets and products | D2 | P3 | After VWCE's fee cut to 0.14 % (28 July 2026), does its tracking difference turn positive (FTSE withholding assumptions versus Irish fund treaty rates), and does Amundi Prime All Country World Acc keep a tracking difference near 0 once it has a 3-year record (mid-2027)? Recheck yearly; switch the benchmark only if the realised gap exceeds about 0.15 points a year.

## Sources
1. Vanguard, Factsheet Vanguard FTSE All-World UCITS ETF (USD) Accumulating, 31 October 2026, https://fund-docs.vanguard.com/FTSE_All-World_UCITS_ETF_USD_Accumulating_9679_EU_INT_UK_EN.pdf, accessed 2026-12-14, full text.
2. Vanguard Switzerland, "We're lowering fees on one of our most popular ETFs", https://www.ch.vanguard/en/private-investor/insights/we-are-lowering-fees-on-one-of-our-most-popular-etfs, accessed 2026-12-14, official page.
3. Amundi Ireland, KID Amundi Prime All Country World UCITS ETF Acc (IE0003XJA0J9), 09/12/2026, https://www.amundietf.com/pdfDocuments/kid-priips/IE0003XJA0J9/ENG/DEU, accessed 2026-12-14, full text.
4. Amundi, Monthly factsheet Amundi Prime All Country World UCITS ETF ACC, 31/05/2026, https://www.amundietf.fr/pdfDocuments/download/3211e414-a64e-4b72-a939-2efb9267bc5b/MonthlyFactsheet_4472719_CL115194_FRA_FRA_ETF_INSTITUTIONNEL_20260531.pdf, accessed 2026-12-14, full text.
5. Amundi, Monthly factsheet Amundi Prime All Country World UCITS ETF DIST, 31/05/2026, https://www.amundietf.fr/pdfDocuments/download/af651d0c-3c7d-499a-ba28-1787af5a814e/MonthlyFactsheet_4470553_CL110965_FRA_FRA_ETF_INSTITUTIONNEL_20260531.pdf, accessed 2026-12-14, full text.
6. Deutsche Börse, ETF & ETP Statistic monthly reports January to October 2026 (xlsx), via https://www.cashmarket.deutsche-boerse.com/cash-en/Data-Tech/statistics/etf-etp-statistics, accessed 2026-12-14, official data files.
7. State Street Global Advisors, Fact Sheet SPDR MSCI All Country World UCITS ETF (Acc), 31 October 2026, https://www.ssga.com/library-content/products/factsheets/etfs/emea/israel/factsheet-is-en_gb-spyy-gy.pdf, accessed 2026-12-14, full text (issuer's own site, Israel distribution path).
8. State Street Global Advisors, Fact Sheet SPDR MSCI All Country World Investable Market UCITS ETF (Acc), 31 October 2026, https://www.ssga.com/library-content/products/factsheets/etfs/emea/israel/factsheet-is-en_gb-spyi-gy.pdf, accessed 2026-12-14, full text.
9. BlackRock, iShares MSCI ACWI UCITS ETF product page, data 11 Dec 2026, https://www.ishares.com/uk/individual/en/products/251850/ishares-msci-acwi-ucits-etf, accessed 2026-12-14, official page.
10. MSCI, MSCI ACWI Index (USD) factsheet, Nov 30 2026, https://www.msci.com/documents/10199/a71b65b5-d0ea-4b5c-a709-24b1213bc3c5, accessed 2026-12-14, full text.
11. MSCI, MSCI ACWI IMI Index (USD) factsheet (net), Nov 30 2026, https://www.msci.com/documents/10199/b93d88ef-632f-4bdb-9069-d7c5aecd9d6d, accessed 2026-12-14, full text.
12. Solactive, Factsheet Solactive GBS Global Markets Large & Mid Cap USD Index TR, 11 Dec 2026, https://www.solactive.com/downloads/Factsheet_DE000SLA7737, accessed 2026-12-14, full text (context only).
13. MSCI, end-of-month index levels MSCI ACWI net in CZK, USD and local currency, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph, accessed 2026-12-14, official data (raw levels not stored).
14. Prague Stock Exchange, ETFs, 14. 12. 2026, https://www.pse.cz/en/market-data/investment-funds/etfs, accessed 2026-12-14, official page.
15. Act No. 586/1992 Coll. on income taxes, version 157 (01.08.2026 to 31.12.2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-14, full text.
16. Elton, E. J., Gruber, M. J., de Souza, A., "Passive Mutual Funds and ETFs: Performance and Comparison", Journal of Banking & Finance 106 (2019) 265-275; author's version 29 April 2019, https://pages.stern.nyu.edu/~eelton/working_papers/Passive_Mutual_Funds.pdf, accessed 2026-12-14, full text (author's manuscript).

Leads not accessed: Trading 212 instrument pages (https://www.trading212.com/trading-instruments/invest/VWCE.DE etc., HTTP 403); CNB yearly fixing files (proxy failure); Alquist, Israel, Moskowitz, "Fact, Fiction, and the Size Effect", JPM 2018 (AQR link returned HTML); Vanguard Funds plc prospectus for VWCE's securities-lending policy; Amundi Prime All Country World Acc factsheet with an index row (later than May 2026); Solactive GBS GM L&M USD NTR factsheet.
