# Benchmark ETF definition: fund, broker and verified cost and tax parameters

- Run: 20261210T1500_Benchmark-ETF-Definition
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-006 (also touches Q-030, Q-031 and the DIP Inbox line)   Decisions: D1
- Research question: Which specific accumulating global equity UCITS ETF and which broker should `BENCHMARK.md` use for a Czech investor, and what are the verified values of its cost and tax parameters?
- Devil's advocate: no
- Length note: about 4 300 words including tables and the source list (about 2 900 words of
  running text). Not split, because fund choice, holding cost and tax together define one
  parameter set.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** The benchmark should be a physically replicating,
  accumulating, Ireland-domiciled UCITS ETF on a broad developed-world or all-world index,
  for example iShares Core MSCI World (IE00B4L5Y983, TER about 0.20 %) or Vanguard FTSE
  All-World Acc (IE00BK5BQT80, TER about 0.19-0.22 %), or a cheaper S&P 500 tracker (TER about
  0.07 %). Expected verified parameters: TER 0.07 % to 0.22 %, tracking difference close to or
  slightly better than the TER for Irish funds (US dividend withholding tax 15 % under the
  Ireland-US treaty is already inside the index return net of WHT), traded on Xetra in EUR.
  Broker: Trading 212 (0 % commission, 0.15 % FX on deposit/withdrawal) for the test account,
  as the 09:00 run suggested (unreviewed, run 20261210T0900_Broker-Costs-API). Tax: an
  accumulating fund pays no distributions, so no Czech tax arises before sale; gains are exempt
  after the 3-year time test or under the 100 000 CZK yearly gross proceeds limit (unreviewed,
  run 20261210T0600_CZ-Tax-Trading-Gains). The DIP is expected to improve the benchmark only
  through a deduction that needs taxable income and a long lock-in, so it should be an optional
  variant, not the default.
- **Why this prior:** general knowledge of the European ETF market and of the two earlier runs
  today. All-world (including emerging markets) is the most neutral "market" benchmark; MSCI
  World is the most traded. The S&P 500 is cheaper but concentrated in one country.
- **What would refute or change it:** (a) factsheets/KIDs showing TERs or tracking differences
  outside 0.07 % to 0.25 %; (b) the chosen fund not available at Trading 212 or not available
  fractionally / in EUR; (c) evidence that tracking difference is materially worse than TER
  (would make TER the wrong parameter); (d) a Czech rule that taxes accumulating funds yearly
  (deemed distribution) or treats foreign funds differently; (e) a broker with lower all-in
  holding cost for a buy-and-hold position at 2 000 to 100 000 CZK (for example a Czech
  provider with CZK-denominated ETF and no FX cost); (f) evidence that a single fund name is
  a poor benchmark (e.g. index choice changes the 10-year result by several percent a year),
  which would argue for stating the index rather than a fund.
- **Search plan:** fund providers' product pages, factsheets and KIDs (iShares, Vanguard, SPDR,
  Xtrackers, Amundi, Invesco) for TER, domicile, replication, listing, fund size; index
  providers' (MSCI, FTSE Russell) factsheets for index composition and history; Trading 212
  instrument availability and fee pages; Czech law (zakonyprolidi.cz, Act 586/1992, s. 4, s. 8,
  s. 10, s. 15 on DIP) and financnisprava.gov.cz for accumulating-fund taxation and DIP rules;
  ESMA/academic material on tracking difference versus TER. Key terms: "IE00B4L5Y983 factsheet",
  "IE00BK5BQT80 KID", "tracking difference ETF TER study", "dlouhodobý investiční produkt
  odpočet", "akumulační ETF zdanění fyzická osoba". **Opposite-answer searches:** "tracking
  difference worse than TER ETF" and "synthetic swap ETF outperforms physical S&P 500" (could
  argue for a different fund type), "accumulating fund taxation deemed income" for any Czech
  yearly taxation, and evidence that a cheaper/all-in Czech product (DIP with a Czech broker)
  beats the default.

## TL;DR

The benchmark should be **Vanguard FTSE All-World UCITS ETF (USD) Accumulating,
ISIN IE00BK5BQT80, Xetra ticker VWCE, traded in EUR**: an Irish, physically replicating,
accumulating fund on a developed plus emerging markets index, with an ongoing charge of
**0.14 %** a year and a measured tracking difference of about 0 against its index over 3 and
5 years. iShares Core MSCI World (IE00B4L5Y983, TER 0.20 %, developed markets only) is the
fallback; it beat its net index by about 0.1 percentage points a year over 2016 to 2025, so
the TER overstates the true fund cost of both funds. For a Czech holder the benchmark is
cheap to hold: at Trading 212, a one-time 0.15 % FX fee in and out plus a Xetra round-trip
spread of a few basis points, and gains are tax-exempt after more than 3 years or while yearly
gross sale proceeds stay at or below 100 000 CZK. With these parameters the benchmark costs
about 0.48 % in its first year and about 0.17 % a year over 10 years. The `BENCHMARK.md`
placeholders overstated the benchmark's cost; the low ETF spread found here must not be
reused for an active strategy's trades, which would make active break-evens look far too easy
(Analysis 5).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Vanguard FTSE All-World UCITS ETF (USD) Accumulating: ISIN "IE00BK5BQT80", domicile "Ireland", investment method "Physical", dividends "Accumulated", "Ongoing Charges Figure† 0.14%"; EUR listings "VWCE" on Deutsche Börse (Xetra), Euronext and Borsa Italiana; total assets "$88,844" million. | [2], [3] | Factsheet 31 Oct 2026, p. 1 "Key ETF facts"; product page "OCF/TER" | primary | high |
| 2 | VWCE vs FTSE All-World Index, annualised to 31 Oct 2026 (USD): 1 year "12.29%" vs "12.21%", 3 years "22.19%" vs "22.19%", 5 years "10.10%" vs "10.10%", since inception "12.50%" vs "12.51%". Tracking difference is about 0, i.e. smaller than the 0.14 % OCF. | [3] | Factsheet p. 2, "Annualised performance" table | primary (fund's own reported performance) | high for the figures; medium for "TD ≈ 0 going forward" |
| 3 | iShares Core MSCI World UCITS ETF: ISIN "IE00B4L5Y983", "Total Expense Ratio 0.20%", "Accumulating", domicile "Ireland", structure "Physical", methodology "Optimised", Xetra ticker "EUNL" in EUR, net assets of fund "USD 143,981,963,889" (9 Dec 2026), benchmark "MSCI World Index (Net)". | [1] | Product page, "Key Facts" and "Listings" | primary | high |
| 4 | iShares Core MSCI World calendar-year returns 2016 to 2025 were equal to or 0.1 to 0.2 pp above the MSCI World Net index in every year (e.g. 2025 "21.2" vs "21.1"; 2022 "-18.0" vs "-18.1"). Own calculation: +0.08 pp a year over 10 years despite a 0.20 % TER. | [1], `data/calc.py` | Product page, "Calendar Year" performance table | primary + own | high for the figures; own calculation low-risk (recomputes primary inputs) |
| 5 | Average ongoing charges of EU UCITS **equity ETFs** were "0.22" % a year over 2020 to 2024 (subscription "0.18", redemption "0.13", which retail investors buying on exchange mostly do not pay). ESMA could not include bid-ask spreads "Due to lack of data availability". | [7] | Report p. 6 "Essential statistics – UCITS"; p. 20, footnote 28 | primary (regulator statistics) | high |
| 6 | TER "is an important factor in determining its performance relative to its benchmark, but not the only determinant"; securities lending, cash drag, tax optimisation and swap fees also matter. | [8] | Executive Summary, p. 3 | working-paper (industry study, 2013) | low |
| 7 | Xetra Liquidity Measure (average spread for a EUR 100k round-trip order) of the 20 most liquid equity index ETFs on Xetra averaged "3.9 basis points" in 2025. | [6] | ETF Facts and Figures 2025, p. 3 | primary (exchange's own market statistics) | medium (aggregate of 20 ETFs, not VWCE alone; EUR 100k order; marketing publication) |
| 8 | MSCI ACWI (net, USD), to 30 Nov 2026: annualised 10 years "11.95" %, since 29 Dec 2000 "7.16" %; 10-year annualised standard deviation "14.78" %; maximum drawdown "58.38" % (2007-10-31 to 2009-03-09). MSCI World: "12.42", "7.24", "14.92", "57.82". | [5] | Factsheet p. 1, "Index performance" and "Risk and return" tables | primary (index provider) | high |
| 9 | USD/CZK ČNB fixing: "37,813" (29.12.2000), "25,455" (30.11.2016), "22,404" (30.11.2026). Own calculation: CZK appreciated against USD by about 1.3 % a year over 10 years and 2.0 % a year since 2000, so the unhedged CZK return of MSCI ACWI was about 10.5 % (10 y) and 5.0 % (since 2000) a year. | [9], `data/calc.py` | Daily fixing files | primary + own | high for the rates; low for the CZK return (approximation) |
| 10 | Trading 212 Invest: "The only fee Trading 212 can charge your Invest, ISAs, and SIPP is the FX Fee. FX fee: 0.15%", commission and custody "Free"; the FX conversion uses "the spot exchange rate + 0.15% FX fee"; the account holds CZK and EUR, and "Pay no FX fees on your trades by selecting the asset's currency". | [10], [11], [12] | Help-centre fee article; FX fee article; multi-currency article | primary | high |
| 11 | Time test: gain on sale of a security is exempt if the holding period "přesáhne ... dobu 3 let" (exceeds 3 years); small-sales exemption: proceeds from sales of securities exempt "pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč". Consolidated version 157, valid 01.08.2026 to 31.12.2026. | [13] | Act 586/1992, s. 4(1)(u) and s. 4(1)(t) | primary | high |
| 12 | DIP: contributions to tax-supported retirement products, including the long-term investment product (DIP), are deductible up to "48000 Kč" a year in total; tax support requires that payout happens only "po 120 kalendářních měsících od vzniku produktu, nejdříve však v kalendářním roce, ve kterém poplatník dosáhne 60 let věku"; early withdrawal claws back the deductions of the preceding 10 tax years as s. 10 income. | [13] | Act 586/1992, s. 15(6), s. 15a(1)(e) and (5), s. 15b(1)(a)(1), s. 15b (claw-back paragraph) | primary | high |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Which index, which fund

The benchmark has to represent "what a passive investor gets", not the best-performing
market of the past decade. The neutral choice is the **global market portfolio of listed
equity** (developed plus emerging). An all-world index is that; MSCI World leaves out emerging
markets (about 10 % of world market value), and the S&P 500 is one country. Over the last
10 years the choice mattered by about 0.5 pp a year in USD (MSCI World 12.42 % vs ACWI
11.95 %, #8); over a full cycle since 2000 by less than 0.1 pp (7.24 % vs 7.16 %). Choosing
the S&P 500 because it did best recently would build hindsight into the benchmark.

Among all-world UCITS ETFs this run verified one from primary sources: **VWCE** (#1, #2). It
is large (USD 88.8 bn in the fund), physically replicating, Irish (so US dividends bear the
15 % treaty withholding rate inside the fund, and there is no Irish tax for the investor),
accumulating (no distributions, so no Czech tax event before sale), and traded on Xetra in
EUR. Its OCF fell to 0.14 %, below the 0.19 % to 0.22 % that older third-party pages still
show (search log #12). That refuted part (a) of the pre-registration in the favourable
direction. A cheaper all-world fund exists (Amundi Prime All Country World, IE0003XJA0J9, shown
at 0.07 % by several third-party pages), but its official page did not render in this run, its
history is short and its fund size is smaller, so it is a lead, not the proposal.

The fallback is **iShares Core MSCI World** (EUNL, #3), the largest and most traded UCITS
equity ETF, with a 10-year record. If a later run prefers a developed-only benchmark, it is
the obvious one.

### 2. TER is an upper bound on fund cost, not the cost

For both funds the reported return net of all fund costs was at or above the index return
(#2, #4). The likely reasons are securities lending income (iShares reports a lending return
of 0.02 %, #3) and the fact that "Net" index returns assume a higher dividend withholding tax
than an Irish fund actually pays (own inference, not verified in this run). Morningstar's
industry study says the same in general terms (#6). ESMA's average equity-ETF ongoing
charge of 0.22 % (#5) shows that both candidates are at or below the market average.

For `--ter`, which `benchmark.py` subtracts from the *index* scenario return, the honest
parameter is the tracking difference, about 0 to 0.1 % a year. This run proposes **0.14 %**,
i.e. the OCF, as a conservative value: it can only make the benchmark look slightly worse,
which favours the active strategy and so does not bias the research towards "passive wins".

### 3. Broker and holding costs

The benchmark is bought once and sold once. At Trading 212 with CZK deposited and converted
once to EUR, the only explicit charges are 0.15 % FX on the way in and 0.15 % on the way out
(#10); the FX rate is "spot + 0.15 %", so the true cost is slightly above 0.15 % by the
interbank spread. The Xetra spread for large ETFs averaged 3.9 bps round trip for a
EUR 100k order in 2025 (#7), i.e. about 0.02 % per side. Where Trading 212 executes (Xetra or
an off-exchange venue) and at what price is still not known (Q-015); the 0.02 % half-spread is
therefore a lower bound for a Trading 212 fill. Total: about 0.34 % one-off plus the fund cost
(`data/calc.txt`): 0.48 % in year 1, 0.25 % a year over 3 years, 0.17 % a year over 10 years.

Cross-check against the 09:00 run (unreviewed, run 20261210T0900_Broker-Costs-API): it found
Trading 212 the cheapest small-order venue and IBKR Tiered competitive above about
50 000 CZK. For a single buy and a single sell, IBKR's EUR 1.25 minimum and USD 2 FX minimum
cost about as much as Trading 212's 0.15 % at 100 000 CZK, so the broker choice barely moves
the benchmark at scaled size. The benchmark is defined at Trading 212 for all four sizes, for
simplicity and because it is the broker the test account would use anyway.

### 4. Tax

An accumulating Irish fund pays no distributions, so nothing is taxed in the Czech Republic
while it is held (own inference from the structure of s. 8 and s. 10; no source found that
says otherwise, counter-search #20). On sale the gain is exempt if held more than 3 years, or
if the gross proceeds from securities sales in the year are at most 100 000 CZK (#11), as the
06:00 run found (unreviewed, run 20261210T0600_CZ-Tax-Trading-Gains). The law says "exceeds
3 years" while `benchmark.py` treats a holding of exactly 3.0 years as exempt; a real bot or
investor must sell at least one day after the third anniversary. For the four account sizes
the benchmark is therefore tax-free after more than 3 years, and also after 1 year for 2 000,
5 000 and 50 000 CZK (proceeds below 100 000 CZK). At 100 000 CZK a 1-year sale is taxed when
proceeds exceed the limit.

**DIP variant.** A DIP holding the same ETF would add a 15 % tax deduction on contributions
(up to 48 000 CZK a year together with pension products, #12): on a 2 000 CZK contribution
that is 300 CZK, an immediate 15 % return that no active strategy is likely to match. But it
requires taxable income to deduct from, locks the money until the later of 10 years and age 60,
and claws back the deduction on early exit (#12). Which DIP providers offer cheap ETF access
was not verified (lead). It is therefore proposed as an **optional second benchmark variant
for the long horizon**, not the default: it answers a different question (retirement saving)
from the one the test account asks.

### 5. Effect on the benchmark model and on break-evens

Proposed parameter set (all sources dated 2026-12-10, `data/benchmark_grid.txt`):

| Parameter | Option | Proposed | Placeholder | Source |
|-----------|--------|----------|-------------|--------|
| Fund cost | `--ter` | 0.0014 | 0.002 | [3] OCF; TD ≈ 0 [3], [1] |
| Fixed fee | `--fee-fixed` | 0 | 0 | [10] |
| Percentage fee | `--fee-pct` | 0 | 0.001 | [10] |
| Half spread (benchmark ETF on Xetra) | `--half-spread-pct` | 0.0002 | 0.0005 | [6] |
| FX per trade side | `--trade-fx-pct` | 0 (EUR asset traded in EUR) | 0 | [12] |
| FX deposit/withdrawal | `--fx-pct` | 0.0015 | 0.0025 | [10], [11] |
| Tax rate, time test, exemptions | | 0.15, 3, 100 000 | same | [13]; 06:00 run |

With these values the benchmark at 7 % gross ends at 6.49 % CAGR after 1 year and 6.73 % after
3 years (all sizes up to 50 000 CZK). **Caveat for the review:** `benchmark.py` applies one
`--half-spread-pct` and one `--fee-pct` to both the benchmark and the active strategy. 0.02 %
is the spread of the most liquid ETFs for EUR 100k orders on Xetra; it is not a realistic
spread for the instruments and order sizes of an active strategy at Trading 212. Run with the
proposed set, 50 round trips a year need only about 9.6 % to 10.0 % gross over 3 years (7 %
scenario, 19 to 20 bps per round trip) instead of 22 % with the placeholders. That drop comes
almost entirely from the spread and fee assumptions on the *active* side, which this run did
not verify. Until Q-015 measures real spreads, active-strategy runs should keep a
strategy-specific spread (at least the placeholder 0.05 %) and set only the benchmark
parameters from this run. A separate benchmark spread parameter in `benchmark.py` would
remove the ambiguity; that is a structure change for the user (Inbox line).

**Return over time, benchmark row.** For `BENCHMARK.md` this run supplies, for review: index
volatility about 15 % a year (MSCI ACWI 10-year standard deviation 14.78 %, #8), maximum
drawdown about 58 % (2007 to 2009, #8), round trips 0, position fraction 1. Historical returns
were 11.95 % a year (10 y) and 7.16 % (since 2000) in USD, about 10.5 % and 5.0 % in CZK
(#9). The existing scenario grid 0/4/7/10 % brackets this; the 7 % scenario is close to the
long-run USD record but above the long-run CZK record, because CZK appreciated. This run does
not forecast the return (Q-031).

### 6. Counter-arguments and limitations

- **Currency.** The fund's assets are mostly in USD. A CZK investor carries the currency risk;
  since 2000 it cost about 2 pp a year (#9). This is a property of the benchmark, not a cost,
  and it hits an active strategy in foreign assets equally. A CZK-hedged global ETF would
  remove it at extra cost (Q-030); not examined here.
- **Availability at Trading 212 not verified.** The Trading 212 instrument pages returned 403
  from the research container (search log #14, #15). VWCE is a mainstream Xetra ETF and
  very likely available, but this is unverified; if it is not, EUNL or a share class of the
  same fund on another EUR venue is the substitute.
- **Spread at the broker.** The 0.02 % half-spread is an exchange statistic for large orders
  in liquid ETFs (#7), not a measured Trading 212 fill for a 2 000 CZK order.
- **Tracking difference.** Past TD near zero does not guarantee future TD; securities lending
  income and withholding-tax effects vary. Using the OCF covers that.
- **Synthetic ETFs.** Some swap-based S&P 500 ETFs beat their index by more, because the swap
  avoids US dividend withholding tax. They track a single country, so they do not change the
  choice of a global benchmark (counter-search #18 found only an older industry study [8] and
  an inaccessible journal article).
- **Strategy checklist (4.4)** does not apply: this run assesses the benchmark, not a
  strategy.

**Deviations from the pre-registration.** The fund choice (VWCE first, IWDA fallback) and the
Trading 212 broker were confirmed. The VWCE cost (0.14 %) is lower than the expected 0.19 % to
0.22 %. The tracking-difference finding (TD below TER) confirmed hypothesis part (c) in the
direction expected. No Czech rule taxing accumulating funds yearly was found (d). The
search for a cheaper all-in Czech route (e) found the DIP deduction, which is economically
large but changes the question; it became an optional variant. Planned sources not reached:
Amundi's official page, a peer-reviewed tracking-difference paper (Broby and Spence 2020, 403),
Deutsche Börse per-ETF spread data (JavaScript only). The Morningstar study replaced the
journal article and carries low confidence.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1/#2 VWCE OCF 0.14 % and annualised fund vs index figures | [3] factsheet PDF, re-extracted with pdftotext | Confirmed word for word ("Ongoing Charges Figure† 0.14%"; 12.29/12.21, 22.19/22.19, 10.10/10.10, 12.50/12.51) | None |
| #4 IWDA calendar-year returns vs index | [1] product page, re-read lines of the Calendar Year table | Confirmed (all 20 values match `data/calc.py`) | None |
| #11 time test and 100 000 CZK wording | [13] zakonyprolidi.cz, version 157 | Confirmed; noticed "přesáhne" means strictly more than 3 years | Added the 3.0-year boundary note in Analysis 4 |

Extra counter-evidence searches: (a) Czech taxation of accumulating foreign funds (#20): no
official source found that taxes them before sale; (b) "tracking difference worse than TER"
(#18): the only accessible study says TER is a major but not the only determinant, consistent
with this run. Confidence caps: rows #1, #3, #5, #10 to #12 are `primary` dated within 12
months (high allowed); #2 and #4 are primary figures with a medium forward-looking reading;
#6 is a single old industry study (low); #7 capped at medium (aggregate exchange marketing
statistic); #8 and #9 primary figures, own CZK conversion low.

## Implications for EvilTrade

- **D1 (benchmark side), proposed for review:** benchmark = VWCE (IE00BK5BQT80) bought once at
  Trading 212 in EUR from a CZK deposit, held more than 3 years. Parameter set in Analysis 5.
  The benchmark is cheap: about 0.2 % a year all-in over the long run. Any active strategy has
  to beat about 6.5 to 6.7 % net in the 7 % scenario with close to zero tax.
- **benchmark.py:** keep the active strategy's spread separate from the benchmark's; do not
  apply 0.02 % to strategy trades until Q-015 is answered.
- **Return over time:** benchmark row inputs: volatility about 15 %, maximum drawdown about
  58 %, long-run return 7.2 % USD and about 5 % CZK since 2000 (unhedged).
- **DIP:** for a user with taxable income, a DIP with a global ETF is a strong passive
  alternative (15 % deduction up front) if the money can be locked up; it strengthens the
  passive option in D1 for long-horizon money.

Questions for the user: (1) Is money in the project allowed to be locked up until age 60
(DIP), or must it stay liquid? This decides whether the DIP variant is relevant at all.
(2) Does the user have taxable income in the Czech Republic against which a DIP deduction
could be claimed? (Recorded here for the review; nothing personal goes into the repository.)

## Open questions

- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | Backtesting and data | D1, D5 | P2 | Should `tools/benchmark.py` get a separate half-spread (and fee) parameter for the benchmark ETF and for the active strategy, so that verified low benchmark costs are not applied to strategy trades? (Structure change, needs the user.)
- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | CZ regulation and taxes | D1, D7 | P2 | DIP providers that offer cheap UCITS ETF purchases (VWCE or similar) for small monthly contributions: fees, minimums, FX cost; is a DIP with a global ETF the best passive option for this user?
- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | Markets and products | D1, D2 | P3 | Verify that VWCE (or the fallback EUNL) is available at Trading 212 and through its API, and the cheapest all-world alternative (Amundi Prime All Country World, IE0003XJA0J9) from its official KID.

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Artefacts complete. Verified (seed = folder name): #1, #7, #10 (benchmark parameters) and
  random #3, #4: all confirmed live (VWCE factsheet, Deutsche Börse PDF, Trading 212 help
  centre, iShares page; the +0.08 pp a year average recomputed).
- Adopted into BENCHMARK.md and `benchmark.py` defaults: TER 0.14 %, fee 0 %, FX on deposit
  and withdrawal 0.15 %. Not adopted: the 0.02 % half-spread, because the tool applies one
  spread to both sides and the strategy-side spread is unverified (Q-015); the default stays
  0.05 %, which overstates the benchmark's cost slightly in favour of the active side.
- The two questions for the user (DIP lock-up, taxable income) were moved to DECISIONS.md.

## Sources

1. BlackRock, iShares Core MSCI World UCITS ETF USD (Acc), product page.
   https://www.ishares.com/uk/individual/en/products/251882/ishares-msci-world-ucits-etf-acc-fund ,
   data as of 9 Dec 2026, accessed 2026-12-10, official page (full text).
2. Vanguard, FTSE All-World UCITS ETF (USD) Accumulating, product page (UK professional).
   https://www.vanguard.co.uk/professional/product/etf/equity/9679/ftse-all-world-ucits-etf-usd-accumulating ,
   accessed 2026-12-10, official page.
3. Vanguard, factsheet "Vanguard FTSE All-World UCITS ETF (USD) Accumulating", 31 October 2026.
   https://fund-docs.vanguard.com/FTSE_All-World_UCITS_ETF_USD_Accumulating_9679_EU_INT_UK_EN.pdf ,
   accessed 2026-12-10, full text.
4. Vanguard, KIID IE00BK5BQT80 (English). https://fund-docs.vanguard.com/ie00bk5bqt80-en.pdf ,
   accessed 2026-12-10, full text (used only for the 0.14 % ongoing charge, which matches [3]).
5. MSCI, MSCI ACWI Index (USD) factsheet, data to 30 Nov 2026.
   https://www.msci.com/documents/10199/a71b65b5-d0ea-4b5c-a709-24b1213bc3c5 , accessed
   2026-12-10, full text.
6. Deutsche Börse, "ETF Facts and Figures 2025" (PDF created 12 Mar 2026).
   https://www.cashmarket.deutsche-boerse.com/resource/blob/4932298/70ee82844334678ac28f7e292854e05a/data/ETF-Facts-and-Figures-2025_en.pdf ,
   accessed 2026-12-10, full text.
7. ESMA, "Market Report: Costs and Performance of EU Retail Investment Products 2025",
   ESMA50-1949966494-4065, 3 March 2026.
   https://www.esma.europa.eu/sites/default/files/2026-03/ESMA50-1949966494-4065_Market_Report_-_Costs_and_Performance_of_EU_Retail_Investment_Products.pdf ,
   accessed 2026-12-10, full text.
8. Johnson, Bioy, Kellett, Davidson, "On The Right Track: Measuring Tracking Efficiency in
   ETFs", Morningstar ETF Research, February 2013.
   https://asiaapi.morningstar.com/ods_images/2013Feb_Measuring_Tracking_Efficiency.pdf ,
   accessed 2026-12-10, full text (publisher's own server).
9. Česká národní banka, daily FX fixing (denni_kurz.txt) for 29.12.2000, 30.11.2016,
   30.11.2026 and 09.12.2026. https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt?date=DD.MM.YYYY ,
   accessed 2026-12-10, official page.
10. Trading 212 Help Centre, "What are the fees in the Invest, ISAs, and SIPP?".
    https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs ,
    accessed 2026-12-10, official page.
11. Trading 212 Help Centre, "What is the FX fee? (Invest & Stocks ISA)".
    https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA ,
    accessed 2026-12-10, official page.
12. Trading 212 Help Centre, "What is a multi-currency account?".
    https://helpcentre.trading212.com/hc/en-us/articles/11669719976093 , accessed 2026-12-10,
    official page.
13. Act No. 586/1992 Coll., on Income Taxes, consolidated version 157 (valid 01.08.2026 to
    31.12.2026), zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586 , accessed
    2026-12-10, full text. Tax year 2026.

Leads not accessed:
- Amundi Prime All Country World UCITS ETF Acc (IE0003XJA0J9), official pages
  amundietf.de / amundietf.com (JavaScript-rendered or 404); only third-party pages showed
  "0.07 %" (not used).
- Broby and Spence (2020), "The tracking efficiency of physical and synthetic equity index
  ETFs", Journal of Index Investing 11(3) (pure.ulster.ac.uk and pureportal.strath.ac.uk: 403).
- Trading 212 instrument pages (trading212.com/trading-instruments: 403).
- Deutsche Börse per-ETF Xetra Liquidity Measure for VWCE (live.deutsche-boerse.com: values
  loaded by JavaScript).
- ČNB list of DIP providers (not opened).
