# Fractional ETF holdings and the Czech securities tax exemptions

- Run: 20261213T0900_Fractional-ETF-Holdings-CZ-Tax
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-066, Q-060   Decisions: D7, D4
- Research question: Do fractional ETF holdings (Trading 212 beneficial interest held on trust; Revolut and IBKR fractions) count as "cenný papír" for the 100 000 CZK gross-proceeds and 3-year exemptions in § 4(1) of the Czech Income Tax Act, and how is a forced sale of fractions treated?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).
- Length: about 3 200 words from TL;DR to Sources, mostly the 18-row Key findings table; not split because the legal status of fractions and the forced-sale question (Q-060) rest on the same provisions and broker terms.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **No statute, GFŘ guidance or court decision addresses
  fractional holdings explicitly; the most defensible reading is that a fraction held through a
  nominee is treated like a whole unit held through the same nominee, i.e. the exemptions apply,
  but only at low confidence.** Reasons: (1) at Trading 212 whole units are also held on trust
  by a nominee in an omnibus account (reviewed run 20261211T1800, finding 2 and 3), so if the
  nominee structure disqualified fractions it would disqualify whole units too, which would
  contradict the universal practice of applying § 4(1)(u) to foreign-custodied ETFs; (2) Czech
  civil law knows co-ownership shares ("spoluvlastnický podíl") in a thing, and a security is a
  thing; (3) the Income Tax Act taxes the "úplatný převod cenného papíru" and its exemptions use
  the same term, without a special definition. Risk case: a tax office could argue that the
  client owns only a contractual claim against the broker (an "other thing" or a derivative-like
  right), not a security, so § 4(1)(t)/(u) would not apply. Forced sale (Q-060): taxed like any
  sale (no special rule), so exempt if the lot passes the 3-year or 100 000 CZK test.
  Expected confidence: high for the statutory wording, low for the application to fractions.
- Why this prior: run 20261212T0900 found no official source on fractions; the D7 lean already
  marks fractions "low". Czech practice applies the exemptions to ETFs bought through foreign
  brokers without any registry in the client's name.
- What would refute or change it: a GFŘ information, KV KDP coordination-committee minute, NSS
  or court decision, or Ministry of Finance answer stating that fractional or nominee-held
  entitlements are not securities (or are derivatives); a broker term saying the client holds
  only a contractual claim or a derivative (CFD-like) rather than beneficial ownership; Czech
  civil-law provisions that exclude co-ownership of book-entry or foreign securities; IBKR or
  Revolut documents describing fractions as a contractual right or a derivative.
- Search plan:
  - Law texts on zakonyprolidi.cz: ZDP 586/1992 § 4(1)(t), (u), § 10(1)(b), § 10(5)
    (consolidated for tax year 2026, verify letters); OZ 89/2012 § 498, § 514, § 525, § 1115 ff.
    (co-ownership), § 1400 ff. (svěřenský fond / trust); ZPKT 256/2004 § 3 (investment
    instruments), § 27 (custody / evidence), § 2 (definitions).
  - Financial Administration: financnisprava.gov.cz KV KDP minutes ("frakční", "zlomek akcie",
    "cenný papír" + "zahraniční", "nominee", "svěřenský"), GFŘ information on ETF / foreign
    securities; DirectCase search of NSS and ÚS case law ("spoluvlastnický podíl" + "cenný
    papír" + "osvobození", "zahraniční cenný papír" + "časový test", "nominee").
  - Broker terms: Trading 212 Invest terms (fractions clause 13), IBKR fractional share terms
    (customer agreement / fractional trading disclosure), Revolut Securities Europe terms
    (fractional shares).
  - Counter-evidence searches (opposite answer): "frakční akcie daň osvobození neplatí",
    "fractional shares not securities tax", "frakční akcie není cenný papír", ESMA / CNB on
    fractional shares as derivatives or contractual claims; GFŘ or tax-journal views that
    fractions fail the time test.
  - Secondary only: Czech professional tax journals (Daňaři online, Účetní kavárna, epravo) for
    pointers, never as primary evidence.

## TL;DR

No statute, Financial Administration guidance, coordination-committee minute or court decision
found in this run says whether a fractional ETF holding is a "cenný papír" for the 100 000 CZK
(§ 4(1)(t)) and 3-year (§ 4(1)(u)) exemptions; the Income Tax Act has no definition of the term,
and the 29 readable KV KDP minutes from 2021 to 2026 never mention fractions (#1, #2, #5, #8, #9).
The broker structures differ: Trading 212 and IBKR state that the client is the beneficial owner
of fractions just as of whole shares (whole shares at Trading 212 are also held by a nominee "on
trust" in an omnibus account), while Revolut's terms say fractions "have no commercial value
outside of the investment platform" (#10, #11, #13, #14). The best reading is still that a
beneficially owned fraction is treated like a whole unit, but the risk case is real: if a tax
office treated a fraction as a claim against the broker ("jiná věc"), the sale would be fully
taxable with no 3-year, no 100 000 CZK and no 50 000 CZK exemption (#3, #4), and the NSS reads
these exemptions literally (#7). In money the risk is small: at a 7 % gross return it lowers the
benchmark's net return from 6.82 % to 6.01 % a year over 10 years (about 280 CZK on 2 000 CZK),
and at 50 000 CZK or more at most about 8 % of a VWCE holding is a fraction (#17, #18).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The 100 000 CZK exemption covers "příjmy z úplatného převodu cenných papírů" whose total ("úhrn") in the tax period does not exceed "100 000 Kč". | [1] | § 4 odst. 1 písm. t), version 157 | primary | high |
| 2 | The time test covers "příjem z úplatného převodu cenného papíru" if the time between acquisition and transfer "tohoto cenného papíru" exceeds "dobu 3 let"; the statute has no rule on fractions or forced sales. | [1] | § 4 odst. 1 písm. u), version 157 (valid from 2026-01-01) | primary | high |
| 3 | Sales income of a non-business natural person falls into three kinds: "nemovité věci", "cenného papíru" and "jiné věci". | [1] | § 10 odst. 1 písm. b) | primary | high |
| 4 | If a holding is not a security, its sale is "jiná věc" income with no exemption: the 50 000 CZK small-income exemption excludes all of § 10(1)(b), and § 4(1)(c) exempts only "hmotné movité věci" (and even then not securities). | [1] | § 10 odst. 3 písm. a); § 4 odst. 1 písm. c) | primary (wording); own (application to fractions) | high for the wording, low for the application |
| 5 | Czech law gives no definition that settles fractions: the ZDP has no own definition of "cenný papír" and only extends its rules to book-entry securities (§ 21b(3)); the Civil Code defines a security as a "listina"; the ZPKT defines investment securities and collective-investment securities ("představující podíl na ... zahraničních investičních fondech"). None mentions fractions or beneficial interests. | [1], [2], [3] | ZDP § 21b odst. 3; OZ § 514; ZPKT § 3 odst. 2, 3 | primary | high for the wording |
| 6 | The Civil Code knows co-ownership of a thing by several persons, and applies it to other rights in rem. | [2] | OZ § 1115 | primary | high for the wording; whether a beneficial interest under foreign trust law is Czech co-ownership is unresolved (low) |
| 7 | The Supreme Administrative Court reads the § 4(1) securities time test literally: the language "umožňuje pouze jediný závěr", and exceptions not written in the law are not implied. | [4] | 8 Afs 246/2019, headnote; 3 Afs 177/2022, para. 18 | copy (court decisions via a database) | medium |
| 8 | No coordination-committee (KV KDP) minute from January 2021 to September 2026 deals with fractional shares (29 readable files searched for "frak", "zlomek", "zlomk"). | [5] | all minute files, full-text search | primary (documents), own (search) | medium (pre-2021 minutes and one 2021 file not searched) |
| 9 | No Czech court decision on fractional shares was found in the NSS, NS, ÚS and CJEU collections searched by meaning. | DirectCase searches (search log #5, #7) | n/a | own | low (keyword search was rate-limited) |
| 10 | Trading 212: for fractions the client has "the sole beneficial interest to the entitlement in proportion to the fractional interest in the whole share"; where the issuer's law does not allow fractions Trading 212 holds "the legal ownership of the whole Share" and the client is "the beneficial owner of the Fractional Share". | [6] | Invest Terms 11.12.2026, cl. 13.2, 13.4 | primary | high |
| 11 | Trading 212: whole investments too are registered in the name of a nominee that "will hold them on trust for you", pooled in an omnibus account; so whole and fractional holdings have the same beneficial-ownership form. | [6] | cl. 16.6 to 16.8 | primary | high |
| 12 | Trading 212 fractions "are not transferable" and are liquidated when the account is closed or transferred. | [6] | cl. 13.3 | primary | high |
| 13 | IBKR: the client is "the beneficial owner of any fractional and whole shares"; fractions cannot be transferred in or out; an IBKR affiliate is generally the counterparty "as principal or riskless principal"; fractions are "available on all IBKR platforms except via IBKR API" (also for IE accounts). | [7] | "Fractional Trading" page, comparison table: Ownership, Ability to Transfer, Capacity, Platform Availability (April 7, 2026) | primary | high |
| 14 | Revolut Securities Europe UAB: instruments are in an omnibus account in the name "Revolut Securities Europe UAB clients" and the client remains beneficial owner; fractions "have no commercial value outside of the investment platform", cannot be transferred and can only be sold via the platform; Revolut acts as agent or principal. | [8] | Trading terms from 5 Aug 2026 (Finnish-resident version), s. 15, s. 25 | primary | high for that version; medium for the Czech-resident version (not found) |
| 15 | ESMA: "derivatives on fractions of shares are not corporate shares", so a fraction that is a derivative is not a share. | [9] | press release 28/03/2023, para. 2 | primary-old | medium |
| 16 | A Czech financial news site reports that the Financial Administration has issued no unambiguous interpretation of fractions, that the Chamber of Tax Advisers discussed it without agreement so it never reached the KV KDP, and that experts see a "reálné riziko" that the time test is not recognised for fractions. | [10] | article of 21 Aug 2026, sections "Tři výklady, žádná shoda", "Od roku 2026 ..." | secondary | low |
| 17 | One VWCE unit costs about 4 042 CZK (EUR 165.00 x 24.495); a 2 000 CZK holding is 100 % fractional, a 5 000 CZK holding about 19 % (up to 81 %), 50 000 CZK at most 8.1 % and 100 000 CZK at most 4.0 %. | [11], run 20261212T1800, own | data/fraction_share.txt | own | medium (recomputes primary inputs; price is one day) |
| 18 | Worst case (no exemption at all), 7 % gross: the benchmark's net CAGR falls from 6.82 % to 6.01 % over 10 years and from 6.74 % to 5.77 % over 3 years; final value at 10 years 3 587 instead of 3 867 CZK on 2 000 CZK, 8 967 instead of 9 668 CZK on 5 000 CZK. | own | data/benchmark_exemption_loss.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the law decides and what it leaves open

The exemptions attach to the object of the sale: a "cenný papír" (#1, #2). The Income Tax Act
does not define the term (#5); it borrows it from private law, where the Civil Code speaks of a
"listina" and the ZPKT of securities "obchodovatelné na kapitálovém trhu" and of collective
investment securities representing a share in a (foreign) fund (#5). A UCITS ETF unit is a
collective investment security, and Czech practice applies § 4(1)(t) and (u) to such units bought
through foreign brokers even though they are held through a chain of custodians in the name of a
nominee. That practice is not written down in any document opened in this run; it is the
background assumption of the official form instructions used by run 20261210T0600 and of every
earlier run. This matters for the argument below: at Trading 212 a whole unit is also held "on
trust" by a nominee in an omnibus account (#11), so the client's legal position in a whole unit
and in a fraction differ only in the size of the beneficial interest and in transferability (#10,
#12).

Three readings exist (#16), and the run found no official source choosing between them:

1. **Security (co-ownership share in a security).** The client holds a pro-rata beneficial
   interest in identified units held for clients. Czech law knows co-ownership of a thing (#6), and
   the time test refers to "tohoto cenného papíru", which a share in it arguably is. This is the
   reading the pre-registration expected, and it fits Trading 212 (#10, #11) and IBKR (#13), whose
   terms use the same beneficial-ownership language for fractions and whole shares.
2. **Claim against the broker ("jiná věc").** The client has a contractual right to the value of
   a fraction that the broker owns. A strong pointer to this reading is any term that limits the
   fraction to the broker's platform: Revolut says fractions have "no commercial value outside of
   the investment platform" (#14), and all three brokers forbid transfers out (#12, #13, #14) and
   act as counterparty for fractional trades (#13, #14). Under this reading the sale is § 10(1)(b)
   point 3 income, fully taxable: no 3-year test, no 100 000 CZK limit, and no 50 000 CZK limit,
   because § 10(3)(a) excludes all of § 10(1)(b) (#3, #4).
3. **Derivative.** Only where the broker's product is in fact a derivative (ESMA's "derivatives on
   fractions of shares", #15). None of the three brokers checked describes its fractions as a
   derivative; Trading 212 and IBKR explicitly state beneficial ownership. This reading is
   unlikely for them, and relevant for CFD-based "fractional" products (XTB's fiduciary
   "frakční právo" is in between, reviewed run 20261211T1800).

A court would probably decide by the wording (#7), so the outcome depends on whether "cenný
papír" includes a share in a security. The NSS's literal approach cuts both ways: it refuses to
add exceptions that the law does not contain, which favours the taxpayer here (the law does not
say "whole security"), but it also refuses to stretch the exempt object, which favours the tax
office if the fraction is seen as a mere claim.

**What the search found against the expected answer.** The strongest counter-evidence is a
penize.cz article whose search-engine summary attributes to the Financial Administration the
view that the broker owns the shares, fraction holders own only parts they can sell back to it,
and so they cannot use the time test or the 100 000 CZK limit (search log #13). The article could
not be opened from this container, so under PROTOCOL 4.2 it supports no claim. If an official
statement of that kind exists, it would move reading 2 from "risk case" to "the authority's
position" for broker-owned fractions. Its title ("Když máte podíl, o daňové úlevy nepřijdete",
"if you have a share, you keep the tax relief") suggests the article distinguishes broker-owned
fractions from genuine co-ownership shares, which would again point to the wording of each
broker's terms. This is the single most important lead for a later run.

### Forced sale of fractions (Q-060)

A liquidation of fractions on account closure or transfer (#12, #13, #14) is a sale for
consideration; the ZDP has no special rule (#2), so it is taxed like any sale. Under reading 1 it
is exempt if that lot has been held more than 3 years or the year's gross securities proceeds stay
at or below 100 000 CZK; under reading 2 it is taxable. The amount is at most one unit per ETF
(about 4 042 CZK for VWCE, #17). A transfer of whole units to another broker in the client's
name is not a "úplatný převod", so it creates no taxable income, and nothing in § 4(1)(u)
interrupts the holding period (own inference, low; no source on in-kind transfers was opened).

### Size of the risk for EvilTrade

- **Test account (2 000 to 5 000 CZK).** Mostly or entirely fractional (#17). In the worst case
  the tax on a 3-year gain of a 2 000 CZK holding is about 65 CZK (2 432 versus 2 367 CZK final
  value, #18). Irrelevant in money, but a sale would also make the gross proceeds reportable
  income: with an employee's signed tax declaration the filing threshold for § 7 to § 10 income is
  20 000 CZK of gross income (run 20261210T0600), far above the test sizes.
- **Scaled account (50 000 to 100 000 CZK) bought as whole units.** At most 8.1 % or 4.0 % of a
  single-ETF holding is a fraction (#17); the question then affects only that residue.
- **Passive default via Trading 212 AutoInvest or any monthly plan.** Here the question matters
  most: each monthly contribution buys a fraction, so every lot is acquired as a fraction even
  when the position later sums to many units. Whether Trading 212 then holds the sum as whole
  units for the client (cl. 13.4 speaks of holding "the whole Share" and the client's
  "proportion") is not stated. Under reading 2 the whole AutoInvest position could lose the 3-year
  exemption, which is the benchmark's main tax advantage: over 10 years at 7 % gross that is about
  0.8 points a year of net return (#18).
- **Mitigation at no cost**: buy whole units with quantity orders (limit order for an integer
  number of units) once a contribution reaches one unit (about 4 000 CZK), and keep only the
  residue fractional. For a fully automated design at IBKR fractions are not available through the
  API at all (#13), so a bot there holds whole units by construction.

### Deviations from the pre-registration

- The prior (no official source; best reading "fractions count, low confidence") was confirmed in
  substance. New against the prior: (a) the reported Financial Administration statement (not
  accessible) is a credible pointer to the opposite answer; (b) Revolut's terms are weaker than
  Trading 212's and IBKR's; (c) the worst case is worse than assumed, because the 50 000 CZK
  small-income exemption cannot rescue a "jiná věc" sale; (d) IBKR excludes fractions from its
  API, which is relevant to D4.
- Planned but not done: keyword searches of case law (rate limit), the Czech-resident version of
  the Revolut terms, penize.cz and epravo.cz articles (Cloudflare; a further attempt was blocked by
  the session's permission policy), coordination-committee minutes before 2021.

### Counter-arguments and limitations

- Absence of guidance is not evidence of safety. A tax office may take reading 2 in an individual
  audit at any time; the taxpayer would carry the burden of showing that the sold object was a
  security (beneficial ownership terms, broker statements showing units).
- The case for reading 1 rests partly on an unwritten practice (foreign nominee-held whole units
  are treated as securities). No document opened in this run states that practice explicitly.
- The money at stake is small at the test sizes; the larger risk is the AutoInvest lots of a
  scaled passive account, which only becomes material after several years.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1, #2 exemption wording | zakonyprolidi.cz, ZDP version 157 (raw HTML) | Word for word identical with the DirectCase text and the archive | None |
| #10, #11, #12 Trading 212 terms | Invest Terms PDF, pdftotext of cl. 13 and 16 | Identical; "last updated and published on 11.12.2026" | None |
| #8 no KV KDP minute on fractions | re-ran the grep over all 35 converted files (30 distinct) | Only "zlomková" (damages) and "frakční destilace" (excise) | Counted 29 readable distinct files, not 31 |
| #13 IBKR "except via IBKR API" | IBKR page raw text | Identical | None |

Extra counter-evidence search (search log #22): "frakční akcie GFŘ stanovisko cenný papír
osvobození 2026". Result: a forum thread titled "Stanovisko GFŘ k frakčním akciím" (not a trusted
source, not opened as evidence) and blogs. No official document. The conclusion stands, with the
penize.cz and forum leads recorded. Confidence caps checked: #7 is a database copy (medium cap),
#8 own search of primary documents (medium), #16 secondary (low), #17 and #18 own.

## Implications for EvilTrade

- **D7 (tax)**: unchanged lean, but the "fractions" part stays **low** and gets a concrete rule:
  hold whole ETF units wherever a purchase reaches one unit, treat fractional residues and the
  test account as possibly taxable, and keep per-lot records that show unit quantities and the
  beneficial-ownership terms of the broker on the purchase date. The worst-case model for a
  fractional lot is "no exemption at all" (#4), not just "no time test".
- **D4 (platform)**: Trading 212 and IBKR are equivalent on the legal form (beneficial ownership,
  #10, #13); Revolut's wording is weaker (#14), a small point against Revolut for the passive
  plan (Q-067). AutoInvest buys fractions every month; a manual monthly order for whole units at
  Trading 212 avoids the question at the cost of one manual step per contribution. For full
  automation at IBKR, fractions are not available via the API (#13), so contributions below one
  unit would wait in cash.
- **D1 / benchmark**: the benchmark model in BENCHMARK.md stays correct for whole units. For a
  fully fractional holding the worst-case penalty is about 0.8 to 1.0 points a year of net
  return at 7 % gross (#18), small in CZK at the test sizes.
- **Questions for the user**: (1) Optional: when sending the Trading 212 question (U-8), also ask
  whether a client's fractional purchases of the same ETF are held as whole units once they add up
  to one or more, and whether orders can be restricted to whole units. (2) For the passive default
  at 50 000 CZK or more: would you rather buy whole ETF units by hand each month (one manual
  order, no tax doubt about fractions) than use AutoInvest (automatic, but every monthly lot is a
  fraction whose tax status is unresolved)?

## Open questions

The same lines were appended to the Inbox of open-questions.md:

- D7, D4 | P2 | Is there an official Financial Administration statement on fractional shares
  (penize.cz article 460293 attributes one: fraction holders cannot use the time test or the
  100 000 CZK limit)? Find the original (GFŘ press office, financnisprava.gov.cz news, older
  KV KDP minutes before 2021) from an environment that can open penize.cz.
- D4, D7, D1 | P2 | Trading 212 AutoInvest and monthly fractional buys: are a client's fractions of
  one ETF held as whole units once they sum to one or more, can orders be restricted to whole
  units, and does a manual whole-unit monthly order cost more than AutoInvest?
- D4 | P3 | Does IBKR Ireland offer fractional trading of UCITS ETFs such as VWCE at all, and how
  would an API bot at IBKR handle contributions below one unit (cash buffer, rounding rule)?

## Sources

1. Act No. 586/1992 Coll., Income Tax Act (ZDP), consolidated version 157 valid 1.8.2026 to 31.12.2026; via DirectCase law reader (https://www.directcase.ai/app/laws/cz?code=sb_1992_586) and https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-13, full text (law).
2. Act No. 89/2012 Coll., Civil Code (OZ), § 514, § 1115, wording valid 2026-12-13, DirectCase law reader (https://www.directcase.ai/app/laws/cz?code=sb_2012_89), accessed 2026-12-13, full text (law).
3. Act No. 256/2004 Coll., Capital Market Undertakings Act (ZPKT), § 3, wording valid 2026-12-13, DirectCase law reader (https://www.directcase.ai/app/laws/cz?code=sb_2004_256), accessed 2026-12-13, full text (law).
4. Nejvyšší správní soud, 8 Afs 246/2019 of 31.8.2021 (headnote) and 3 Afs 177/2022 of 19.7.2024 (para. 18), DirectCase case-law database records, accessed 2026-12-13, third-party copy (originals at https://vyhledavac.nssoud.cz, not opened).
5. Finanční správa, "Zápisy z jednání" of the Coordination Committee with the Chamber of Tax Advisers, index pages 2019 to 2026 (https://financnisprava.gov.cz/cs/dane/prispevky-kv-kdp/zapisy-z-jednani/2026 and year pages) and 30 linked minute files 2021-01 to 2026-09, accessed 2026-12-13, official page (full text; one 2021 file unreadable).
6. Trading 212 Markets Ltd, "Invest Terms", last updated and published 11.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-13, official page (full text, PDF).
7. Interactive Brokers U.K. Limited, "Fractional Trading", dated April 7, 2026, https://interactivebrokers.co.uk/en/index.php?f=45721, accessed 2026-12-13, official page.
8. Revolut Securities Europe UAB, "Trading Terms and Conditions", version applying from 5 August 2026, Finnish residents, https://cdn.revolut.com/terms_and_conditions/pdf/trading_terms_and_conditions_14bdb45f_1.0.0_1785934554_en.pdf, accessed 2026-12-13, official page (full text, PDF).
9. ESMA, "ESMA publishes guidance on fractional shares", 28 March 2023, https://www.esma.europa.eu/press-news/esma-news/esma-publishes-guidance-fractional-shares, accessed 2026-12-13, official page.
10. M. Sedláček, "Frakční akcie dnes koupí každý. Jak se ale daní, přesně neví ani daňoví poradci", Warengo, 21 August 2026, https://warengo.com/osobni-finance/431-frakcni-akcie-dnes-koupi-kazdy-jak-se-ale-dani-presne-nevi-ani-danovi-poradci, accessed 2026-12-13, full text (secondary).
11. European Central Bank, euro reference rate CZK, data API series EXR.D.CZK.EUR.SP00.A, https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A, accessed 2026-12-13, official page.

Reviewed runs used for context: 20261210T0600 (tax rules, filing thresholds), 20261211T1800 (trust
structure, XTB fractional rights), 20261212T0900 (fraction liquidation), 20261212T1800 (VWCE price).

Leads not accessed:
- penize.cz, "Frakce akcie a daně. Když máte podíl, o daňové úlevy nepřijdete", https://www.penize.cz/akcie-svet/460293-frakce-akcie-a-dane-kdyz-mate-podil-o-danove-ulevy-neprijdete (Cloudflare challenge).
- epravo.cz, "Nástin problematiky tzv. frakčních akcií", https://www.epravo.cz/top/clanky/nastin-problematiky-tzv-frakcnich-akcii-116768.html (Cloudflare challenge).
- akcie.cz tax guide, https://www.akcie.cz/radce-investora/investice-zaklady/akcie-dane/ (no response).
- Ústavní soud IV. ÚS 650/05 and NSS 1 Afs 74/2009 (negative treatment of 5 Afs 33/2004; database rate limit).
- Revolut trading terms for Czech residents (not identified on the CDN); help.revolut.com pages (JavaScript only).
