# Broker counterparty risk: Trading 212, XTB and Interactive Brokers for a Czech client

- Run: 20261211T1800_Broker-Counterparty-Risk
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-022   Decisions: D4, D1
- Research question: How safe are client assets at Trading 212, XTB and Interactive Brokers for a Czech retail client (regulated entity, segregation, investor compensation scheme limits, fractional-share ownership, insolvency precedents), and does this change the D4 lean?
- Devil's advocate: no
- Length note: about 4 000 words including tables, pre-registration and the source list (about 2 300 in TL;DR to Implications). Not split: entities, segregation, schemes and fractional holdings jointly decide whether counterparty risk changes D4.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Entities: a Czech client is served by Trading 212 Markets Ltd (Cyprus, CySEC), by
     XTB S.A. (Poland, KNF) through its Czech branch, and by Interactive Brokers Ireland Ltd
     (Central Bank of Ireland). All three are MiFID II investment firms with EU passports.
  2. Compensation: each falls under the investor compensation scheme of its home state
     under Directive 97/9/EC: CySEC ICF up to EUR 20 000, Polish KDPW scheme 100 % up to
     EUR 3 000 and 90 % above, up to EUR 22 000 in total, Irish ICCL 90 % up to EUR 20 000.
     None covers market losses; they pay only when the firm fails and cannot return assets.
  3. Segregation: all three must hold client financial instruments and money segregated from
     their own assets (MiFID II Art. 16(8) to (10), Commission Delegated Directive
     2017/593). Whole ETF units are normally held in omnibus nominee accounts with a
     custodian; in an insolvency they should be returned, not join the estate, but a
     shortfall in the omnibus pool can be shared pro rata.
  4. Fractional shares: at Trading 212 a fractional position is not legal title to a share
     but a contractual or beneficial interest held via the broker (or another Trading 212
     entity), so it carries more counterparty risk than a whole unit; the terms will say so.
     IBKR fractional shares are similar (IBKR holds the whole share). XTB fractional shares
     likewise.
  5. Precedents: EU / UK broker failures (e.g. MF Global UK 2011, Beaufort Securities 2018,
     and smaller Cypriot CIF cases via the ICF) show that segregated assets are usually
     returned but slowly (months to years) and with administration costs deducted.
  6. Effect on D4: none for the test account (1 000 to 5 000 CZK is far below every
     compensation limit); for the scaled account (50 000 to 100 000 CZK, about EUR 2 000 to
     4 000) still below all limits, so splitting across brokers is not needed for limit
     reasons. Counterparty risk is a second-order factor compared with cost and API terms.
     Expected confidence: high for entities and scheme limits, medium for fractional
     ownership and insolvency handling.
- Why this prior: runs 20261210T0900 and 20261211T1500 identified Trading 212 Markets Ltd
  (CySEC), XTB S.A. and IBKR Ireland as the entities; Directive 97/9/EC sets EUR 20 000 as the
  minimum cover; compensation and segregation rules are standard EU law; the account sizes are
  small relative to the limits.
- What would refute or change it: a Czech client being served by a non-EU entity (e.g. a UK,
  Bulgarian or US entity) or outside a compensation scheme; terms that make fractional
  holdings an unsecured claim on the broker or allow lending of client securities without
  consent; a compensation limit below the scaled account; evidence that a scheme is
  underfunded or has failed to pay; a recent enforcement action for client-asset breaches at
  one of the three brokers; an insolvency in which segregated clients lost money or waited
  years.
- Search plan: broker client agreements, Terms of Business and key information or
  investor-protection pages (Trading 212 legal documentation for the CY entity, XTB legal
  documents for Czech clients, IBKR Ireland customer agreement and investor protection page);
  regulator registers (CySEC, KNF, Central Bank of Ireland, ČNB list of passported firms);
  compensation scheme sites (CySEC ICF, KDPW, ICCL); EUR-Lex for 97/9/EC and the MiFID II
  safeguarding rules; regulator or court documents on broker failures. Opposite-answer
  searches: "Trading 212 fractional shares not owned insolvency", "CySEC ICF delayed payout",
  "Investor Compensation Fund CIF failure clients not paid", "Interactive Brokers securities
  lending retail clients Ireland", "XTB KNF sanction client assets", "ICCL underfunded".

## TL;DR

For a Czech client all three brokers are EU investment firms that must segregate client money
and hold client securities for the client's benefit, and each belongs to an investor
compensation scheme that pays only when the firm cannot return assets: Trading 212 Markets Ltd
(Cyprus ICF, the lower of 90 % or EUR 20 000), XTB S.A. through its Prague branch (Polish KDPW,
100 % to EUR 3 000 and 90 % above, at most EUR 20 100) and IBKR Ireland (Irish ICS, 90 %, at
most EUR 20 000). The real difference is fractional holdings: at Trading 212 a fraction is a
beneficial interest held in trust through an omnibus account at Interactive Brokers, while XTB
says its fractional rights are a fiduciary claim that the law does not exclude from XTB's
bankruptcy estate and that KDPW would not compensate. At 1 000 to 100 000 CZK every account is
far below the caps (they bind only from about 510 000 CZK), but the 90 % co-insurance leaves up
to about 10 % uncovered in a total-shortfall case, and precedents show returns take months
(Beaufort: about 6 to 10 months) to over a year (Cyprus ICF, Maxigrid). The D4 lean survives:
counterparty risk is second-order to cost and API terms, but it argues against XTB fractional
shares, for opting out of share lending, and for whole units once the account allows it.

## Key findings

Evidence type and confidence follow PROTOCOL 4.3. All sources accessed 2026-12-11.

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | A new Trading 212 account of a Czech resident is opened under Trading 212 Markets Ltd (Cyprus, CySEC licence 398/21); XTB serves Czech clients through XTB S.A., organizační složka (IČ 278 67 102), a branch of XTB S.A., Warsaw, supervised by KNF. | [5], [7] | [5] entities list "Czech Republic" under Trading 212 Markets Ltd and footer; [7] p. 1 | primary (Trading 212); primary-old (XTB, document of 2024) | high (Trading 212), medium (XTB) |
| 2 | Trading 212 holds client investments in the name of a nominee or itself, "on trust", the client being the beneficial owner; investments are pooled in an omnibus custody account at Interactive Brokers; in an insolvency there "may be delays" and an unreconciled custodian shortfall is shared "proportionately". | [1], [3], [4] | [1] cl. 16.7, 16.8 (terms updated 11.12.2026); [3] "Client assets"; [4] | primary | high |
| 3 | Trading 212 fractional shares: Trading 212 holds legal ownership of the whole share and the client is the beneficial owner of the fraction, with "sole beneficial interest" in pro-rata entitlements. | [1] | cl. 13.2, 13.4 | primary | high |
| 4 | The omnibus structure means a shortfall caused by a custodian default is shared pro rata among clients, not borne by the firm alone. | [1] | cl. 16.8 | primary | high |
| 5 | Trading 212 fractional shares are not transferable: on closing the account or transferring it to another firm they are liquidated (sold). | [1] | cl. 13.3 | primary | high |
| 6 | Trading 212 share lending is opt-in (express consent, revocable); lent shares leave the Client Assets Rules and are replaced by cash collateral of at least 102 %; Trading 212 is the counterparty. | [1] | cl. 26.1, 26.2, 26.4, 26.7 | primary | high |
| 7 | Trading 212 may hold uninvested cash in term deposits with up to 95 days' notice; if Trading 212 or the bank fails there "might be a delay" in access; client money is segregated and "not available to our creditors". | [1] | cl. 14.2, 14.3, 14.7 | primary | high |
| 8 | Cyprus ICF compensation for a Trading 212 client "may not exceed €20,000 or 90% of the covered Client's claim, whichever is lower", per client irrespective of the number of accounts; Trading 212 says assets would be returned "minus the administrators' costs". | [2], [3] | [2] "Amount of Payable Compensation" (undated document); [3] "Protection schemes" | primary | high |
| 9 | XTB clients (Czech branch) are covered by the Polish KDPW scheme: 100 % up to EUR 3 000, 90 % above, covered assets capped at EUR 22 000, so at most EUR 20 100 per investor; client money is held in bank accounts separate from XTB's own by law. | [7], [10] | [7] "Systém zajištění vkladů KDPW", "Ochrana prostředků"; [10] para. 3 | primary ([10]); primary-old ([7], 2024) | high (scheme operator [10], consistent with [7]) |
| 10 | At XTB the legal owner of the instrument behind a fractional share is XTB; the client holds a fiduciary, economic right, and XTB is always the counterparty to fractional trades. | [8] | definitions "Fiduciární vztah", "Frakční akcie"; cl. 2.9 (terms of 16 May 2024) | primary-old | medium |
| 11 | XTB states that the law does not exclude instruments it holds as fiduciary from its bankruptcy estate, so fractional-share clients could rank as general creditors, and that until a whole unit is bought the client would not get KDPW compensation for the fraction. | [9] | cl. 4.7, 4.8 (SK branch, declaration of 11 April 2023) | primary-old | medium |
| 12 | The KDPW scheme's assets were "approximately EUR 51.5 million" (date of figure not given). | [10] | para. 5 | primary | medium (undated figure) |
| 13 | IBKR Ireland segregates client money daily in designated client accounts and holds fully paid securities at depositories "for the exclusive benefit of customers"; Irish ICS pays 90 % of the loss, at most EUR 20 000. | [11] | "Client Protection", "Account Protection" (page undated) | primary | medium (undated page) |
| 14 | IBKR Ireland custodies "certain" positions at its US affiliate IBLLC, where SIPC (up to USD 500 000) and an excess policy apply. | [11] | last paragraph of "Account Protection" | primary | medium (undated page) |
| 15 | The EU minimum of EUR 20 000 has not changed since 1997: the Commission's 2010 proposal to raise it to EUR 50 000 and cap payout at 9 months was withdrawn in March 2015, after finding that some schemes lacked funds or paid with long delays. | [12], [13] | [12] "Revised proposal"; [13] Art. 4(1) | primary | high |
| 16 | Directive 97/9/EC lets a member state limit cover to a percentage of the claim of at least 90 %, and requires payment within three months only from "the establishment of the eligibility and the amount of the claim". | [13] | Art. 4(4), Art. 9(2) | primary (copy at UK National Archives; law text from 1997, unchanged) | high |
| 17 | The Cyprus ICF has run at least seven compensation processes (2015 to 2022); for Maxigrid the licence was suspended in February 2022, CySEC decided on 7 June 2022, ICF opened the process on 20 October 2022 and claims were due by 30 April 2023, i.e. more than a year before payment could start. | [14] | ICF announcements list; Maxigrid announcement paras. 1 and 2 | primary | high (for the timeline of this case); low as a forecast for a large broker |
| 18 | Beaufort (UK broker, special administration 15 March 2018): most of 17 500 clients got their assets back between September 2018 and January 2019; distribution costs (up to GBP 10 000 per account for custody assets, up to 10 % of client money) were paid by FSCS for eligible clients, while ineligible clients paid them and bore shortfalls. | [15], [16] | [15] timeline entries; [16] paras. 1 to 4 | primary | medium (single UK case, different scheme) |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What actually protects the client

There are three layers, and they fail in different ways.

1. **Segregation (the main layer).** Under MiFID II the broker must keep client money in
   client accounts and client securities in accounts identified as belonging to clients. If the
   broker fails, these are not the broker's assets and should be returned (#2, #7, #9, #13).
   The cost is time and administration fees, not principal, as long as the books are right.
2. **Pooling risk.** Securities sit in omnibus accounts. If the books are wrong (fraud, error)
   or a custodian or bank fails, the shortfall is shared pro rata among all clients (#2, #4).
   Trading 212 adds a layer: its custodian is Interactive Brokers (#2), so the chain is client,
   Trading 212 Markets Ltd (and its nominee), Interactive Brokers, depository.
3. **Compensation scheme (last resort).** Pays only for assets the firm cannot return, at 90 %
   and up to about EUR 20 000 (#8, #9, #13), and only after eligibility and the claim amount are
   established (#16). The Maxigrid case shows that can take more than a year (#17). The scheme
   does not cover market losses.

### Account size against the limits

Own calculation in `data/coverage_calc.py` (EUR/CZK assumed 23 to 26; the CNB fixing page
was not reachable, log #27). Results:

| Account | EUR | ICF / Irish ICS pays if everything is lost | Uncovered | KDPW pays | Uncovered |
|---------|-----|-------------------------------------------|-----------|-----------|-----------|
| 2 000 CZK | 77 to 87 | 69 to 78 | 8 to 9 EUR | all | 0 |
| 5 000 CZK | 192 to 217 | 173 to 196 | 19 to 22 EUR | all | 0 |
| 50 000 CZK | 1 923 to 2 174 | 1 731 to 1 957 | 192 to 217 EUR | all | 0 |
| 100 000 CZK | 3 846 to 4 348 | 3 462 to 3 913 | 385 to 435 EUR | 3 762 to 4 213 | 85 to 135 EUR |

The EUR 20 000 cap binds only above about 510 000 to 580 000 CZK, five times the user's
maximum. So the absolute cap is irrelevant, and splitting the account across brokers "to stay
under the limit" is not needed. What matters is the 10 % co-insurance, which applies from the
first euro at Trading 212 and IBKR. This is a worst case: it requires the broker to fail **and**
the segregated assets to be missing. In the Beaufort case, eligible retail clients lost nothing
(#18).

### Fractional holdings: the real difference between brokers

- **Trading 212:** fractions are a beneficial interest held in trust like whole shares (#3);
  the legal structure is the same as for whole units. Fractions cannot be transferred to
  another broker and are sold on transfer or closure (#5). In an insolvency, an administrator
  who moves clients to another broker would need to deal with fractions some other way; this is
  not documented (inference, low).
- **XTB:** fractions are a fiduciary right with XTB as legal owner and counterparty (#10), and
  XTB itself says that the law does not shield these instruments from its bankruptcy estate
  and that KDPW would not compensate the fraction (#11). This is a materially weaker position
  than a whole unit at the same broker. The statement is in the Slovak branch's 2023 risk
  declaration; the current Czech declaration could not be found (log #12), so confidence is
  medium. A revised XTB risk declaration took effect on 30.9.2026 (lead, not accessed).
- **IBKR Ireland:** the fractional page gives no legal detail (log #17); whole units are held
  for the exclusive benefit of clients (#13). From about 50 000 CZK whole units of a broad ETF
  are affordable, so fractions are not needed there.

### Tax side-effect of a forced liquidation (inference)

Because Trading 212 fractions are sold on transfer or closure (#5), a forced move (broker
failure, exit from the EU, a change of D4 after a few years) would realise gains. Under the
Czech rules in run 0600 (reviewed), a sale before the 3-year holding period is taxable unless
yearly gross proceeds stay at or below 100 000 CZK, and the holding period restarts for the
replacement position. At this account size the 100 000 CZK exemption probably covers it in
most years, so the cost is small, but it is a reason to prefer whole units for the long-run
passive position. Confidence low (own inference, not checked against a tax source in this run).

### Counter-arguments and limitations

- **Scheme capacity.** The EU Commission itself recorded that some schemes lacked funds or paid
  late (#15). The KDPW fund held about EUR 51.5 million (#12); the size of the Cyprus ICF was not
  found in a primary source (only trade press, rejected). A failure of a broker as large as
  Trading 212 with a large shortfall could exceed a fund's assets and require extraordinary
  contributions, delaying payment further. This was not quantified.
- **No precedent for these three brokers.** No CySEC, Central Bank of Ireland or KNF action
  for client-asset breaches at Trading 212, IBKR Ireland or XTB was found (log #25); a reported
  KNF fine on XTB concerned CFD suitability and product governance, not client assets (aggregator
  sources, not cited). Absence of evidence is not proof.
- **The precedents are small or foreign.** Cyprus ICF cases are small CFD firms; Beaufort is a
  UK case with a stronger scheme (FSCS) that paid distribution costs. A failure of a large
  app broker has not happened in the EU, so the time to recover could differ either way.
- **Operational risk dominates in practice.** Account freezes, outages and API withdrawal (run
  1200: API Terms forbid algorithmic trading) are much more likely than insolvency and are not
  covered by any scheme. This run did not research them.

### Deviations from the pre-registration

- Hypotheses 1 to 3 confirmed. Hypothesis 2 detail: the KDPW payout ceiling is EUR 20 100 (90 %
  of EUR 22 000 above EUR 3 000), not EUR 22 000; the ICF is "the lower of" 90 % or EUR 20 000.
- Hypothesis 4 partly refuted: Trading 212 fractions have the same beneficial-ownership
  structure as whole shares (not a weaker claim), while XTB fractions are clearly weaker than
  expected (outside the KDPW scheme and inside the bankruptcy estate, by XTB's own statement).
- Hypothesis 5 confirmed with a new precedent (Maxigrid) for the Cyprus scheme; MF Global UK
  was not researched.
- Hypothesis 6 confirmed with one refinement: the 10 % co-insurance, not the cap, is the
  relevant uncovered part at these account sizes. New, not expected: the non-transferability
  of Trading 212 fractions and its tax side-effect.
- Not done: the Investor Compensation Schemes Directive wording on EUR-Lex itself (empty
  response; used the UK National Archives copy); Trading 212 Disclosure Notice on share lending
  risks; IBKR Ireland customer agreement on fractional shares. `benchmark.py` was not used: the
  run assesses no strategy and changes no cost parameter.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #5 Trading 212 fractions liquidated on transfer | [1] re-downloaded, cl. 13.3 text searched | Word for word as in the archive; terms still dated 11.12.2026 | None |
| #4 Pro-rata sharing of a custodian shortfall | [1] cl. 16.8 | Confirmed ("you may share proportionately in that shortfall") | None |
| #11 XTB fractions inside the bankruptcy estate, no KDPW cover | [9] re-downloaded | Both sentences confirmed word for word | Kept medium (document from April 2023, SK branch) |
| #9 KDPW payout maximum | [10] re-fetched | "limited to EUR 20,100" confirmed | None |

Extra counter-evidence search (log #26) for EU cases where omnibus clients lost assets in an
investment-firm insolvency: only CSDR Art. 38(6) bank disclosures came back, which describe the
same pro-rata shortfall mechanism as #4. No new counter-evidence. Confidence caps checked:
`primary-old` rows (#10, #11) set to medium; undated pages (#12 to #14) lowered to medium;
#17 split into high for the case facts and low as a forecast.

## Implications for EvilTrade

- **D4 (platform).** The lean survives. Trading 212 (test account) and IBKR Ireland (scaled
  account) both give segregated, beneficially owned holdings plus EUR 20 000 / 90 % schemes; the
  user's maximum of 100 000 CZK is a fifth of the cap. Counterparty risk does not change the
  ranking, which stays driven by cost and API terms (runs 0900, 1200, 1500). Add to the D4 notes:
  **avoid XTB fractional shares** for anything long-term (XTB's own risk declaration, #11).
- **D1 (passive default).** The benchmark ETF itself would be held at the chosen broker, so the
  same rules apply. Practical rules that cost nothing: do not opt in to share lending (#6);
  keep uninvested cash small (#7); once the account allows, hold whole ETF units rather than
  fractions (#3, #5); keep monthly statements so a claim can be proven (#17).
- **Splitting the scaled account across two brokers** is not needed for compensation limits. It
  can still be justified for operational risk (outage, freeze, API withdrawal), which is a
  separate question.
- **Expected cost.** A worst-case total-shortfall loss of about 10 % of the account combined with
  a very low annual probability gives an expected cost far below the 0.15 % FX fee per trade
  already in the model; no change to `BENCHMARK.md` is proposed (own reasoning, low).

Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:

- D4, D1, P3: What does the current XTB Czech risk declaration (version effective 30.9.2026) say
  about fractional rights in XTB's bankruptcy, and has XTB changed the structure?
- D4, D1, P3: Operational and platform risk at Trading 212 and IBKR Ireland (account freezes,
  outages, forced closure, API withdrawal): how often does it happen, how do the terms let the
  broker close an account, and does it justify splitting the scaled account across two brokers?
- D7, D1, P3: If a broker forces the sale of fractional holdings (transfer, closure, failure),
  how are the gain and the 3-year holding test treated under Czech tax law, and can whole units
  be transferred in kind without a taxable event?

## Sources

1. Trading 212 Markets Ltd, "Invest Terms" (EN), last updated 11.12.2026. https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-11, official page (full text, PDF).
2. Trading 212 Markets Ltd, "Investor Compensation Fund" (EN). https://trading212.com/legal-documentation/cy/common/Investor-Compensation-Fund_EN.pdf, accessed 2026-12-11, official page (full text, PDF, undated).
3. Trading 212 Help Centre, "Trading 212 CY - Funds and assets protection". https://helpcentre.trading212.com/hc/en-us/articles/10745031931165-Trading-212-CY-Funds-and-assets-protection, accessed 2026-12-11, official page.
4. Trading 212 Help Centre, "Do I own my shares?". https://helpcentre.trading212.com/hc/en-us/articles/360008702918-Do-I-own-my-shares, accessed 2026-12-11, official page.
5. Trading 212 Help Centre, entities and associated countries. https://helpcentre.trading212.com/hc/en-us/articles/12933782261917, accessed 2026-12-11, official page.
6. Trading 212 Help Centre, "How is my money protected?". https://helpcentre.trading212.com/hc/en-us/articles/360007315158-How-is-my-money-protected, accessed 2026-12-11, official page.
7. XTB S.A., organizační složka, "Základní informace o XTB S.A., organizační složka" (PDF created 2024-08-22). https://www.xtb.com/cz/CZ_Prohlaseni_o__vedomi_investicniho_rizika.pdf, accessed 2026-12-11, official page (full text, PDF).
8. XTB S.A., "Obchodní podmínky", 16 May 2024. https://www.xtb.com/cz/CZ_Obchodni_podminky.pdf, accessed 2026-12-11, official page (full text, PDF).
9. XTB S.A., organizačná zložka, "Deklarácia investičného rizika", 11 April 2023. https://www.xtb.com/sk/deklaracia_investicneho_rizika_sk.pdf, accessed 2026-12-11, official page (full text, PDF, Slovak).
10. KDPW, "Investor Compensation Scheme". https://www.kdpw.pl/en/investor-compensation-scheme.html, accessed 2026-12-11, official page.
11. Interactive Brokers Ireland, "Client Protection". https://interactivebrokers.ie/en/general/security-investor-protection.php, accessed 2026-12-11, official page (undated).
12. European Commission (DG FISMA), "Investor compensation schemes". https://finance.ec.europa.eu/capital-markets-union-and-financial-markets/financial-markets/securities-markets/investor-compensation-schemes_en, accessed 2026-12-11, official page.
13. Directive 97/9/EC of 3 March 1997 on investor-compensation schemes, OJ L 84, 26.3.1997. https://www.legislation.gov.uk/eudr/1997/9/pdfs/eudr_19970009_adopted_en.pdf (UK National Archives copy of the OJ PDF; original https://eur-lex.europa.eu/eli/dir/1997/9/oj returned an empty response), accessed 2026-12-11, full text (public-body copy of the official journal).
14. CySEC, Investor Compensation Fund announcements, incl. "Initiation of the compensation payment process ... Maxigrid Ltd" (20 Oct. 2022). https://www.cysec.gov.cy/en-GB/investor-protection/tae/announcements/, accessed 2026-12-11, official page (list and PDF).
15. FSCS, "Beaufort". https://www.fscs.org.uk/failed-firms/beaufort/, accessed 2026-12-11, official page.
16. FCA, "Information for customers of Beaufort Securities Limited (BSL) and Beaufort Asset Clearing Services Limited (BACSL)", last updated 15/04/2024. https://www.fca.org.uk/news/news-stories/information-customers-beaufort-securities-limited-bsl-and-beaufort-asset-clearing-services-limited, accessed 2026-12-11, official page.

Leads not accessed:
- SII (Stowarzyszenie Inwestorów Indywidualnych), "XTB już oferuje akcje i ETF-y ułamkowe", https://www.sii.org.pl/16372/analizy/newsroom/xtb-juz-oferuje-akcje-i-etf-y-ulamkowe.html (403).
- Current Czech XTB "Prohlášení o vědomí investičního rizika" (effective 30.9.2026), URL not found.
- Trading 212 Disclosure Notice (share lending and QMMF risks); trading212.com/en/about-us (403).
- Size of the Cyprus ICF (no primary source found).
- CNB EUR/CZK fixing (error 503).

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #2, #8, #11 and, at random, #9 and #16: all confirmed (Invest Terms 11.12.2026 cl. 16.7, 16.8; ICF document; XTB SK declaration cl. 4.7, 4.8; KDPW page; Directive 97/9/EC Art. 4(4), 9(2)). No changes.
