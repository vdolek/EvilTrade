# EU retail products and minimum position sizes

- Run: 20261210T1200_EU-Retail-Products-Min-Size
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-008   Decisions: D2 (also touches D3, D4)
- Research question: Which products can an EU retail client legally and practically trade (UCITS and non-UCITS ETFs under PRIIPs, shares, CFDs, futures and micro futures, options, crypto under MiCA), and what are their minimum position sizes relative to a 2 000 CZK account?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. US-domiciled ETFs are in practice not sold to EU retail clients because their issuers
     publish no PRIIPs KID; UCITS ETFs and single shares (including US shares) are available.
     With fractional shares (Trading 212, XTB, IBKR) a 2 000 CZK account can hold ETFs and
     shares in any size down to about EUR 1.
  2. CFDs are available to retail, but only under the ESMA measures that the ČNB made
     permanent: leverage caps of 30:1 (major FX) down to 2:1 (crypto), 50 % margin close-out
     per account, negative balance protection, standard loss warning. Minimum sizes are small
     (fractions of a lot), so CFDs fit 2 000 CZK technically, at high loss base rates.
  3. Futures, even micro futures (CME Micro E-mini, Eurex micro index futures), have a
     notional of several thousand to tens of thousands of USD/EUR and a margin of several
     hundred to a few thousand USD/EUR per contract. They do not fit 2 000 or 5 000 CZK at
     all, and at 50 000 to 100 000 CZK one contract would mean a notional leverage of
     roughly 5 to 15 times the account.
  4. Listed options have a multiplier of 100 (US equity options) and are reachable for EU
     retail mainly at IBKR; one contract usually costs more than a 2 000 CZK account in
     premium or margin, and options require an appropriateness test.
  5. Crypto spot is legal for retail; MiCA authorisation of service providers applies from
     30 Dec 2024 with national transitional periods ending at the latest 1 July 2026, so
     since then a Czech resident should use a MiCA-authorised CASP. Minimum order sizes are
     tiny (a few EUR).
  Expected overall answer: at 2 000 to 5 000 CZK the only unleveraged instruments that fit
  are fractional shares and ETFs and crypto spot; CFDs fit only with leverage; futures and
  options do not fit until well above the scale-up range, if at all.
- **Why this prior:** general knowledge of PRIIPs, ESMA product intervention, CME/Eurex
  contract specs and MiCA, and the 09:00 run (unreviewed) which found fractional shares at
  Trading 212 and IBKR.
- **What would refute or change it:** an official route by which EU retail can buy
  US-domiciled ETFs (e.g. KID published, or execution-only exemption); a futures contract
  listed on a regulated exchange and accessible via a candidate broker with margin below
  about 5 000 CZK (e.g. new "nano" or small micro contracts); ČNB or ESMA rules that changed
  CFD leverage limits after 2019; MiCA transition in CZ ending later than expected or a
  candidate venue not authorised; minimum order sizes or fractional-share limits that make a
  2 000 CZK ETF position impractical.
- **Search plan:** EUR-Lex (PRIIPs Reg. 1286/2014 Art. 13, MiCA Reg. 2023/1114 Art. 143,
  MiFID II product governance), ESMA (CFD product intervention, ESMA register of CASPs,
  MiCA transitional periods list), ČNB (CFD measure, MiCA transition, CASP licences), CME
  and Eurex contract specifications and margin pages, broker help pages (IBKR, Trading 212,
  XTB) only for their own product and minimum-size facts. Key terms: "KID US ETF retail
  PRIIPs", "Micro E-mini contract specifications", "Eurex micro futures", "Micro Bitcoin
  futures", "MiCA transitional period Czech", "fractional shares minimum order".
  **Opposite-answer searches:** "US ETF EU retail without KID" / "elective professional"
  routes; "smallest futures contract retail Europe margin" (nano / micro / event contracts);
  "options KID exchange-traded retail EU" to see whether options are in fact easy.

## TL;DR

At 2 000 to 5 000 CZK only three product types can be held in a sensible size: fractional
UCITS ETFs and shares, spot crypto through a MiCA-authorised provider, and leveraged CFDs.
US-domiciled ETFs are blocked for EU retail clients because their issuers publish no KID.
UCITS ETFs and shares are "non-complex" and need no appropriateness test. CFDs are capped
at 30:1 to 2:1 leverage, a 50 % margin close-out and negative balance protection. Futures do
not fit: one Micro-DAX contract had a notional of about 636 000 CZK on 10 Dec 2026, 318 times
a 2 000 CZK account and 6 times a 100 000 CZK one. The new CME E-nano futures may come close
at 50 000 to 100 000 CZK, but this run could not verify their EU retail availability or
margins. Listed options are more open than expected, because the OCC publishes KIDs in
Czech. But one short-dated Micro-DAX call cost about 2 300 to 5 600 CZK, so a single option
is the whole test account. For D2 the realistic universe of the test account is fractional
UCITS ETFs and shares, plus optionally spot crypto. That is the same universe the benchmark
lives in.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | A person selling a PRIIP must give a retail investor the KID "in good time before" the investor is bound. A PRIP is an investment whose repayable amount depends on assets "not directly purchased" by the investor, so directly held shares are outside, while ETFs, options, futures and CFDs are PRIIPs. | [1], [2] | PRIIPs Art. 13(1), Art. 4(1); IBKR FAQ, first section | primary-old (consolidated text of 09.01.2024) | medium |
| 2 | IBKR must "block trading in a PRIIP if a KID is not available". Issuers of US ETFs "usually do not create KIDs", so EEA retail clients "do not have access". IBKR lists three alternatives: European-domiciled equivalents, CFDs on most large US ETFs (with KID), or reclassification as a professional client. | [2] | "Special case" and alternatives paragraphs | primary (broker's own terms, read 2026-12-10) | high |
| 3 | Elective professional status needs at least two of: 10 significant transactions per quarter over four quarters, a portfolio above "EUR 500 000", or at least one year in a relevant professional position in the financial sector. | [17] | MiFID II Annex II, Section II.1 | primary-old (OJ text 2014, not the consolidated version) | medium |
| 4 | Execution-only without an appropriateness test is allowed for shares admitted to trading and for "shares or units in UCITS". For other products, such as derivatives and CFDs, the firm must assess appropriateness from the client's knowledge and experience. | [17] | MiFID II Art. 25(3), 25(4)(a)(i), (iv) | primary-old | medium |
| 5 | Czech CFD rules for retail: initial margin of at least 3.33 % (major FX), 5 % (major indices including DAX, S&P 500, EURO STOXX 50, and gold), 10 % (other indices and commodities), 20 % (shares) and 50 % (crypto); close-out when equity falls below half of the initial margin; negative balance protection; no inducements; a risk warning. These match ESMA's 30:1 to 2:1 limits. | [3], [4] | ČNB measure 25. 7. 2019, point 1, point 2(d), Annex I; ESMA PR 27/03/2018 | primary-old | medium (with #6 for current application) |
| 6 | XTB (CZ) shows for the DE40 index CFD "Marže 5 %" and "Pákový efekt 20" on 2026-12-10, consistent with the 2019 rule still being applied. XTB's minimum trade size is "0.01 lot". | [5], [13] | DE40 instrument box; "Minimum Transaction Size" | primary (broker's own terms) | high |
| 7 | Micro-DAX futures (FDXS) have a contract value of "EUR 1" per index point and are cash-settled. Mini-DAX has EUR 5, DAX EUR 25. The Dec 2026 contract settled at "26,029.00" (10 Dec snapshot). | [6] | Contract specifications table; quote table | primary | high |
| 8 | So one Micro-DAX contract had a notional of about 636 000 CZK (at EUR 24.450). That is 318 times a 2 000 CZK account, 12.7 times 50 000 CZK and 6.4 times 100 000 CZK. Even the smallest Eurex DAX future cannot be held unleveraged at any of the user's account sizes. | [6], [11], own calc | `data/min_sizes.txt` | own (recomputes primary inputs) | high |
| 9 | CME announced E-nano equity index futures (S&P 500, Nasdaq-100, Russell 2000, Dow) at "one-tenth the size of Micro E-mini futures", to launch "on August 24, pending regulatory review" (2026). | [9] | Press release, subtitle and first paragraph | primary (issuer press release) | high for the announcement; launch itself not verified |
| 10 | Assuming a Micro E-mini multiplier of USD 5 and an S&P 500 level of 6 000 to 7 000 (both unverified here), one E-nano S&P contract would be about 67 000 to 79 000 CZK notional: 1.3 to 1.6 times a 50 000 CZK account, below one times 100 000 CZK, but still 34 to 39 times a 2 000 CZK account. | own calc | `data/min_sizes.txt` | own | low |
| 11 | Options are PRIIPs and need a KID. OCC publishes KIDs for the options and futures it clears, including a Czech version. IBKR accepts English or Czech KIDs for Czech residents. So US-listed options are in principle open to Czech retail clients. | [8], [16] | OCC KID page, first paragraph and language list; IBKR KID FAQ, product list and language table | primary | high (with #2) |
| 12 | Micro-DAX options (ODXS) are worth "EUR 1" per index point. On 10 Dec 2026 the 18 Dec 2026 calls were quoted 223.50 / 228.00 (strike 25 850, near the money) and 89.00 / 92.50 (strike 26 200). Buying one costs about 5 575 or 2 262 CZK at the ask, and the bid-ask spread is 2.0 % and 3.9 % of the premium. | [7], [11], own calc | Contract values table; call quote table; `data/min_sizes.txt` | primary (dated snapshot) + own | high |
| 13 | Trading 212: "Most instruments" on Invest can be traded fractionally with no extra fee besides the 0.15 % FX fee where applicable. Limit and stop orders for fractions must be set in shares, and fractions "can't" be transferred to another broker. | [10] | Help-centre article, sections "Which instruments", "How to place", "Pros and cons", "Fees" | primary | high |
| 14 | MiCA: crypto service providers working under earlier national law could continue "until 1 July 2026". The ČNB confirms the transition ended then. It lists 11 authorised domestic providers; providers authorised in other member states may serve Czech clients. Providers "are not required" to run an appropriateness questionnaire. | [14], [15] | MiCA Art. 143(3); ČNB press release 19. 10. 2026 | primary | high ([14] and [15] agree) |
| 15 | Kraken's "Buy Crypto" minimum is "1 unit of currency" (EUR, USD and others). | [12] | Minimums article | primary | high |
| 16 | Tax effect by product, using the placeholder cost parameters: with no exemption for derivatives and CFDs, the 1-year break-even of a 2 000 CZK strategy at 12 round trips rises from 10.07 % to 11.21 % gross (7 % scenario). From about 50 000 CZK upwards the difference disappears, because active securities trading loses the 100 000 CZK exemption anyway. | own calc, `tools/benchmark.py` | `data/benchmark_grid.txt` | own | low (placeholder costs) |

Every row has its excerpt in `data/sources.md`.

## Analysis

**What the user can buy, by product.** Under EU rules, product access depends on two
regulatory gates and a size gate. The first gate is PRIIPs (#1, #2). Every packaged product
(ETF, option, future, CFD) needs a KID. Directly held shares do not. US-domiciled ETFs fail
this gate because their issuers do not produce KIDs. Brokers such as IBKR therefore block them
for retail clients. The second gate is MiFID II appropriateness (#4). UCITS ETFs and listed
shares are non-complex and can be bought execution-only. Derivatives and CFDs need a
knowledge and experience test, and CFDs also carry the ČNB/ESMA restrictions (#5). The third
gate is the minimum economic size of one unit, which this run quantified (#8, #10, #12):

| Product | Smallest unit (10 Dec 2026) | Fits 2 000 to 5 000 CZK? | Fits 50 000 to 100 000 CZK? |
|---------|-----------------------------|--------------------------|------------------------------|
| UCITS ETF, share (fractional) | about EUR 1 | yes, unleveraged | yes |
| Spot crypto (MiCA provider) | about EUR 1 | yes, unleveraged | yes |
| CFD | 0.01 lot at XTB; margin 3.33 % to 50 % | yes, but only with leverage of up to 20 times on indices | yes |
| Micro-DAX future | about 636 000 CZK notional | no (318 times) | no (6 to 13 times) |
| E-nano S&P 500 future | about 67 000 to 79 000 CZK (assumed) | no (14 to 39 times) | borderline (0.7 to 1.6 times), if available to EU retail |
| Micro-DAX option (8 days) | 2 300 to 5 600 CZK premium | one option is the whole account | possible, but 2 to 4 % spread on the premium |

**Why this matters for D2.** The only instruments that let a 2 000 CZK account hold
positions without leverage are fractional securities and spot crypto. They are the instruments
the benchmark uses, so a bot on them competes on the benchmark's home ground: the same assets,
plus trading costs. Leveraged products bring no new market; they amplify exposure and
add a cost the 09:00 run (unreviewed, run 20261210T0900_Broker-Costs-API) did not price: the
overnight financing on CFDs. They also lose the Czech exemptions. In the 06:00 run (unreviewed,
run 20261210T0600_CZ-Tax-Trading-Gains), derivatives and CFDs get neither the time test nor
the 100 000 CZK exemption. #16 shows this matters only for the smallest accounts, because an
active securities strategy above 50 000 CZK loses the exemption through turnover anyway. The
base rate for the CFD route is poor: 74 to 89 % of retail CFD accounts lose money (ESMA, [4];
the same figure appears in the 03:00 run).

**Futures.** Futures would be the cleanest leveraged instrument (exchange-traded, central
clearing, no broker-set financing spread). But Eurex's smallest DAX contract is far too
large (#8). The E-nano contracts (#9) are the strongest counter-evidence to the prior. At
50 000 to 100 000 CZK one contract would mean leverage near 1 to 1.6 times, a size a cautious
bot could hold. Three things remain unverified: whether the contracts launched as announced,
whether CME publishes a KID so that EU retail brokers can offer them, and their margins and
per-contract fees, which matter more for a small contract. Even then, one contract is the
minimum step. A 50 000 CZK account could hold either 0 or about 1.5 times its value, which
is position sizing without resolution.

**Options.** The prior expected options to be hard to reach. That was wrong on access
(#11): OCC KIDs exist in Czech and IBKR accepts them. The obstacle is size and cost (#12).
One short-dated, near-the-money Micro-DAX call costs more than a 2 000 CZK account. The
bid-ask spread alone is 2 to 4 % of the premium per side, before commissions. This run did
not check US options premiums. One US equity option normally covers 100 shares, but this was
not verified in this run.

**US ETFs.** The only routes to US-domiciled ETFs are CFDs (leveraged, no tax exemption,
financing cost) or professional status (#3). The user would plausibly meet only the trading
frequency criterion, and only by trading heavily. Professional status also removes retail
protections. Neither route is worth taking: UCITS equivalents cover the same indices.

**Counter-arguments and limitations.**
- The PRIIPs and MiFID II texts read here are the 2024 consolidated version and the 2014 OJ
  version. The EU Retail Investment Strategy proposes amendments. A search found no adopted
  change that removes the KID requirement, but its 2026 status was not verified (search log
  #40). The broker page [2], read today, still blocks US ETFs, and that is the operative fact.
- The ČNB CFD measure dates from 2019. No repeal was found (search log #38), and XTB's 2026
  page applies the 5 % index margin. Confidence stays medium for the rule text.
- Exchange margins for Micro-DAX and E-nano futures, CME contract specifications, and the
  lot value of XTB CFDs were not accessible (see Leads). The futures conclusion rests on
  notional value, not margin. A margin of a few percent would let a 50 000 CZK account
  *open* a Micro-DAX contract. It would still carry about 13 times leverage on the account.
- The option quotes are a single 15-minute-delayed snapshot of one expiry. Longer expiries
  cost more, deep out-of-the-money options less.
- Fractional shares are a broker-internal arrangement. Trading 212 fractions cannot be
  transferred, and limit and stop orders must be sized in shares (#13). Whether the Trading 212 API
  supports fractional quantities was not checked here.

**Strategy evidence checklist (PROTOCOL 4.4):** not applicable. This run assesses access and
size, not the profitability of a strategy.

**Deviations from the pre-registration.** Hypothesis parts 1 (US ETFs blocked, fractional
UCITS available), 2 (CFD rules) and 5 (MiCA transition ended 1 July 2026) were confirmed.
Part 3 was confirmed for Eurex micro futures. It is challenged at the scaled account sizes by
the CME E-nano launch, which was not part of the prior. Part 4 was wrong on access (OCC KIDs
make US options available), but right on size. Planned sources that could not be read: CME
(blocked from this container) and margin tables (interactive pages). The futures part
therefore relies on notional value only. The planned search "elective professional" was
answered from the MiFID II text instead of a regulator Q&A.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 US ETFs blocked for EEA retail at IBKR | [2], rendered again | quote matches word for word | none |
| #5 CFD margins 3.33 % / 5 % / 10 % / 20 % / 50 % | [3], PDF downloaded again | Annex I lines a) and d) match | none |
| #7 Micro-DAX EUR 1 per point | [6], fetched again | table row "Micro-DAX® Futures / EUR 1 / 1 / EUR 1" matches | none |

Extra counter-evidence search: "Retail Investment Strategy PRIIPs amendment KID 2026" (search
log #40). It found no adopted change that would open US ETFs or drop the KID. Added as a
limitation and an Inbox question. Confidence caps were checked against PROTOCOL 4.3. Law texts
older than 12 months (#1, #3, #4, #5) are capped at medium. Own calculations with unverified
inputs (#10, #16) are low. #8 and #12 only recompute primary inputs and keep high.

## Implications for EvilTrade

- **D2 (market and product):** for the 2 000 to 5 000 CZK test account, the realistic product
  set is fractional UCITS ETFs and shares, optionally spot crypto with a MiCA-authorised
  provider. CFDs are technically possible, but they add leverage, financing cost, a 74 to
  89 % retail loss base rate and no tax exemption. They should not be the default. Futures and
  options do not fit the test account. Suggested lean for the review: *non-leveraged
  securities (fractional UCITS ETFs and shares), crypto spot as an optional second market;
  no CFDs, futures or options in the test phase*. Confidence medium: the access rules are
  medium (older law texts), the size facts are high.
- **D3 (horizon):** product choice does not unlock intraday leverage at the test size
  without CFDs. An intraday bot on fractional securities trades the benchmark's own assets
  and pays the spread on each trade (Q-015).
- **D4 (platform):** fractional trading with no minimum fee points to Trading 212 (and XTB,
  whose API is gone, per the 09:00 run). For a futures route at the scaled size, IBKR is the
  only candidate seen so far.
- **Benchmark:** `data/benchmark_grid.txt` gives the full `--grid` for 12 and 50 round trips,
  both with the derivatives setting (`--active-small-sales-exemption 0`) and with the default
  securities setting. Every other parameter is a BENCHMARK.md placeholder. At 7 % and 1 year
  the break-even is 10.07 % (securities) or 11.21 % (derivatives) gross at 2 000 CZK and
  12 round trips (84 or 93 bps per round trip). It is 22.61 % for both at 50 round trips and
  5 000 CZK or more. The derivative penalty matters only below the 100 000 CZK turnover
  limit.
- Note for the review (not a research claim): `benchmark.py --help` crashes with
  `ValueError: unsupported format character ','`, because a help string contains a bare `%`.
- Questions for the user: None.

## Open questions

- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Markets and products | D2, D3 | P2 | Did the CME E-nano equity index futures launch, does CME publish a PRIIPs KID for them so that IBKR offers them to EU retail clients, and what are their exchange margin, IBKR margin and all-in cost per contract?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Platforms and fees | D2 | P2 | What is the overnight financing cost of index and share CFDs at XTB and IBKR for a Czech retail client, and how does a 1-year CFD position compare with holding the UCITS ETF after financing and tax?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Infrastructure | D4 | P2 | Does the Trading 212 Public API accept fractional quantities (market and limit orders) for UCITS ETFs and shares, and with what minimum order value?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Markets and products | D2 | P3 | Has the EU Retail Investment Strategy amended PRIIPs or MiFID II in a way that changes retail access (KID format, US ETFs, execution-only) from 2027?

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Artefacts complete: pre-registration identical to the start commit, search log with
  opposite-answer searches, quote archive, self-check.
- Verified (seed = folder name): #2, #5, #14 (D2) and random #6, #9: all confirmed live
  (IBKR page rendered with a browser).
- The `benchmark.py --help` crash noted here was fixed by the review.

## Sources

1. Regulation (EU) No 1286/2014 (PRIIPs), consolidated text 09.01.2024, EUR-Lex.
   https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014R1286-20240109 ,
   accessed 2026-12-10, full text.
2. Interactive Brokers, "PRIIPs Regulation", knowledge base (undated).
   https://ibkb.interactivebrokers.com/node/2993 , accessed 2026-12-10, official page.
3. ČNB, Opatření obecné povahy ohledně produktové intervence ve vztahu k rozdílovým smlouvám,
   25. 7. 2019, č.j. 2019/080564/CNB/560.
   https://www.cnb.cz/export/sites/cnb/cs/legislativa/.galleries/opatreni_obecne_povahy/oop_rozdilove_smlouvy_20190725.pdf ,
   accessed 2026-12-10, full text.
4. ESMA, "ESMA agrees to prohibit binary options and restrict CFDs to protect retail
   investors", press release, 27/03/2018.
   https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors ,
   accessed 2026-12-10, full text.
5. XTB (CZ), DE40 instrument page. https://www.xtb.com/cz/indexy/de40 , accessed 2026-12-10,
   official page.
6. Eurex, Micro-DAX® Futures (FDXS), product page with specifications and delayed quotes.
   https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Futures-2615490 , accessed
   2026-12-10, official page.
7. Eurex, Micro-DAX® Options (ODXS), product page.
   https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Options-3371520 , accessed
   2026-12-10, official page.
8. The Options Clearing Corporation, "Key Information Documents".
   https://www.theocc.com/company-information/documents-and-archives/key-information-documents-english ,
   accessed 2026-12-10, official page.
9. CME Group, "CME Group to Expand Retail Access to Four Leading Benchmarks with E-nano Equity
   Index Futures Launch on August 24", press release via PR Newswire, 3 Aug 2026.
   https://www.prnewswire.com/news-releases/cme-group-to-expand-retail-access-to-four-leading-benchmarks-with-e-nano-equity-index-futures-launch-on-august-24-302840903.html ,
   accessed 2026-12-10, full text (issuer's distribution channel; cmegroup.com not reachable).
10. Trading 212 Help Centre, "Can I trade with fractional shares?"
    https://helpcentre.trading212.com/hc/en-us/articles/9511997937437-Can-I-trade-with-fractional-shares ,
    accessed 2026-12-10, official page.
11. ČNB, central bank exchange rate fixing, 09 Dec 2026 #236.
    https://www.cnb.cz/en/financial-markets/foreign-exchange-market/central-bank-exchange-rate-fixing/central-bank-exchange-rate-fixing/daily.txt ,
    accessed 2026-12-10, official page.
12. Kraken Support, "Overview of deposit and trade minimums".
    https://support.kraken.com/articles/360001389303-overview-of-cryptocurrency-minimums ,
    accessed 2026-12-10, official page.
13. XTB, "Minimum Transaction Size". https://www.xtb.com/en/education/minimum-transaction-size ,
    accessed 2026-12-10, official page.
14. Regulation (EU) 2023/1114 (MiCA), OJ text, EUR-Lex.
    https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1114 , accessed
    2026-12-10, full text.
15. ČNB, "MiCA: Three months after the transitional period for crypto-asset service providers
    ends, new applications are up, but the risks of investing in crypto-assets remain", press
    release, 19. 10. 2026.
    https://www.cnb.cz/en/cnb-news/press-releases/MiCA-Three-months-after-the-transitional-period-for-crypto-asset-service-providers-ends-new-applications-are-up-but-the-risks-of-investing-in-crypto-assets-remain/ ,
    accessed 2026-12-10, official page.
16. Interactive Brokers, "Key Information Documents (KID)", knowledge base.
    https://ibkb.interactivebrokers.com/node/4718 , accessed 2026-12-10, official page.
17. Directive 2014/65/EU (MiFID II), OJ text as published, EUR-Lex.
    https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32014L0065 , accessed
    2026-12-10, full text (not the consolidated version).
18. Interactive Brokers, micro futures page.
    https://www.interactivebrokers.com/en/trading/micro-futures-comparison.php , accessed
    2026-12-10, official page.

Earlier runs used (unreviewed): 20261210T0300_Retail-Trader-Base-Rates,
20261210T0600_CZ-Tax-Trading-Gains, 20261210T0900_Broker-Costs-API.

**Leads not accessed:**
- CME Group contract specifications for Micro E-mini and E-nano futures, CME margins, and CME
  "PRIIPs Options Products" page (https://www.cmegroup.com/..., connection refused from this
  container).
- Eurex micro futures factsheet (https://www.eurexchange.com/resource/blob/2615554/.../micro_factsheet_en.pdf, HTTP 503)
  and Eurex Clearing initial margin parameters (interactive calculator).
- IBKR futures margin tables (interactive wizard, no static table reached).
- XTB "Specifikační tabulka finančních nástrojů" (lot value of index CFDs).
- S&P Dow Jones Indices S&P 500 level (page did not render).
