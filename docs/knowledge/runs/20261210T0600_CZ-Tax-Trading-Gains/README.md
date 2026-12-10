# Czech tax on trading gains of a natural person (tax years 2026 and 2027)

- Run: 20261210T0600_CZ-Tax-Trading-Gains
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-003   Decisions: D7
- Research question: How are trading gains of a Czech natural person taxed per product type (shares and ETFs, derivatives and CFDs, FX, crypto) in tax years 2026 and 2027: time test, small-sales exemption, loss offsetting, record keeping?
- Devil's advocate: no

Law read: Act No. 586/1992 Coll. (Income Tax Act, "ITA"), consolidated version 157 valid
1 Aug 2026 to 31 Dec 2026 (tax year 2026) and the published future version 158 valid from
1 Jan 2027 (tax year 2027), both on zakonyprolidi.cz, checked 2026-12-10. Section numbers below
refer to the ITA unless stated otherwise. This is research, not tax advice.

## TL;DR

For a non-business natural person, gains from selling shares, ETFs and crypto-assets are
"other income" under s. 10, taxed at 15 % (23 % only on the part of the total tax base above
36 times the average wage). They are exempt if held more than 3 years, or if the **gross sale
proceeds** of that kind stay at or below 100 000 CZK in the year. The 100 000 CZK limit is a
cliff on turnover, not on profit, so any active strategy at 50 000 CZK or more loses it after
two round trips, and a 2 000 CZK account after 50. Derivatives and CFDs get neither
exemption. Losses can only be netted against gains of the same kind in the same year. They
cannot be carried forward and cannot reduce salary or other income. The only rule change for
tax year 2027 that matters here is a higher threshold for having to file a return. Tax adds
roughly one percentage point to the gross return a short-term strategy needs to beat the ETF
benchmark. Costs remain the dominant hurdle.

## Key findings

| # | Claim | Source | Location in source | Confidence |
|---|-------|--------|--------------------|------------|
| 1 | Income from the sale ("úplatný převod") of a security, and of "another thing", by a non-business natural person is "other income" (ostatní příjmy). | [1] | s. 10(1)(b) points 2 and 3 | high |
| 2 | Time test, securities: income from the sale of a security is exempt if the period between acquisition and sale exceeds "dobu 3 let". It does not apply to securities held in business assets (until 3 years after the business ends). | [1] | s. 4(1)(u) | high |
| 3 | Small-sales exemption, securities: sale proceeds are exempt "pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč". The test is the **sum of gross proceeds**, not the gain. | [1] | s. 4(1)(t) | high |
| 4 | Crypto-assets (except e-money tokens) have the same two exemptions: proceeds up to "100000 Kč" per year, and a holding period over "3 let". Time-test exempt crypto income above "40000000 Kč" per year is taxable pro rata. | [1], [7] | s. 4(1)(zj), (zk), s. 4(3); KV 625, section 1 | high |
| 5 | The 40 000 000 CZK cap on time-test exempt income from **securities and shares** was removed from 1 Jan 2026 (it still applies to crypto). Tax year 2025 keeps the old rule. | [3], [1] | Act 360/2025, Art. VI point 5; Art. VII point 1; s. 4(3) as consolidated | high |
| 6 | Crypto: the exemptions apply from 15 Feb 2025 to all crypto-assets, including those bought earlier, and pre-2025 holding time counts toward the 3 years. "Crypto-asset" is read through MiCA (Reg. (EU) 2023/1114). The GFŘ (General Financial Directorate) answered "Souhlas se závěry předkladatele". | [7] | KV 625/30.04.25, sections 2.1.1, 2.2.1.1 to 2.2.1.2, "Stanovisko GFŘ" | high (GFŘ position; not a court ruling) |
| 7 | Financial derivatives: "Příjem z obchodování s finančními deriváty není od daně z příjmů osvobozen"; it is income under s. 10(1)(b) point 3. | [8] | Q&A answer, 25 May 2017 | medium (reputable secondary source, older than 12 months) |
| 8 | Derivatives under s. 10(1)(b) are explicitly excluded from the general 50 000 CZK exemption for small "other income". | [1] | s. 10(3)(a) | high for the rule; whether CFDs fall under (b) depends on finding 7 |
| 9 | Within s. 10, expenses (the purchase price of a security, plus transaction costs and trading-venue fees) reduce income. If a kind of income shows a loss, "k rozdílu se nepřihlíží": the loss is ignored. | [1] | s. 10(4), s. 10(5) | high |
| 10 | The tax authority's form instructions treat sales of securities (code D) and sales of property (code B) as **separate kinds** of income, even though both fall under s. 10(1)(b). "ztrátu z cenných papírů nelze kompenzovat příjmem z prodeje domu". | [5] | Annex 2 instructions, section 2, columns 1 and 4 | high (official instructions for 2025) |
| 11 | A tax loss that can be carried forward only arises from s. 7 (business) and s. 9 (rental) income, so losses from s. 10 trading cannot be carried forward. | [1], [6] | s. 5(3); Instructions, row 44 | high |
| 12 | Rate: 15 % up to 36 times the average wage, 23 % above, on the combined general tax base (s. 10 income is added to salary). | [1] | s. 16(1) | high |
| 13 | Foreign currency, for a non-accounting person: either the ČNB rate on the day of the income or expense, or the "jednotný kurz" (the average of the ČNB month-end rates for the year). The two cannot be mixed within one tax year. | [1] | s. 38(1)(b), (5), (7) | high |
| 14 | With the uniform rate, the acquisition price is converted at the uniform rate **of the year of acquisition**, not the year of sale. | [9] | NSS 2 Afs 4/2019, headnote | high (Supreme Administrative Court headnote) |
| 15 | Filing duty: tax year 2026, taxable income above 50 000 CZK, or above 20 000 CZK of s. 7 to s. 10 income for an employee with a signed tax declaration. Tax year 2027: 100 000 CZK and 40 000 CZK. "Income" means gross income, not profit. | [1], [2], [4] | s. 38g(1), (2); Act 180/2026, points 21 and 22 | high |
| 16 | An exempt income above 5 000 000 CZK must be reported to the tax office (not relevant at the user's account sizes). | [1] | s. 38v(1) | high |
| 17 | Records: broker transaction reports alone were held not to replace tax records. The tax authority and the regional court classified unrecorded securities trading as s. 10 income, not business income, and the NSS dismissed the cassation complaint. | [10], [11] | 9 Afs 1/2013 (recital of lower-court reasoning); 59 Af 28/2011, court reasoning | medium (old facts, tax year 2006) |

## Analysis

### Product by product (tax years 2026 and 2027)

| Product | Category | 3-year time test | 100 000 CZK proceeds exemption | Loss offsetting |
|---------|----------|------------------|-------------------------------|-----------------|
| Shares, UCITS ETFs, ETNs (securities) | s. 10(1)(b)(2) | yes, cap removed for securities from 2026 | yes, cliff on gross proceeds | within "securities" in the same year only |
| Crypto-assets (MiCA sense) | s. 10 | yes; 40 M CZK cap | yes, separate 100 000 CZK limit | probably within crypto in the same year only (not confirmed in an official source, see open questions) |
| Futures, options, CFDs, forex CFDs | s. 10(1)(b)(3) per [8] | no | no | within derivatives in the same year; whether they can net against securities is disputed |
| Spot currency exchange on a foreign-currency account | s. 10, FX gain clause | no | no | FX losses are an expense of the same kind |

**Securities and ETFs.** An accumulating UCITS ETF is a security, so the ETF benchmark is fully
exempt after 3 years. Within 3 years it is exempt if that year's gross sales of all securities
do not exceed 100 000 CZK. That is why `tools/benchmark.py` already models the benchmark
correctly with `--time-test-years 3` and `--small-sales-exemption 100000`. The 2026 removal of
the 40 M CZK cap ([3]) makes no difference at the user's account sizes.

**The 100 000 CZK limit is a turnover cliff.** The statute counts "úhrn" (the sum) of proceeds
([1] s. 4(1)(t)). Every sale counts in full, not just the profit, and exceeding the limit by one
crown makes all short-term sales of that kind taxable. The number of round trips per year that
stays inside the limit is about 100 000 CZK divided by the position size. That gives 50 at
2 000 CZK, 20 at 5 000 CZK, 2 at 50 000 CZK, and none to one at 100 000 CZK (calculation in
[data/tax_scenarios.txt](data/tax_scenarios.txt), section D). So the exemption helps only the
test account. Any intraday or swing bot on the scaled account pays 15 % on its net yearly gain.

**Derivatives and CFDs.** These are not securities, so neither exemption applies. The only
source opened that classifies them for a natural person ([8]) puts them under s. 10(1)(b)
point 3, which also excludes them from the 50 000 CZK small-income exemption of s. 10(3)(a).
That source is a reputable journal Q&A from 2017, and no newer GFŘ document was found. If a
tax office classified CFDs as residual income under s. 10(1)(r) instead, the 50 000 CZK
exemption would apply, which matters for a small account. This is a real open point, but it
does not change any decision now, because CFDs are already disfavoured by the base rates
(run 20261210T0300) and by leverage.

**Loss offsetting is narrow.** Losses net only against gains of the same kind in the same year
([1] s. 10(4); [5]). There is no carry-forward ([1] s. 5(3); [6] row 44), and losses cannot be
set against salary. The official instructions read "kind" at the level of the individual
points of s. 10(1)(b), with securities and property as separate kinds ([5]). By the same logic,
a loss on CFDs (point 3) would not offset a gain on shares (point 2). Practitioner blogs
disagree on this. They are not admissible evidence here, so the question stays open.
Consequence for a bot: a losing year is not "banked" against a later winning year. This
asymmetry lowers the expected after-tax return of a volatile strategy below its pre-tax
expectation more than a flat 15 % suggests.

**Crypto.** Since 15 Feb 2025, crypto has rules parallel to securities: a separate 100 000 CZK
proceeds limit, a 3-year time test, and a 40 M CZK cap that still applies to crypto but no
longer to securities ([1]; [7]). The GFŘ agreed that pre-2025 holding time counts ([7]). The GFŘ
also said that a "comprehensive material" on crypto is still being prepared ([7], final note).
Whether a crypto-to-crypto swap is a taxable sale was not confirmed in any official source
opened in this run.

**FX.** A natural person converts foreign-currency amounts either at the daily ČNB rate or at
the uniform yearly rate, and must use the same method for the whole year ([1] s. 38). With
the uniform rate, the purchase is converted at the rate of the year it was made ([9]). A USD
broker account therefore creates CZK gains or losses from currency moves alone. Separately,
s. 10(4) and (5) make the gain or loss from exchanging money on a foreign-currency account
taxable income or an expense, except on a regulated market. These sentences still refer to
"písm. q)", which Act 360/2025 turned into the employee-option item, and they were not updated
to "r)" ([3] Art. VI point 20; [1]). This looks like a drafting leftover. Its practical effect
is unclear, so confidence here is **low**.

**2027.** A diff of the ITA chapters on exemptions (s. 4), other income (s. 10), rates (s. 16),
FX (s. 38) and filing (s. 38g, s. 38v) between versions 157 and 158 shows one relevant change:
higher filing thresholds ([2]; [4]). The exemptions, time tests and loss rules are unchanged
for 2027.

**Records.** Because only expenses "prokazatelně vynaložené" (provably incurred) reduce
income, the bot must log, for every lot: date, quantity, price, currency, fees and the ČNB rate
used. It also needs FIFO or another consistent lot matching to prove the 3-year holding of each
lot. Annual broker statements alone were not accepted as tax records in [10] and [11]. Those
cases concern business classification in 2006, so this is a design caution, not a rule
(medium confidence).

### Effect on the benchmark comparison

The benchmark tool was run with the BENCHMARK.md placeholder costs, changing only the tax
parameters ([data/tax_scenarios.txt](data/tax_scenarios.txt),
[data/derivatives_breakeven.txt](data/derivatives_breakeven.txt)). With 12 round trips a year
on 2 000 CZK, the gross return needed to match the ETF is 10.07 % for a securities strategy
inside the exemption, and 11.21 % for a derivatives strategy or any taxed strategy (1 year). At
50 000 CZK both cases need 11.21 %, because the exemption is already lost. At 50 and 250 round
trips the tax effect is tiny next to the cost drag (15 % and 75 % a year with placeholder
costs). **Conclusion: Czech tax adds about 1.1 percentage points a year to the hurdle of a
short-term strategy. The ETF benchmark held 3 years or more is tax-free. Costs, not tax,
decide whether frequent trading can pay.** These numbers rest on placeholder costs and will
move once runs Q-002 and Q-006 are reviewed.

The run also found a modelling limit. `--small-sales-exemption` applies to both the benchmark
and the active side, so a derivatives scenario wrongly removes the ETF's exemption too. The
script in `data/` works around this. Splitting the parameter is a structure change for the
review and the user to decide (PROTOCOL 2).

### Counter-arguments and limitations

- **Interpretation versus statute.** Findings 7, 10 and 17 rest on instructions, a journal Q&A
  and old case law, not on statute text or a recent court ruling. A tax office or court could
  read "kind of income" more broadly (allowing CFD losses to net against share gains), or
  classify CFDs under s. 10(1)(r) (allowing the 50 000 CZK exemption). Either reading would
  improve the after-tax result of a derivatives bot slightly. It would not change its ranking
  against the benchmark.
- **Business-income risk.** Systematic trading can, in principle, be argued to be continuous
  business activity. In the cases found, classification under s. 7 depended on the securities
  being recorded as business assets ([11]), and unrecorded trading stayed under s. 10. A fully
  automated, high-frequency bot is a new fact pattern, so this is low risk but not zero. If it
  were treated as business income, social and health insurance would also apply. That was not
  researched in this run.
- **Health and social insurance** on s. 10 income were not verified in this run (open question).
- **Model simplifications.** Tax in the tool is charged on yearly net gain with no
  carry-forward, which matches the law found here. But the tool ignores the cliff at exactly
  100 000 CZK of proceeds when the account grows during the year.

## Implications for EvilTrade

- **D7 (tax and legal setup):** a leading option emerges. Trade as a non-business natural
  person under s. 10, with no trade licence. Keep per-lot records, with CZK conversion by one
  consistent method per year. Tentative, high confidence for securities and crypto, medium for
  derivatives.
- **D1 and D3:** tax favours holding positions over 3 years (tax-free) and, on the 2 000 to
  5 000 CZK test account, low turnover (under 20 to 50 round trips a year keeps the exemption).
  Intraday trading at 50 000 to 100 000 CZK is fully taxed without loss carry-forward. Tax
  moves the break-even by only about 1 percentage point, so it reinforces but does not drive
  the conclusion of run 20261210T0300.
- **D2:** securities and crypto are treated more favourably than derivatives and CFDs.
- **BENCHMARK.md parameters verified from primary sources (for the review):** `--tax-rate`
  0.15 (s. 16(1); 0.23 only above 36 times the average wage), `--time-test-years` 3
  (s. 4(1)(u); also crypto, s. 4(1)(zk)), `--small-sales-exemption` 100 000 CZK of gross
  proceeds for securities and separately for crypto (s. 4(1)(t), (zj)), and **0 for
  derivatives and CFDs**. Version 157 of Act 586/1992, checked 2026-12-10; unchanged in
  version 158 (2027).
- **Questions for the user:** none required. Optional (D7): before going live with a
  derivatives or CFD strategy, get a one-off confirmation from a tax adviser on loss offsetting
  between kinds of income and on the classification of CFDs.

## Open questions

- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Are CFD and futures gains of a Czech natural person "other income" under s. 10(1)(b)(3) or s. 10(1)(r) (which would allow the 50 000 CZK exemption), and can derivative losses offset securities gains in the same year? Find a GFŘ, KV KDP or court source newer than 2017.
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Is a crypto-to-crypto swap (including into stablecoins) a taxable sale for a natural person, and how is the 100 000 CZK crypto limit counted for swaps? Check the GFŘ comprehensive crypto material when published.
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Do health and social insurance contributions apply to s. 10 trading income of an employee, and at what volume or degree of automation could the tax office treat automated trading as business income (s. 7)?
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | Backtesting and data | Should tools/benchmark.py get separate small-sales exemption parameters for the benchmark and for the active strategy, and model the 100 000 CZK cliff on actual proceeds? (A structure change that needs the user.)

## Review flags (quote archive backfill, 2026-12-10)

The quote archive `data/sources.md` was backfilled on 2026-12-10 after the run, from sources
re-opened that afternoon. Findings above were not changed. No excerpt contradicted a claim.
Flags for the 21:00 review:

- Rows 6 and 10 (and the KV part of row 4) have no archived excerpt: sources [5] and [7] on
  financnisprava.gov.cz returned HTTP 503 during the backfill.
- Row 17 has no archived excerpt: the full texts of [10] and [11] could not be re-opened
  (DirectCase reading quota used up); only the case records were confirmed.

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Verified (seed = folder name): #2, #3, #7, #9, #12 (D7) and random #14, #17. #2, #3, #9,
  #12 confirmed in the live consolidated text on zakonyprolidi.cz; #7 confirmed (dauc.cz,
  2017, secondary); #14 confirmed (NSS headnote). #17 partly: the case record and outcome
  (cassation complaint dismissed, 5 Dec 2013) are confirmed, the passage on broker reports
  was not re-read.
- No changes. Rows 6 and 10 still have no archived excerpt (financnisprava.gov.cz 503 during
  the backfill); not checked tonight.
- The structure change proposed in Open questions (separate exemption per side) was made on
  2026-12-10 (`--active-small-sales-exemption`).

## Sources

1. Act No. 586/1992 Coll., on income taxes, consolidated version 157 (valid 1 Aug 2026 to 31 Dec 2026). zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586. Accessed 2026-12-10. Full text (official consolidation by a legal publisher).
2. Act No. 586/1992 Coll., future consolidated version 158 (valid from 1 Jan 2027). zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586/zneni-20270101. Accessed 2026-12-10. Full text.
3. Act No. 360/2025 Coll. (amendments related to the single monthly employer report), Part on the Income Tax Act: Art. VI points 5 and 19 to 22, Art. VII. https://www.zakonyprolidi.cz/cs/2025-360. Accessed 2026-12-10. Full text.
4. Act No. 180/2026 Coll. (Act on the registration of sales and amending other acts), amendment of the ITA, points 21 and 22 (effective 1 Jan 2027). https://www.zakonyprolidi.cz/cs/2026-180. Accessed 2026-12-10. Full text.
5. Ministry of Finance / Financial Administration. Annex No. 2 to the personal income tax return for tax year 2025 (form 25 5405 P2, edition 21), with instructions. https://financnisprava.gov.cz/assets/tiskopisy/5405-P2_21.pdf. Accessed 2026-12-10. Official page (full text).
6. Ministry of Finance. Pokyny k vyplnění přiznání k dani z příjmů fyzických osob za zdaňovací období 2025. https://adisspr.mfcr.cz/dpr/adis/idpr_pub/dpf/dp7/doc/pokyny_dap_2025.pdf. Accessed 2026-12-10. Official page (full text).
7. Koordinační výbor KDP ČR a GFŘ, contribution 625/30.04.25 "Osvobození příjmů z úplatného převodu kryptoaktiv", minutes of 29 Apr 2026, with the GFŘ's position. https://financnisprava.gov.cz/assets/cs/prilohy/d-placeni-dani/Krypto-29_4_2026.pdf. Accessed 2026-12-10. Full text.
8. Sedláková, E. "Dotazy a odpovědi: Daň z příjmů fyzických osob". Daně a účetnictví (dauc.cz), 25 May 2017. https://www.dauc.cz/clanky/328/dotazy-a-odpovedi-dan-z-prijmu-fyzickych-osob. Accessed 2026-12-10. Full text (the relevant Q&A).
9. Nejvyšší správní soud, judgment 2 Afs 4/2019 of 19 Dec 2019 (headnote and reasoning para. 24), via DirectCase (cz_cs_nss). Accessed 2026-12-10. Headnote and passages.
10. Nejvyšší správní soud, judgment 9 Afs 1/2013 of 5 Dec 2013 (cassation complaint dismissed), via DirectCase (cz_cs_nss). Accessed 2026-12-10. Passages.
11. Krajský soud v Ústí nad Labem, Liberec branch, judgment 59 Af 28/2011 of 12 Jun 2012, court reasoning, via DirectCase (cz_cs_nss). Accessed 2026-12-10. Passages.

Leads not accessed:
- Crowe Czech Republic, "Změna v limitech pro osvobození u investic" and "Zdanění kryptoaktiv: Koordinační výbor KDP ČR potvrdil metodiku…": https://www.crowe.com/cz/cs-cz/news/ (HTTP 403).
- Practitioner blogs on CFD and derivative loss offsetting (taxero.cz, neotax.eu, danesestandou.cz) and a 2016 broker information sheet (bossa.pl). They conflict with each other and are not admissible evidence under PROTOCOL 4.1. A later run should look for an official source instead.
