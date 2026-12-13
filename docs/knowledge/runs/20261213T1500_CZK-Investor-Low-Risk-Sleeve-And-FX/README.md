# Low-risk sleeve and currency choice for a CZK investor

- Run: 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX
- Status: complete
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-030, Q-045   Decisions: D2, D1
- Research question: For a CZK-based investor at Trading 212, which instruments can hold the low-risk part of a static or partial mix (CZK money-market or short bond UCITS, EUR money-market, cash interest), and does currency hedging (CZK- or EUR-hedged world ETF) lower risk at an acceptable cost compared with unhedged VWCE?
- Devil's advocate: no
- Length: about 3 700 words from TL;DR to Sources, mostly the 17-row Key findings table and the source list; not split because the sleeve and the hedging question share one data set and feed one decision (the low-risk part of a D1 mix).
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

## TL;DR
For a Czech resident, Trading 212 (entity Trading 212 Markets Ltd) pays interest on uninvested
cash in the Invest account, gross of Cyprus tax, held at banks or, with consent, in qualifying
money-market funds (#1 to #3); the CZK rate itself could not be read from a primary page this
run. No CZK money-market or CZK bond UCITS ETF was found; EUR money-market ETFs are cheap
(0.10 %, #6) but are a poor low-risk sleeve for a CZK investor: in 2001 to 2026 an EUR
money-market position measured in CZK returned about 0 % a year with an 18.6 % drawdown, against
2.4 % a year and no drawdown for CZK cash (#7). Currency hedging does not lower risk: an
approximate CZK-hedged world index had the same volatility over 2001 to 2026, higher
volatility and deeper drawdowns after 2009 (2011, 2020, 2022), because the koruna weakens when
world equities fall (#13, #14, #15). The hedged version earned more in the past only because
the koruna appreciated (#14), which is a currency bet, not risk reduction. Keep VWCE unhedged;
hold the low-risk part as CZK cash at Trading 212 (or a CZK fund outside it, #8), not in EUR.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Czech residents' accounts are with Trading 212 Markets Ltd (Cyprus). | [1] | Help centre 12933782261917, "Entities and associated countries" (updated 2026-12-12) | primary | high |
| 2 | Uninvested cash in the Invest account earns interest, paid daily, no minimum; it is held in banks, and in qualifying money-market funds (QMMFs) only with the client's express consent; rates follow central-bank rates but are "at our discretion"; current rates are on the Terms and Fees page or in the app. | [2], [3], [4] | Articles 40012724261661, 40012428081949, 15475153380637 (updated 2026-12-03 / 12-13) | primary | high |
| 3 | For Trading 212 Markets Ltd clients not resident in Cyprus, interest is "paid to you gross" with no Cyprus withholding; the country of residence may tax it. | [5] | Article 15472255836957, section "Trading 212 Markets Ltd." | primary | high |
| 4 | Custody has migrated from Trading 212 Markets Ltd to Trading 212 EU GmbH ("the sole provider of the custody services"); investor compensation is 90 % up to EUR 20 000 under both the German EdW (EU GmbH) and the Cyprus ICF (Markets Ltd). | [6], [2] | Article 38272842804765 (2026-11-10); 40012724261661 "If Trading 212 fails" | primary | high |
| 5 | The Invest account holds CZK and EUR (among 13 currencies); Pies hold cash in the primary currency; interest eligibility "may differ from currency-holding eligibility". | [7] | Article 11669719976093 | primary | high |
| 6 | EUR money-market ETFs cost 0.10 % a year: Amundi EUR Overnight Return (FR0010510800) 0.10 %, no transaction costs; Amundi Smart Overnight Return (LU1190417599, tracks compounded €STR) 0.10 %. | [8], [9] | KIDs, "Composition of costs" (28/04/2026; 26/11/2026) | primary | high |
| 7 | An EUR money-market sleeve held by a CZK investor (1-month Euribor minus 0.10 %, converted to CZK) returned −0.09 % a year 2001-01 to 2026-11 (vol 5.1 %, max drawdown 18.6 %) against 2.37 % (vol 0.6 %, no drawdown) for CZK cash at the CZ 1-month rate; a 70/30 world-equity mix had max drawdown 43.1 % with the EUR sleeve and 39.1 % with CZK cash; after mid-2009 12.6 % vs 10.4 %. | own, [12] | `data/sleeve.txt` | own | low |
| 8 | A CZK alternative outside Trading 212: Conseq "iKonto PRO úroky" CZK open-ended fund (a special fund, not a money-market fund): ongoing costs 0.69 % plus 0.03 % transaction costs a year, no entry or exit fee, redeemable at any time. | [10] | KID 19. 2. 2026, "Skladba nákladů" | primary | high |
| 9 | Interest on a non-business account is § 8(1)(c) capital income; "úroky z vkladů na účtech neuvedených v písmeni c)" fall under § 8(1)(g); neither has a holding-period or 100 000 CZK exemption (those apply to security sales under § 4(1)(t),(u), run 20261213T0300). | [11] | ZDP § 8(1)(c), (g), version 157 | primary | high |
| 10 | An employee taxed through an employer with a tax declaration need not file a return if their other income under § 7 to § 10 (not exempt, not withheld) is at most 20 000 CZK. | [11] | ZDP § 38g(2), version 157 | primary | high |
| 11 | Short rates in November 2026: CZ 1-month money market 4.02 %; 1-month Euribor 2.47 %; US 3-month T-bill 4.12 %. A CZK cash sleeve currently yields about 1.5 points more than an EUR one before FX. | [12] | Eurostat irt_st_m 2026-11; ECB FM series 2026-11; FRED TB3MS 2026-11-01 | primary | high |
| 12 | The only CZK-hedged world equity ETF found: KBC's bluesphere World Equity UCITS ETF CZK Hedged (IE000YC7FPB6, ticker BSWC), listed on Euronext Amsterdam in CZK since 16 April 2026; TER 40 bps; tracks Solactive GBS Developed Markets Large & Mid Cap (no emerging markets); fund net assets $12.4 million. | [13], [14] | Press release 15 Apr 2026, p. 1; HANetf page "Key Information", "Listings" | primary | high (facts); availability at Trading 212 not verified |
| 13 | Approximate CZK-hedged MSCI ACWI net (local-currency return plus CZK minus foreign 1-month rate, TER 0.40 %) vs unhedged in CZK (OCF 0.14 %), month end: 2001 to 2026 CAGR 7.44 % vs 4.90 %, volatility 13.97 % vs 13.99 %, max drawdown 50.5 % vs 57.4 %; after mid-2009 12.15 % vs 11.99 %, volatility 12.77 % vs 11.68 %, max drawdown 19.7 % vs 15.6 %. Hedged drawdowns were deeper in the GFC (50.5 vs 46.5), 2011 (17.3 vs 12.4), 2020 (19.7 vs 13.3) and 2022 (19.0 vs 14.7), shallower in 2001 to 2003 (38.1 vs 51.0) and the 2025 tariff shock (5.6 vs 12.8). An EUR-hedged version held in CZK was no better (after 2009: 10.20 %, max drawdown 24.5 %). | own, [12] | `data/hedge_w06.txt` (w_usd 0.6; `hedge_w10.txt` with 1.0 gives the same picture) | own | low |
| 14 | The koruna moves against world equities: correlation of local-currency equity returns with USD/CZK changes −0.36 (2001 to 2026), −0.49 (after 2009); the hedged index's past advantage came from koruna appreciation (currency return of the index basket in CZK −1.95 % a year 2001 to 2026, −1.52 % in the last 10 years) plus a carry of +0.68 to +1.22 points; carry now about +0.56 points. | own, [12] | `data/hedge_w06.txt`, `data/carry.txt` | own | low |
| 15 | Peer-reviewed: the US dollar, euro and Swiss franc "have moved against world equity markets" (1975 to 2005), so risk-minimising equity investors should hold them; for a country whose currency falls with equities (Canada) "full hedging is actually riskier than no hedging at all". | [15] | Abstract; Introduction | peer-reviewed | medium |
| 16 | Cheapest all-world UCITS ETF found (Q-045): Amundi Prime All Country World Acc (IE0003XJA0J9, USD class) 0.07 % management and operating costs plus 0.05 % estimated transaction costs, against VWCE's 0.14 % OCF; index Solactive GBS Global Markets Large & Mid Cap. Saving about 0.07 points a year before spread and tracking difference. | [16], [17] | KID 09/12/2026, "Composition of costs"; run 20261210T1500 row 1 | primary | high (fees); low (net saving) |
| 17 | `benchmark.py --project`, CZK-hedged ETF as a "strategy" (pessimistic / base / optimistic 5.3 / 7.3 / 9.25 % against 7 %): 2 000 CZK after 10 years 3 329 / 4 019 / 4 812 CZK against 3 867 CZK; the outcome is driven by EUR/CZK and USD/CZK drift, not by risk reduction. | own | `data/projection_hedged.txt` | own | low |

Every row has its excerpt in `data/sources.md` (own rows point to their output files).

## Analysis

### What can hold the low-risk sleeve (Q-030, part 1)
Run 20261213T0300 (unreviewed) modelled the safe part of a static mix as a CZK money-market fund
with an assumed 0.30 % fee, or as broker cash with taxed interest, and noted that availability
was unverified. Three kinds of instrument are reachable:

1. **CZK cash at Trading 212.** The user's existing account can hold CZK and pays daily interest
   on uninvested cash (#2, #5), gross of Cyprus tax (#3). Cash sits at banks, or in QMMFs if the
   user opts into the interest-sharing programme (#2); Trading 212's own risk article lists
   credit and liquidity risk for QMMFs. Protection if Trading 212 fails is 90 % up to EUR 20 000
   (#4), far above the user's sizes. Two gaps: (a) the CZK rate is published only on the Terms
   and Fees page and in the app, and the page returned 403 to every plain request, so the rate is
   **unverified** (an affiliate site printed 3.00 % in September 2026, not usable as evidence);
   the help centre says rates follow central-bank rates at Trading 212's discretion (#2), so
   expect something below the 4.02 % money-market rate (#11). (b) Interest is § 8 income with no
   exemption (#9) and nothing is withheld (#3); see tax below.
2. **EUR money-market ETFs** (Amundi EUR Overnight Return and similar, 0.10 %, #6). They count as
   securities, so their sale falls under § 10 with the 3-year and 100 000 CZK exemptions. But for
   a CZK investor they are a currency position: 2001 to 2026 they lost the whole interest to the
   koruna's appreciation and fell up to 18.6 % (#7), and today EUR rates are about 1.5 points
   below CZK rates (#11). In a 70/30 mix the EUR sleeve deepened the worst drawdown in both
   sub-periods (#7). The EUR sleeve did rise a little in some crashes (EUR/CZK correlates
   negatively with local equity returns, −0.22 to −0.45, `hedge_w06.txt`), but not enough to pay
   for its own volatility.
3. **CZK funds outside Trading 212.** No CZK money-market or CZK government bond UCITS ETF was
   found (search log #9, #10). Czech managers sell CZK short-term funds as domestic mutual funds,
   e.g. Conseq iKonto PRO úroky at 0.72 % a year all-in (#8), which needs a second provider and a
   Czech-fund account. Their units are securities, so they keep the § 4(1) exemptions, but the fee
   eats most of the tax advantage at these sizes: on a 30 000 CZK sleeve at 4 % interest the
   15 % tax is about 180 CZK a year, the fund's fee about 216 CZK (own arithmetic). Czech bank
   savings accounts (interest withheld at 15 %) are the other obvious option; no specific bank
   was checked, by design (marketing pages, rates change weekly).

**Tax nuance (low confidence, own reading).** § 38g(2) frees an employee who has signed a tax
declaration at the employer from filing a return when their other income under § 7 to § 10 is at
most 20 000 CZK (#10). Interest on a 30 000 CZK sleeve is about 1 200 CZK a year, so for such
a user the Trading 212 interest would in practice not be taxed. Whether the user fits is a
personal fact that is not recorded here; non-exempt trading gains count towards the same
20 000 CZK. Whether Trading 212 interest is § 8(1)(c) or (g) does not change the rate.

### Does hedging lower risk? (Q-030, part 2)
The own calculation (#13) approximates a monthly rolled forward hedge by covered interest
parity and blends the foreign rate as 60 % US T-bill and 40 % Euribor (a crude stand-in for the
ACWI currency mix; with 100 % US the numbers barely move, `hedge_w10.txt`). Results:

- Over the whole sample volatility is the same (13.97 % vs 13.99 %). After 2009, when risk-off
  episodes were brief, the hedged series was **more** volatile (12.8 % vs 11.7 %) and its worst
  drawdown deeper (19.7 % vs 15.6 %). The koruna fell in each sell-off of 2008, 2011, 2020 and
  2022 and cushioned the unhedged investor (#13, #14).
- The two exceptions were dollar-specific: 2001 to 2003 (dollar bear market) and the 2025 tariff
  shock, when the dollar fell with US equities. So hedging protects against a falling dollar, not
  against a world equity crash.
- This matches the peer-reviewed result that the dollar and euro are equity hedges for most
  investors and that, where the home currency falls with equities, full hedging raises risk
  (#15). The koruna behaves like the Canadian dollar in that paper, more strongly against USD
  than against EUR (#14).
- **Return**: the hedged index beat the unhedged one by about 2.5 points a year over 2001 to
  2026 and 2.8 points over the last 10 years (#13). That came from the koruna's appreciation
  (−1.95 % a year currency return of the basket, #14) and a positive carry, not from lower risk.
  Forward-looking, uncovered interest parity says the expected currency return is about zero
  and the carry is about +0.56 points today, minus 0.26 points of extra TER (#12, #14), so the
  expected difference is roughly +0.3 points with a wide range driven by EUR/CZK and USD/CZK
  (#17). Real appreciation of the koruna (convergence) may continue or not; that is a bet the
  research cannot price.
- **The product**: the only CZK-hedged ETF found (#12) is six months old, very small
  ($12.4 million, a closure risk), developed markets only, 0.40 % TER, listed in CZK on Euronext
  Amsterdam; its availability, spread and tracking at Trading 212 are unverified. EUR-hedged
  world ETFs exist but hedge into EUR and leave EUR/CZK risk, and did worse than both in the
  calculation (#13).

Verdict: currency hedging is not a cheaper way to cut drawdown; it removes one of the few
natural hedges a CZK investor has. If the user wants lower drawdown, the static mix or the
partial overlay of run 20261213T0300 (unreviewed) are the tools, with the safe part in CZK.

### Q-045
The cheapest all-world fund found is Amundi Prime All Country World at 0.07 % (#16), half of
VWCE's 0.14 %. The saving is about 0.07 points a year (70 CZK a year on 100 000 CZK); its index
leaves out small caps, the fund launched in June 2024 (third-party pages, not verified), and its
Xetra spread and availability at Trading 212 were not checked. Not worth changing the benchmark
for; a candidate if Trading 212 lists it and its Xetra spread is comparable.

### Strategy evidence checklist (PROTOCOL 4.4)
Hedging is not a strategy with a claimed edge, but the user asked whether it is a better risk
tool, so the checklist is answered briefly.
1. Sample: MSCI ACWI net, month end, 2001-01 to 2026-11, CZK, EUR, USD and local currency;
   hedge approximated, not a real fund. 2. No out-of-sample test; two sub-periods reported.
3. Costs: TER 0.40 % vs 0.14 %; hedging transaction costs and forward spreads not modelled
   (would make hedging look worse). 4. Not applicable (no published edge claimed). 5. The
   qualitative result agrees with [15]; no replication of the numbers. 6. One approximation,
   two foreign-rate weights; trial count 2. 7. BSWC is a UCITS ETF with a Czech registration
   (source [14] lists "Czech Republic" under registrations); Trading 212 availability unknown. 8. Feasible at all sizes,
   no minimum. 9. Benchmark: same expected return within about ±2 points a year driven by FX;
   risk not lower. 10. Return over time (#17): pessimistic / base / optimistic 5.3 / 7.3 / 9.25 %
   gross against the 7 % scenario; 2 000 CZK after 10 years 3 329 / 4 019 / 4 812 against
   3 867; 100 000 CZK 155 568 / 183 310 / 214 566 against 193 358 (the 100 000 CZK rows are
   distorted by the tool's forced yearly switch, which breaks the 100 000 CZK limit; in real use
   a hedged ETF would be held, not switched). Range derived from the carry (+0.56), the TER gap
   (−0.26) and FX drift of −2.0 to +1.95 % a year (the full-sample koruna trend). Grid
   (`data/grid.txt`, 1 round trip, 7 %): break-even 6.87 % (1 year) and 6.88 % (3 years) gross,
   i.e. about 687 bps per round trip of required gross return for a 1-switch strategy.

### Counter-arguments and limitations
- The hedged series is synthetic. Real hedged share classes have a hedging cost beyond the rate
  differential and monthly rebalancing slippage; that would only strengthen the verdict.
- 26 years contain few independent crashes; the koruna's behaviour could change (for example
  euro adoption would remove EUR/CZK risk and leave only USD/CZK; a CNB floor as in 2013 to 2017
  would change crash behaviour). The 2025 episode shows that a dollar-led crash favours hedging.
- The interest rate at Trading 212 is unverified; if it is far below CZK money-market rates, a
  CZK fund or a bank account becomes the better sleeve despite its fee.
- Monthly data hide intra-month drawdowns; the comparison is like for like, so the ranking holds.

### Deviations from the pre-registration
- The prior was confirmed on the main points: no CZK money-market or bond ETF; CZK cash
  interest at Trading 212 is the simplest sleeve; hedging does not reduce risk; Amundi cheaper
  than VWCE (0.07 %, inside the expected 0.07 % to 0.10 %).
- Refuted in part: a CZK-hedged world ETF **does** exist (KBC BSWC, April 2026), outcome (c)
  in the refutation list was tested and not met (risk not lower, product small and new).
- Not foreseen: EUR money-market ETFs are worse than expected for a CZK investor (about
  0 % return over 26 years, 18.6 % drawdown), not a "0.1 to 0.3 point" difference; and the custody
  migration to Trading 212 EU GmbH (#4).
- Not done: Trading 212 instrument availability and the CZK rate (site blocked); Schmittmann (IMF)
  and the DNB working paper (not accessible).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 Interest paid gross to non-Cyprus residents | Help centre 15472255836957 (API, 2026-12-13 15:12) | Word for word: "your interest will be paid to you gross, and you will be exempt from any withholding tax in Cyprus." | None |
| #1 Czech residents under Trading 212 Markets Ltd | Help centre 12933782261917 | Confirmed (Czech Republic in the Markets Ltd list) | None |
| #12 BSWC TER | HANetf page | "TER 40 bps" confirmed | None |
| #8 Conseq fund fee | KID PDF | "0,69 % z hodnoty Vaší investice za rok" confirmed | None |
| Calculations #7, #13, #14 | Re-ran `carry.py` and `sleeve.py` from the data folder | Identical output | None |

Confidence caps: help-centre and KID rows are `primary`, dated within 12 months, so high for facts
of record; #15 is a single peer-reviewed paper, capped at medium; own calculations low; #16 net
saving low (spread unknown). Extra counter-evidence search (log #22): "is the koruna a safe
haven?" found only sell-side commentary saying the koruna weakens in emerging-market sell-offs,
consistent with the calculation; no primary evidence that a CZK investor lowers equity risk by
hedging. An earlier counter-search (#19) found no small-open-economy study supporting hedging of
foreign equity; a DNB working paper reported as finding no significant equity risk reduction
could not be opened.

## Implications for EvilTrade
- **D2 (products):** keep unhedged VWCE (or EUNL) as the equity part. Do not add currency-hedged
  ETFs as a risk tool. For a static or partial mix (D1 alternatives, U-9), the low-risk part
  should be **CZK**, not EUR: first choice CZK cash with interest inside the existing Trading 212
  account (no second provider, no FX, daily liquidity), second choice a CZK short-term fund or a
  bank account if Trading 212's CZK rate turns out low. EUR money-market ETFs only if the user
  wants an EUR position on purpose.
- **D1 / run 20261213T0300:** its "broker cash" variant is the realistic one; its money-market
  fund variant needs a CZK fund at about 0.7 % a year, not 0.3 %. The static mix's cost estimate
  therefore stays about the same (cash variant) or rises slightly (fund variant).
- **D7:** interest is § 8 income without exemption, paid gross; at these sizes it may fall under
  the 20 000 CZK no-filing threshold of § 38g(2) for an employee (low confidence).
- **D4 / counterparty:** the custody of Trading 212 clients' instruments has moved to Trading 212
  EU GmbH (German EdW scheme, same 90 % up to EUR 20 000), while Czech accounts are still opened
  with Trading 212 Markets Ltd; reviewed run 20261211T1800 assumed Markets Ltd and the Cyprus ICF.
  No change to the conclusion (both schemes have the same cap), but INDEX.md's wording may need
  a note.
- **Benchmark:** unchanged. The Amundi all-world fund saves about 0.07 points a year; not worth a
  change now.
- Questions for the user: None that block. Optional: the user can read the CZK interest rate on
  the "Interest on cash" screen of the Trading 212 app; a later run could use it.

## Open questions
- 2026-12-13 | 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX | Platforms and fees | D1, D2 | P2 | What CZK interest rate does Trading 212 pay on uninvested cash for Trading 212 Markets Ltd clients, and is it paid on cash inside Pies or AutoInvest? The Terms and Fees page returned 403; decides whether broker cash or a CZK fund holds the low-risk sleeve of a static mix.
- 2026-12-13 | 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX | Risk management | D4 | P3 | After the custody migration to Trading 212 EU GmbH, which compensation scheme (Cyprus ICF or German EdW) covers a Czech client's instruments and cash, and does the split between account entity and custodian change anything in a Trading 212 failure?
- 2026-12-13 | 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX | CZ regulation and taxes | D7 | P3 | Is foreign broker interest (Trading 212, paid gross) § 8(1)(c) or (g) income, and does the § 38g(2) 20 000 CZK no-filing rule make it effectively untaxed for an employee with a tax declaration? Small amounts, but it decides how the bot's tax record treats the cash sleeve.
- 2026-12-13 | 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX | Markets and products | D2 | P3 | Is Amundi Prime All Country World (IE0003XJA0J9, 0.07 %) available at Trading 212 on Xetra, and are its Xetra spread and tracking difference close to VWCE's? Remaining part of Q-045.

## Sources
1. Trading 212, help centre "What are the supported countries?" (12933782261917), updated 2026-12-12, https://helpcentre.trading212.com/hc/en-us/articles/12933782261917, accessed 2026-12-13, official page (raw API body).
2. Trading 212, "Where is my cash held and how is it protected?" (40012724261661), updated 2026-12-03, https://helpcentre.trading212.com/hc/en-us/articles/40012724261661, accessed 2026-12-13, official page.
3. Trading 212, "How is interest on my cash calculated and paid?" (40012428081949), updated 2026-12-03, https://helpcentre.trading212.com/hc/en-us/articles/40012428081949, accessed 2026-12-13, official page.
4. Trading 212, "How can I start earning interest on my cash?" (15475153380637), updated 2026-12-13, https://helpcentre.trading212.com/hc/en-us/articles/15475153380637, accessed 2026-12-13, official page.
5. Trading 212, "Do I have to pay taxes on the earned interest on cash?" (15472255836957), updated 2026-10-19, https://helpcentre.trading212.com/hc/en-us/articles/15472255836957, accessed 2026-12-13, official page.
6. Trading 212, "Which of my instruments are still held in custody by Trading 212 Markets Ltd.?" (38272842804765), updated 2026-11-10, https://helpcentre.trading212.com/hc/en-us/articles/38272842804765, accessed 2026-12-13, official page.
7. Trading 212, "What is a multi-currency account?" (11669719976093), updated 2026-12-03, https://helpcentre.trading212.com/hc/en-us/articles/11669719976093, accessed 2026-12-13, official page.
8. Amundi Asset Management, KID Amundi EUR Overnight Return UCITS ETF Acc (FR0010510800), 28/04/2026, https://www.amundietf.com/pdfDocuments/kid-priips/FR0010510800/ENG/DEU, accessed 2026-12-13, full text.
9. Amundi Luxembourg, KID Amundi Smart Overnight Return UCITS ETF Acc (LU1190417599), 26/11/2026, https://www.amundietf.com/pdfDocuments/kid-priips/LU1190417599/ENG/DEU, accessed 2026-12-13, full text.
10. Conseq Funds, KID iKonto PRO úroky, otevřený podílový fond, CZK (CZ0008477841), 19. 2. 2026, https://www.conseq.cz/getmedia/8ff87cee-e2a5-40a1-9a90-52bbd43faa41/260219-PRIIPS-iKonto-pro-uroky-opf-CZK_1.pdf.aspx?ext=.pdf, accessed 2026-12-13, full text.
11. Act No. 586/1992 Coll. on income taxes, consolidated version 157, https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-13, full text.
12. Eurostat irt_st_m (CZ 1-month rate); ECB Data Portal FM.M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA; FRED TB3MS; MSCI index level service (MSCI ACWI net, code 892400, CZK/EUR/USD/LOC), URLs in `data/fetch_data.sh`, accessed 2026-12-13, data (MSCI raw data not stored, MSCI terms).
13. KBC Group, press release "KBC Asset Management enters Europe's rapidly growing ETF market with unique CZK-hedged ETF", 15 April 2026, URL in `data/sources.md`, accessed 2026-12-13, full text.
14. HANetf / KBC Asset Management, fund page BSWC bluesphere World Equity CZK Hedged ETF, https://hanetf.com/fr/fund/bswc-bluesphere-world-equity-czk-hedged-etf/, accessed 2026-12-13, official page.
15. Campbell, J. Y., Serfaty-de Medeiros, K., Viceira, L. M. (2010), "Global Currency Hedging", Journal of Finance 65(1), 87–121; author's accepted manuscript at Harvard DASH, https://dash.harvard.edu/server/api/core/bitstreams/7312037c-7829-6bd4-e053-0100007fdf3b/content, accessed 2026-12-13, full text (accepted manuscript).
16. Amundi Ireland, KID Amundi Prime All Country World UCITS ETF Acc (IE0003XJA0J9), 09/12/2026, https://www.amundietf.com/pdfDocuments/kid-priips/IE0003XJA0J9/ENG/DEU, accessed 2026-12-13, full text.
17. Run [20261210T1500_Benchmark-ETF-Definition](../20261210T1500_Benchmark-ETF-Definition/README.md) (reviewed), Key findings row 1.

Leads not accessed: Trading 212 Terms and Fees page (https://www.trading212.com/terms, 403;
holds the CZK interest rate and instrument search); Campbell et al. NBER w13088 (403, replaced
by DASH copy); Schmittmann, "Currency Hedging for International Portfolios", IMF WP/10/151
(403); Berggrun, "Currency Hedging for a Dutch Investor", DNB Working Paper 054 (repository copy
410); DWS/Xtrackers EUR Overnight Rate Swap KID (page JS-rendered, KID URL 404).
