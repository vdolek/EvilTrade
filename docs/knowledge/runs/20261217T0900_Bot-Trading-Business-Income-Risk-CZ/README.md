# Business-income reclassification risk of an autonomous trading bot (CZ natural person)

- Run: 20261217T0900_Bot-Trading-Business-Income-Risk-CZ
- Status: complete
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-021   Decisions: D7, D1
- Research question: Can systematic, autonomous futures trading of a Czech natural person at 250 000 to 1 000 000 CZK (hundreds of trades a year, IBKR Ireland) be reclassified from § 10 other income to § 7 business income, and what would that do to income tax, social and health insurance and loss offsetting, compared with the time-tested buy and hold?
- Devil's advocate: no

This is research, not tax advice.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. The Income Tax Act (ITA) has no rule that turns own-account trading into business income
     by frequency alone. § 7 covers income from "samostatná činnost" (trade licence business,
     other business under a special law, independent professions); trading own money on an
     exchange through a licensed broker needs no trade licence and is not an investment service,
     so the default stays § 10(1)(b). Expected: reclassification risk **low but not zero**.
  2. The Financial Administration (GFŘ) itself uses a "soustavně, samostatně, vlastním jménem, na
     vlastní odpovědnost, za účelem dosažení zisku" test for crypto (§ 7 if met), so an analogous
     argument against a bot exists in official guidance; I expect no GFŘ text applying it to
     securities or futures, and no NSS judgment reclassifying an unregistered person's own-account
     trading into § 7.
  3. § 10 income does not create a social or health insurance base for an employee (the bases are
     tied to "samostatná výdělečná činnost", i.e. § 7 income). Expected: no insurance on § 10.
  4. If reclassified to § 7: social insurance about 29.2 % of 55 % of profit and health insurance
     13.5 % of 50 % of profit (2026 rules), plus minimum advances once OSVČ status arises (as a
     secondary activity next to employment, minimums mostly do not apply); in exchange, losses
     become carry-forward-able (5 years) and offsettable against other § 7 income. Net effect on a
     profitable bot: roughly +10 to +11 points of marginal levy on profit (about 15 % to 26 %
     effective), i.e. a few tenths of a point a year at realistic edges; on a losing or flat bot
     possibly a slight benefit (loss carry-forward). Expected: reclassification widens the D1 gap
     a little but does not change D1.
- Why this prior: run 20261210T0600 (reviewed) found case law where § 7 classification
  followed recording securities as business assets, and unrecorded trading stayed § 10;
  GFŘ crypto information (run 20261215T1800) contains the business test; general Czech
  doctrine that business = trade licence or special-law authorisation.
- What would refute or change it: an NSS or regional court judgment, a GFŘ instruction or a
  KV KDP minute that treats frequent or automated own-account trading of a natural person
  without a licence as § 7 income (or as "jiná samostatná činnost"); an ITA provision added
  since 2021 that defines samostatná činnost broadly enough; statutory wording in the insurance
  acts that charges § 10 income.
- Search plan:
  - Law texts (zakonyprolidi.cz): ITA § 7 (current version), § 10, § 4(1)(u) business-assets
    carve-out, § 34 losses; Act 589/1992 (social insurance premium) § 5b, § 9; Act 592/1992
    (health insurance premium) § 3a, § 3b; Act 155/1995 § 9 (who is OSVČ); Trade Licensing Act
    § 2, § 3 (what is a trade).
  - GFŘ: D-59 (to § 7, § 10), crypto information (business test), KV KDP minutes on trading
    and § 7 vs § 10; financnisprava.gov.cz.
  - Case law via DirectCase (NSS, regional courts, Constitutional Court): keywords "obchodování
    s cennými papíry soustavně § 7", "ostatní příjmy soustavnost", "jiná samostatná činnost
    obchodování", "deriváty podnikání fyzická osoba", "forex § 7".
  - Secondary: professional tax journals (dauc.cz, Daňová a hospodářská kartotéka, epravo,
    pravniprostor), ČSSZ and VZP pages on § 10 income.
  - Opposite answer: search explicitly for cases or guidance where trading (securities, forex,
    crypto, sports betting) of an unlicensed natural person WAS taxed as business income or where
    insurance was charged on § 10 income ("doměření pojistného ostatní příjmy", "neoprávněné
    podnikání obchodování akcie daň").
  - Calculation: `tools/benchmark.py` (and a small script in data/) to show the net effect of
    § 7 treatment versus § 10 on the bot-versus-benchmark comparison at 250 000 / 500 000 /
    1 000 000 CZK.

## TL;DR

For a Czech employee who runs an autonomous futures bot on his own money at a broker (IBKR
Ireland), the default classification stays § 10 "other income", and the risk that a tax office
reclassifies it as § 7 self-employment income is **low but not zero** (#1 to #9). The statute only
counts trade-licence business or other business "that needs a business authorisation" (#1), own-account
trading needs neither a trade licence nor an investment-firm licence as long as the bot is not
high-frequency trading in the legal sense (#3, #4), and the case law found kept unlicensed share trading
under § 10 (#10, #11). The real counter-risk is the Financial Administration's own guidance, which taxes
an activity run "soustavně, za účelem dosažení zisku, na vlastní účet a odpovědnost" under § 7 even
without a licence (#6, #7). If that were applied, the levy on yearly profit would rise from 15 % to about
37.8 % (tax plus social and health insurance, #13 to #15), which costs a bot with 0 to 15 % net gross return about 1.3 to 3.8
points of net yearly return (#17). § 10 income itself never carries social or health insurance (#14, #16).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | § 7 counts as self-employment income only agriculture, "příjem ze živnostenského podnikání", "příjem z jiného podnikání ..., ke kterému je potřeba podnikatelské oprávnění", partners' shares (para 1), and IP, rental of business assets and independent professions (para 2). Wording in force since 2015, version 157 valid 1 Aug to 31 Dec 2026. | [1], [4] | ITA § 7 odst. 1, 2; history from get_law | primary | high |
| 2 | § 10(1)(b) lists by type "příjmy z úplatného převodu ... 2. cenného papíru a 3. jiné věci" as other income, "pokud nejde o příjmy podle § 6 až 8 nebo § 9". | [1] | ITA § 10 odst. 1 písm. b) | primary | high |
| 3 | The Trade Licensing Act defines a trade as "soustavná činnost provozovaná samostatně, vlastním jménem, na vlastní odpovědnost, za účelem dosažení zisku a za podmínek stanovených tímto zákonem"; § 3 excludes the activities of licensed securities dealers but does not name own-account trading. | [2] | ŽZ § 2, § 3 odst. 3 písm. a), version 144 | primary | high |
| 4 | No investment-firm licence is needed for a "osoba obchodující na vlastní účet s investičními nástroji jinými než komoditními deriváty ..., nejde-li o 1. tvůrce trhu, 2. účastníka regulovaného trhu ..., 3. osobu provádějící algoritmické obchodování s vysokou frekvencí". HFT requires, among other things, co-location, proximity hosting "nebo vysokorychlostní přímý elektronický přístup". Commodity derivatives are outside this exemption. | [3] | ZPKT § 4b odst. 1 písm. d); § 2 odst. 1 písm. t), version 60 | primary | high |
| 5 | Civil Code: whoever "samostatně vykonává na vlastní účet a odpovědnost výdělečnou činnost živnostenským nebo obdobným způsobem se záměrem činit tak soustavně za účelem dosažení zisku" is an entrepreneur for that activity. | [4] | OZ § 420 odst. 1 | primary | high |
| 6 | GFŘ instruction D-59: "Za příjmy podle § 7 odst. 1 písm. c) zákona se také považují příjmy ze samostatné činnosti ve smyslu § 420 odst. 1 občanského zákoníku provozované bez příslušného podnikatelského oprávnění"; income from all dealings with assets put into business assets, "včetně příjmů z prodeje cenných papírů", is § 7. | [5] | D-59, Čl. II, K § 7 points 1, 2, p. 12 | primary-old (2022) | medium |
| 7 | GFŘ crypto information: decisive for § 7 or § 10 is whether the taxpayer runs the activity "soustavně, za účelem dosažení zisku, na vlastní účet a odpovědnost, tj. je podnikatelem ve smyslu § 420"; if not, it is § 10(1)(b) point 3. | [6] | č. j. 18809/22/7100-40050-205680, p. 13 | primary-old (2022) | medium |
| 8 | NSS (2018, citing 5 Afs 148/2006): a person running a long-term, independent, continuous activity without a trade licence did not run a trade; the income "nelze podřadit pod § 7 odst. 1 písm. b)" and forms a § 10 base (law in force to 31 Dec 2013). | [12] | 6 Afs 266/2017, para 20 (court reasoning, passage) | abstract (passage) | medium |
| 9 | NSS (2018) left open whether income can be business income without a licence when the activity materially matches a trade ("nepředjímá"), but said that stepping outside a licence while keeping continuity should not automatically turn income into § 10. | [13] | 7 Afs 232/2017, para 20 | primary-old (2018) | medium |
| 10 | Securities sales of a natural person in 2006 were § 10, not § 7(1)(c), because they were neither business under special laws nor securities recorded in business assets or tax records. | [17] | NSS 9 Afs 58/2012 (passage, court summary of the regional court's reasoning, complaint dismissed) | abstract (passage) | medium |
| 11 | NSS (2025): the tax authorities' view that for a licence holder "soustavnost, výše jimi získaného příjmu a způsob jeho použití" made painting sales a business: "Tento názor Nejvyšší správní soud nesdílí"; sales that are not business must be distinguishable from business sales. | [14] | 9 Afs 112/2024 (passages only; full text not opened, tool limit) | abstract (passage) | medium |
| 12 | Counter-evidence: NSS (2021) calls the dividing criterion between § 7 and § 10 the fact that § 10 income does not flow "ze soustavné činnosti"; § 10 incomes are usually occasional. | [15] | 4 Afs 277/2020, para 24 (passage) | abstract (passage) | medium |
| 13 | Social insurance of a self-employed person: 29.2 % of an assessment base of at least 55 % of the "dílčí základ daně z příjmů ze samostatné činnosti" (from 2024). | [7] | Act 589/1992 § 7 odst. 1 písm. e) bod 1; § 5b odst. 1, version 76 | primary | high |
| 14 | Health insurance: 13.5 % (§ 2) of 50 % of the § 7 partial tax base (§ 3a(1)); the minimum base does not apply to a person who is also an employee paying at least the employee minimum (§ 3a(3)(b)). | [8] | Act 592/1992 § 2 odst. 1, § 3a odst. 1, 3, version 64 | primary | high |
| 15 | Pension insurance of a secondary activity (employee) starts only when its tax base reaches the threshold ("rozhodná částka"), 111 736 CZK for 2025; minimum yearly base of a secondary activity 64 644 CZK in 2026 (61 464 CZK in 2025). | [10], [11] | ČSSZ table "Výše minimálních VZ OSVČ"; Přehled OSVČ 2025 instructions, ř. 25, ř. 27 | primary | high |
| 16 | A self-employed activity counts for social insurance only "pokud se příjmy ... považují podle zákona o daních z příjmů za příjmy ze samostatné činnosti" (§ 7); health and social bases are the § 7 partial tax base. Hence § 10 trading income carries no insurance. | [9], [7], [8] | Act 155/1995 § 9 odst. 3 (final clause), version 102; 589/1992 § 5b; 592/1992 § 3a | primary | high |
| 17 | Own calculation: levy on yearly profit 15 % (§ 10) versus 37.81 % (§ 7: 15 % + 16.06 % + 6.75 %). 10-year Monte Carlo, vol 20 %, 5-year loss carry-forward under § 7: net CAGR lower by 1.33 points at 0 % net gross return, 2.32 at 7 %, 2.83 at 10 %, 3.77 at 15 % (insurance always charged); with the 2025 pension threshold the gap shrinks at 250 000 CZK. Benchmark grid break-even (3 y, 7 % benchmark, 50 round trips, 500 000 CZK): 10.05 % (§ 10) versus 13.00 % (§ 7 proxy); 10.58 % versus 14.70 % at vol 20 %. | own | data/s7_vs_s10_output.txt, data/benchmark_grid.txt | own | low |
| 18 | Practice: a certified Czech tax adviser writes that buying and selling shares "není živností", that a continuous trader with no other main income "měl by" use § 7, but the Financial Administration is "velmi liberální" and he has not seen trading income classified as business in practice. | [18] | Suchan, "Zdanění cenných papírů pro pokročilé", section "Podnikatel x nepodnikatel", 2024 (updated 2026-06-02) | secondary | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. When could a bot be § 7 income?

There are three routes, in falling order of strength.

**(a) Business assets.** If the trading account or the instruments are recorded in the tax records
of an existing business, every gain is § 7 income (#6 point 1; NSS 2 Afs 45/2017 headnote, [16]; #10).
This route is fully in the user's hands: he has no trade licence for trading and must not book the
account in any business records. It also matters for the benchmark: securities in business assets
lose the 3-year exemption (ITA § 4(1)(u), run 20261210T0600, reviewed).

**(b) A licence is needed but missing.** § 7(1)(c) as worded since 2015 covers only business "ke
kterému je potřeba podnikatelské oprávnění" (#1). D-59 point 2 extends this to activity under § 420
"provozované bez příslušného podnikatelského oprávnění" (#6), which presupposes that an authorisation
is required. For own-account trading the two candidate authorisations both look unnecessary: the
Trade Licensing Act does not name it, and the one practitioner source found says it "není živností"
(#3, #18, low); the Capital Market Act exempts own-account dealing in non-commodity instruments unless
the person is a market maker, a venue member or an HFT trader (#4). A retail IBKR client with orders
routed through the broker has no co-location and no direct electronic access, so the HFT limb does
not apply. Two caveats: (i) **commodity futures** (gold, crude, grains) are outside the § 4b(1)(d)
exemption, and whether a private person's own-account trading is an "investment service ... poskytovaná
podnikatelsky" at all was not settled here (Inbox question); (ii) if a court held that systematic
trading is a free trade ("výroba, obchod a služby"), D-59 point 2 would then apply. No source found
says so.

**(c) The § 420 test alone.** The GFŘ crypto information applies the § 420 test directly, without
asking about a licence (#7). A bot that trades hundreds of times a year by design, for profit, on the
user's own account meets "soustavně", "samostatně", "na vlastní účet a odpovědnost" and "za účelem
dosažení zisku" literally. The weak element is "výdělečnou činnost živnostenským nebo obdobným
způsobem": managing one's own capital on an exchange is not dealing with customers. The NSS line
before 2014 kept unlicensed continuous activity in § 10 (#8), the 2014 Civil Code made that line
less certain (#9 leaves it open), and the newest NSS decision found (2025) rejected frequency and
amount of income as enough to make sales a business (#11). Against this, NSS 4 Afs 277/2020 calls
continuity the dividing criterion between § 7 and § 10 (#12); that case concerned an independent
profession, not asset sales, and § 10(1)(b) defines asset sales by type, not by occasionality (#2).

**Assessment.** Low risk for this user (employee, own money, broker account, no licence, no
business records, no customers), because route (a) is avoidable, route (b) needs a licence
requirement that no source supports for non-commodity futures, and route (c) is official guidance
for crypto that has not, in any decision found, been applied to securities or futures. It is not
zero: the § 420 test is in GFŘ guidance, the bot's design (continuous, automated, profit-seeking,
with infrastructure) fits its words better than a buy-and-hold investor does, and the stakes grow
with account size, which raises the incentive to audit. A "low" here is an inference (own, low
confidence) and cannot be turned into a probability. The asymmetry matters: a tax office would only
argue § 7 in a profitable year, where it adds insurance; in a loss year § 7 would help the user
(loss carry-back 2 and forward 5 periods, § 34(1); losses offset other § 7 to § 10 bases, § 5(3)),
but the user cannot choose § 7 without accepting route (c) for all years.

### 2. What § 7 would change

| Item | § 10 (default) | § 7 (if reclassified) |
|------|----------------|-----------------------|
| Income tax | 15 % of the yearly net gain of the derivatives kind; loss ignored, no carry-forward | 15 % of profit; loss carried back 2 / forward 5 years, offsets § 7 to § 10 bases |
| Social insurance | none (#16) | 29.2 % of 55 % of profit = 16.06 % of profit (#13), only if the yearly base reaches the secondary-activity threshold (111 736 CZK for 2025, #15); then a minimum base of 64 644 CZK (2026) |
| Health insurance | none (#16) | 13.5 % of 50 % = 6.75 % of profit, no minimum for an employee (#14) |
| Expenses | acquisition price and fees | also data, hardware, internet; or 40 % lump sum (§ 7(7)(d)) on proceeds, which for futures is irrelevant |
| Records and filings | tax return | tax records (§ 7b), yearly reports to ČSSZ and the health insurer, advances |
| Effect on profit | 15 % | about 37.8 % of profit (insurance is not deductible, and gives some pension value) |

Penalties and late-payment interest on back-assessed tax and insurance would come on top; not
quantified here.

### 3. Effect on the bot-versus-benchmark comparison

`tools/benchmark.py --grid --round-trips 50 250 --accounts 250000 500000 1000000
--active-small-sales-exemption 0`, all other parameters at the BENCHMARK.md defaults (TER 0.14 %,
half spread 0.02 %, FX 0.15 %, time test 3 years), once with `--tax-rate 0.15` (§ 10) and once with
`--tax-rate 0.3781` as a crude § 7 proxy (data/benchmark_grid.txt). The tool applies the rate to the
active side yearly; it has no carry-forward and also changes the 1-year benchmark row, so only the
3-year rows are used. At a 7 % benchmark, 3 years, 500 000 CZK, 50 round trips: break-even gross
return 10.05 % (§ 10) versus 13.00 % (§ 7 proxy), 20.1 versus 26.0 bps per round trip; with
volatility 20 %: 10.58 % versus 14.70 %. At 0 %, 4 % and 10 % benchmark returns the gap is 0 to 2.5,
1.7 to 3.3 and 4.3 to 5.0 points (deterministic to volatile, 3 years). The own Monte Carlo with
carry-forward (data/s7_vs_s10_sim.py) gives a net CAGR loss of 1.3 to 3.8 points a year for net gross
returns of 0 to 15 % (#17). The account size matters only through the pension threshold: at
250 000 CZK a 7 % year often stays below 111 736 CZK of profit, so the gap there is about 1.0 point
rather than 2.3.

**Conclusion.** Reclassification would widen the gap of D1 by roughly as much again as Czech tax
already costs an active strategy (about 1.2 points, run 20261215T1800, reviewed). It does not change
the direction of D1 (no active bot beats buy and hold for this user, medium), because the bots that
fail do so before this levy. It matters only if a bot is ever found that beats buy and hold by a
few points.

### 4. Counter-arguments and limitations

- The strongest case against "low risk": GFŘ's § 420 test (#7) is written generally and a 2022
  instruction (#6) treats unlicensed § 420 activity as § 7. A future GFŘ statement on algorithmic
  trading could settle it against the user at any time; Czech law offers no binding ruling for
  income classification (not verified in this run).
- Case law is thin: the clearest § 10 cases concern 2006 facts (#10) or pre-2014 law (#8); the 2025
  NSS case concerned paintings and a licence holder (#11), and was read from passages only.
- The 23 % tax band (§ 16) was not modelled; at a high combined income it raises both regimes.
- The pension value of social contributions and possible sickness-insurance benefits reduce the
  true cost of § 7 somewhat; not quantified.
- The Monte Carlo uses normal returns and does not model a final liquidation or the 20 % stop.

### 5. Deviations from the pre-registration

The prior (low but not zero; no insurance on § 10; about 10 points more levy on profit) was
confirmed in direction but the § 7 levy is larger than pre-registered: about 22.8 points on top of
15 % (social 55 % base from 2024 at 29.2 %, health 50 % at 13.5 %), not 10 to 11. Two findings
were not expected: the GFŘ D-59 instruction (#6) extends § 7(1)(c) to unlicensed § 420 activity,
which is a stronger counter-argument than the crypto text alone; and the Capital Market Act
exemption excludes commodity derivatives (#4). The full text of NSS 9 Afs 112/2024 could not be
opened (tool rate limit), so it is used from passages only.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 § 7(1)(c) wording | ITA v157 raw text (zakonyprolidi.cz), re-grepped 2026-12-17 | matches word for word | none |
| #6 D-59 K § 7 point 2 | D-59 PDF, pdftotext lines 641 to 651 | matches word for word | none |
| #16 insurance only on § 7 income | Act 155/1995 v102 § 9(3), final clause, re-grepped | matches word for word | none |
| Confidence caps | all rows against PROTOCOL 4.3 | case-law passages capped at medium (`abstract`); GFŘ texts from 2022 `primary-old` medium; own calculation low; practitioner source low | #8, #10, #11, #12 set to medium (not high) |

Extra counter-evidence search: "koordinační výbor KDP obchodování s deriváty forex fyzická osoba
soustavně podnikání § 7" and a vector search of NSS case law for reclassification of trading,
crypto, forex or betting income from § 10 to § 7 (search log lines 14 and 16): no decision or KV KDP
minute that reclassified own-account trading was found. Result: conclusion unchanged.

## Implications for EvilTrade

- **D7 (tax setup): unchanged lean, new rules for an autonomous bot.** Stay a non-business natural
  person under § 10: no trade licence for trading, never record the trading account or its
  instruments in any business or tax records, keep the bot account separate from the buy-and-hold
  holdings (so no security of the benchmark can be argued to be business assets), keep employment as
  the main income, trade only through a broker (no co-location, no direct market access, no market
  making), and avoid commodity futures until Q (Inbox 2) is answered. § 10 income carries no social
  or health insurance (high).
- **D1: unchanged.** A § 7 reclassification would cost a profitable bot about 1.3 to 3.8 points a
  year more (low, own calculation); it widens the gap but does not flip the lean.
- **Benchmark model:** the review may add a "§ 7 reclassification" stress row (levy 37.81 % on yearly
  profit, carry-forward) to BENCHMARK.md; this run does not edit it.
- Questions for the user: None.

## Open questions

- 2026-12-17 | 20261217T0900_Bot-Trading-Business-Income-Risk-CZ | CZ regulation and taxes | D7, D2 | P2 (the overlay proposed by run 20261217T0600, unreviewed, includes gold and crude micro futures) | Does own-account trading of commodity futures (gold, crude, grains) by a Czech natural person through a broker require an investment-firm authorisation, given that ZPKT § 4b(1)(d) excludes commodity derivatives from the own-account exemption, or is a private person's own-account dealing not an investment service "poskytovaná podnikatelsky" at all (ZPKT § 4(1), MiFID II Art. 2(1)(d) and (j), ESMA Q&A)? A licence requirement would also open the D-59 route to § 7 income.
- 2026-12-17 | 20261217T0900_Bot-Trading-Business-Income-Risk-CZ | CZ regulation and taxes | D7 | P3 (P2 before any live bot above 250 000 CZK) | Before a live autonomous bot starts, should the user get a written opinion of a Czech tax adviser (or check for a KV KDP submission) on § 10 versus § 7 for algorithmic futures trading, and is any binding advance ruling available for income classification?

## Sources

1. Zákon č. 586/1992 Sb., o daních z příjmů, version 157 (valid 1 Aug to 31 Dec 2026), zakonyprolidi.cz, https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-17, official page (law text).
2. Zákon č. 455/1991 Sb., živnostenský zákon, version 144 (valid 24 Jul to 31 Dec 2026), https://www.zakonyprolidi.cz/cs/1991-455, accessed 2026-12-17, official page.
3. Zákon č. 256/2004 Sb., o podnikání na kapitálovém trhu, version 60 (valid 1 Sep to 31 Dec 2026), https://www.zakonyprolidi.cz/cs/2004-256, accessed 2026-12-17, official page.
4. Zákon č. 89/2012 Sb., občanský zákoník, § 420 (valid from 1 Jan 2014), via DirectCase get_law (https://www.directcase.ai/app/laws/cz?code=sb_2012_89&path=section:420); ITA § 7(1) wording history via the same tool, accessed 2026-12-17, official law text.
5. GFŘ, Pokyn č. GFŘ-D-59, č. j. 75325/22/7100-10111-702407, https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf, accessed 2026-12-17, full text.
6. GFŘ, Informace k daňovému posouzení transakcí s kryptoměnami, č. j. 18809/22/7100-40050-205680, https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Info_kryptomeny_GFR.pdf, accessed 2026-12-17, full text.
7. Zákon č. 589/1992 Sb., o pojistném na sociální zabezpečení, version 76, https://www.zakonyprolidi.cz/cs/1992-589, accessed 2026-12-17, official page.
8. Zákon č. 592/1992 Sb., o pojistném na veřejné zdravotní pojištění, version 64, https://www.zakonyprolidi.cz/cs/1992-592, accessed 2026-12-17, official page.
9. Zákon č. 155/1995 Sb., o důchodovém pojištění, version 102, https://www.zakonyprolidi.cz/cs/1995-155, accessed 2026-12-17, official page.
10. ČSSZ, Výše minimálních vyměřovacích základů OSVČ, https://www.cssz.cz/vyse-minimalnich-vymerovacich-zakladu-osvc, accessed 2026-12-17, official page.
11. ČSSZ, Pokyny k vyplnění přehledu o příjmech a výdajích OSVČ za rok 2025, https://eportal.cssz.cz/documents/20122/35805/OSVC_2025_Pokyny+k+vypln%C4%9Bn%C3%AD.pdf/97c07bf3-e0ac-53eb-de4a-fc0892ff4fea, accessed 2026-12-17, full text.
12. NSS, 6 Afs 266/2017 of 18 Jul 2018, https://www.directcase.ai/app/d/cz_cs_nss/101548, accessed 2026-12-17, passages (abstract only).
13. NSS, 7 Afs 232/2017 of 18 Sep 2018, https://www.directcase.ai/app/d/cz_cs_nss/102234, accessed 2026-12-17, full text.
14. NSS, 9 Afs 112/2024 of 4 Feb 2025, https://www.directcase.ai/app/d/cz_cs_nss/152935, accessed 2026-12-17, passages (abstract only).
15. NSS, 4 Afs 277/2020 of 23 Feb 2021, https://www.directcase.ai/app/d/cz_cs_nss/112553, accessed 2026-12-17, passages (abstract only).
16. NSS, 2 Afs 45/2017 of 31 Jan 2018 (headnote), https://www.directcase.ai/app/d/cz_cs_nss/99616, accessed 2026-12-17, abstract only.
17. NSS, 9 Afs 58/2012 of 21 Feb 2013, https://www.directcase.ai/app/d/cz_cs_nss/85012, accessed 2026-12-17, passages (abstract only); same reasoning in KS Ústí n. L. 59 Af 32/2011, https://www.directcase.ai/app/d/cz_cs_nss/60445.
18. Stanislav Suchan (certified tax adviser, per his "O mně" page), "Zdanění cenných papírů pro pokročilé", danesestandou.cz, published 2024-08-26, modified 2026-06-02, https://danesestandou.cz/zdaneni-cennych-papiru-pro-pokrocile/, accessed 2026-12-17, full text (practitioner site).

Leads not accessed: full text of NSS 9 Afs 112/2024 (tool rate limit; try nssoud.cz); explanatory
memorandum to the 2015 wording of ITA § 7(1)(c); the ČSSZ secondary-activity threshold for 2026
(only the 2025 value was opened); ESMA Q&A on own-account dealing by private persons.
