# Fractional ETF units at Trading 212 and the Czech 3-year time test

- Run: 20261220T1500_Fractional-Shares-Time-Test-CZ
- Status: complete
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-076 (also Q-066, Q-060)   Decisions: D7, D1 (passive part), U-12
- Research question: Can a Czech natural person who buys fractional ETF units at Trading 212
  (AutoInvest) use the 3-year time test and the purchase date of each fraction, and is there any
  official Financial Administration or court position on fractional rights?
- Devil's advocate: no
- Length: about 3 900 words including the pre-registration, the 14-row findings table and the source list; the prose is within the limit, and the topic (fractions plus lot matching) belongs to one decision (D7), so it was not split.

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** (1) There is still no binding official position: no GFŘ
  methodological instruction, no KV KDP minute and no NSS / NS / ÚS decision that rules on whether
  a fractional ETF holding is a "cenný papír" for § 4(1)(u) ZDP. (2) Trading 212's current Invest
  Terms still describe fractions as a beneficial interest held on trust, the same form as whole
  units, and say nothing about per-fraction dates; the only statement on dates is the support
  e-mail of 2026-12-14 (each fill keeps its execution date). (3) Best reading stays: fractions
  count as securities, each buy is its own lot with its own date (FIFO), confidence low; the
  cheapest safe practice is unchanged from U-12 (AutoInvest until a contribution reaches one
  unit, then whole units; per-lot records from order history).
- **Why this prior:** runs 20261213T0900 and 20261214T0300 searched the statute, 29 KV KDP minutes
  (2021 to 2026) and case law by meaning and found nothing; secondary sources contradicted each
  other; Czech tax law has no definition of "cenný papír" and the ZDP has no fraction rule.
- **What would refute or change it:** a GFŘ statement, Financial Administration news item, KV KDP
  minute (incl. before 2021) or court decision that addresses fractions; a readable penize.cz
  article 460293 quoting such a statement (either direction); a change in Trading 212's terms
  that makes fractions a contractual claim, a derivative or a co-ownership share; a court
  decision treating nominee-held or omnibus holdings as not the taxpayer's securities; evidence
  that the Financial Administration pools lots (average cost) rather than per-lot matching.
- **Search plan:**
  1. Trading 212 current Invest Terms / Terms of Business (fractions clauses 13.x, nominee 16.x),
     order-execution policy, help-centre page on fractional shares; compare with the 11.12.2026
     version used by run 13/0900.
  2. financnisprava.gov.cz: search "frakce", "frakční akcie", "zlomek akcie", "časový test",
     news and press releases; GFŘ D-59 and D-22 instructions on § 4 and § 10; KV KDP minutes before
     2021 (KDP ČR site) searched for "frak", "zlom".
  3. DirectCase: keyword and vector search of NSS, NS, ÚS, regional courts and Finanční arbitr for
     "frakční akcie", "zlomek akcie", "frakce cenného papíru", "časový test" + "podíl", and for
     nominee / omnibus custody ("svěřenský", "nominee", "hromadný účet") in tax cases.
  4. Retry the leads not accessed: penize.cz 460293, epravo.cz 116768.
  5. Lot matching: law and GFŘ guidance on how the 3-year test identifies the sold unit when the
     same security was bought several times (FIFO, identification, average) — does each fraction
     buy keep its own acquisition date?
  6. **Opposite answer:** searches aimed at a position that fractions are NOT securities or lose
     the time test ("frakce nelze časový test", "frakční akcie daň bez osvobození", "zlomky akcií
     jiná věc", "frakce pohledávka vůči brokerovi"), and at foreign tax authorities' treatment
     (e.g. German BMF, Austrian BMF) as a cross-check of how fractions are classified.
  Sources: law texts (zakonyprolidi.cz / DirectCase get_law), financnisprava.gov.cz, KDP ČR,
  court decisions, Trading 212 official terms; secondary sources only as leads (capped).

## TL;DR

No Financial Administration statement, coordination-committee (KV KDP) minute or court decision
on fractional shares exists in the sources this run could open: the KV KDP minutes of 2015 to 2020
(35 files, searched here) and of 2021 to 2026 (run 13/0900) never mention fractions, and keyword
searches of all Czech court collections for "frakční akcie" and "zlomek akcie" find nothing on
point (#6, #12). Trading 212's terms are unchanged since 11 December 2026: the client is the
beneficial owner of a fraction of a whole share that Trading 212 holds, and its help centre
describes the whole share as held "for you and any other owners, divided according to each
person's share" (#2, #3). The best reading therefore stays that fractions are securities and that
each buy is its own lot, supported by the Supreme Court's view that client assets with a
securities dealer belong to the client and are not mere claims (#10) and by the Constitutional
Court's "in dubio mitius" rule (#11), but confidence stays low. **New and more important than the
fraction question:** the law has no rule for which of many identical units is sold, and the
Financial Administration stated in 2020, for gradually bought company shares, that accounting
methods (FIFO, average) are "nepřijatelná" for § 10 income and only a cost-ratio split is allowed
(#7). If a tax office applied that to ETF units, a monthly saver who sells part of the holding
while still buying would pay tax on about 1.2 % to 1.4 % of the proceeds instead of nothing under
FIFO (#14, own); a regional court in 2026 took the FIFO-like view for real estate (#9).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The time test exempts "příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru ... dobu 3 let"; the provision names exceptions (inheritance, fund mergers, share exchange of equal nominal value) but has no rule on fractions or on which of several identical units is sold. | [1] | ZDP § 4 odst. 1 písm. u), version 157 (1.8.2026 to 31.12.2026) | primary | high |
| 2 | Trading 212's Invest Terms are still the version "last updated and published on 11.12.2026": for fractions the client has "the sole beneficial interest ... in proportion to the fractional interest in the whole share" (cl. 13.2), fractions "are not transferable" (cl. 13.3), and where the issuer's law has no fractions Trading 212 holds "the legal ownership of the whole Share" and the client "will be the beneficial owner of the Fractional Share" (cl. 13.4). Nothing on acquisition dates of fractions. | [2] | cl. 13.2 to 13.4; final clause (date) | primary | high |
| 3 | Trading 212's help centre: "Trading 212 will always hold the relevant whole share for you and any other owners, divided according to each person's share", and Trading 212 executes "all fractional share orders internally". | [4] | "Can I trade with fractional shares?", section "What are fractional shares? (Key info)" | primary (undated page) | medium |
| 4 | Only whole shares can be transferred to another broker; fractions must be sold. | [5] | "What is a portfolio transfer?", section "Can I transfer my fractional shares?" | primary (undated page) | medium |
| 5 | AutoInvest and Pies buy a fraction only "If the funds are insufficient for a whole share". | [3] | Pies and AutoInvest Terms (02.12.2026), cl. 3.6 and 4.8 | primary | high |
| 6 | None of the 35 KV KDP minute files of 2015 to 2020 mentions fractional shares ("frakc", "frakč", "zlomek", "zlomk"; one unrelated hit). Together with run 13/0900 (2021 to 2026), no KV KDP minute from 2015 to 2026 deals with fractions. | [6] | full-text search of all files on the year pages 2015 to 2020 | primary (documents), own (search) | medium |
| 7 | KV KDP contribution 558B/29.01.20 (gradually bought company share, § 4(1)(s)): GFŘ "Aplikace účetních metod je v případě příjmu podle § 10 nepřijatelná" and only the cost-ratio method (para. 4.1.3 / 4.2.3) may be used; closed as "částečný souhlas" in June 2020. | [7] | minute of 17.6.2020, contribution 558B, "Stanovisko GFŘ" | primary-old | medium |
| 8 | GFŘ instruction D-59: the acquisition date of a book-entry security is "den zápisu tohoto cenného papíru na majetkový účet ... tj. připsáním na účet majitele". | [8] | D-59 (č. j. 75325/22/7100-10111-702407), "K § 4 odst. 1", point e) | primary-old | medium |
| 9 | Krajský soud v Ostravě, 25 Af 16/2025 (26 Aug 2026): for a real-estate share acquired in steps the time test "se posuzuje samostatně ve vztahu ke každé jeho postupně nabyté části", and a FIFO-like order is "nikoliv o mechanické převzetí účetní metody, jak uvedl žalovaný" but an interpretation of § 4(1)(b). Regional court, real estate, not securities. | [9] | headnote; paras. 17 and 18 | copy (database record) | medium (and reviewed in run 14/0300) |
| 10 | Nejvyšší soud: client property ("zákaznický majetek") with a securities dealer is owned by the client, who does not have "(pouze) pohledávku" against the dealer, and it does not matter that it was pooled with other clients' property "na jednom společném účtu". Czech law on Czech dealers; applies to a foreign nominee only by analogy. | [10] | 29 ICdo 196/2023 (31.3.2026), para. 11, restating 29 Cdo 4229/2013 | copy (database record) | medium |
| 11 | Ústavní soud: where the law allows two readings, tax authorities must "v případě pochybností postupovat mírněji (in dubio mitius)"; the nález annulled an NSS judgment (5 Afs 33/2004) that had taxed income from an assigned claim arising from a securities sale. | [11] | IV. ÚS 650/05 (16.8.2007), headnote; NSS 5 Afs 33/2004 reasoning | copy (database record) | medium |
| 12 | No Czech court decision on fractional shares: keyword searches "frakční akcie" (2 unrelated hits) and "zlomek akcie" (10 unrelated hits) across all Czech and EU collections, and two meaning-based searches. | search log #1 to #5, #27 | n/a | own | low |
| 13 | Trading 212 support (written, 2026-12-14): fractional purchases of one ETF "are aggregated into a single combined position quantity", and "Each individual fill retains its own original execution date and timestamp in your Order History". | [12] | repository archive, reply point 3 | secondary (support e-mail, not terms) | medium |
| 14 | Own calculation: monthly 5 000 CZK into the benchmark ETF at 7 % gross; selling 20 % or 50 % of the holding after 10 to 20 years costs 0 CZK tax under FIFO, 0.12 % to 0.35 % of proceeds under a quantity average and 1.17 % to 1.34 % under the GFŘ cost-ratio method; a full sale after 15 years costs 2 953 CZK (FIFO) against 19 356 CZK (cost ratio). | own | data/lot_method.py, data/lot_method_output.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Is a Trading 212 fraction a "cenný papír"?

Nothing new settles it. The statute attaches the time test to "tohoto cenného papíru" (#1) and has
no fraction rule; the Financial Administration has published nothing (#6), and no court has ruled
(#12). Trading 212's documents are unchanged from the version run 13/0900 analysed (#2) and add
one helpful sentence in the help centre: the whole share is held "for you and any other owners,
divided according to each person's share" (#3). That is the language of co-ownership of an
identified security, the first of the three readings in run 13/0900, not of a contractual claim
or a derivative. Two court lines found in this run support the taxpayer's side:

- the Supreme Court's view that assets a client entrusts to a securities dealer belong to the
  client and are not a mere claim, even when pooled on one account (#10). It concerns Czech
  dealers under Czech law, so it is an analogy for a Cyprus firm with a German custodian, but it
  is exactly the argument against reading "fraction = claim against the broker";
- the Constitutional Court's "in dubio mitius" rule (#11): where the law genuinely allows two
  readings, the milder one wins. A tax office that wanted to deny the exemption would have to
  show that the fraction is not a security, not merely that the law is silent.

**Counter-arguments.** Trading 212 executes fractional orders internally (#3) and fractions cannot
be transferred (#2, #4); both point towards a platform-bound right. The NSS reads § 4 exemptions
literally (3 Afs 177/2022, run 13/0900) and in 5 Afs 33/2004 refused the securities exemption for
income that was legally a claim (#11), although the Constitutional Court annulled that judgment.
The penize.cz article that reportedly quotes a negative Financial Administration view still could
not be read: the site refused access, and an attempt to read an archived copy was blocked by the
session's permission policy, so it supports nothing (search log #9 to #12). Net: best reading
unchanged (fractions count), confidence low, worst case as in run 13/0900 (about 0.8 points a year
off the benchmark over 10 years for a fully fractional holding).

### 2. Does each fraction keep its own purchase date?

As a matter of records, yes: Trading 212 says each fill keeps its execution date in order and
transaction history (#13), and the positions endpoint's `initialFillDate` is not a lot date (D7
rule already in DECISIONS.md). D-59 dates a book-entry security by its registration "na účet
majitele" (#8); a Trading 212 client has no own account in a central register, so the practical
evidence is the broker's execution record, with settlement normally two days later. The 3-year
margin should therefore be counted from the later settlement date to be safe (own inference,
low). Aggregation (0.4 + 0.6 = 1.0) is about the displayed quantity; it does not give the merged
unit one date.

### 3. The real gap: lot matching

The question that matters more than fractions is how the 3-year test identifies the sold unit
when the same ETF was bought in many lots. The ZDP has no rule (#1; run 14/0300 found none in D-59
either). Earlier runs and the D7 tax-module rules assume FIFO per lot. This run found the one
official statement close to the point, and it goes against that assumption: for a gradually
bought company share the GFŘ called accounting methods (FIFO and average) "nepřijatelná" for § 10
income and allowed only a split in the ratio of acquisition costs (#7). The statement concerns
§ 4(1)(s) company shares, whose single indivisible "podíl" grows by purchases, and the GFŘ based it
on the wording about acquisition price in that letter; ETF units are separate fungible units, so
transfer to securities is uncertain. On the other side, a regional court in 2026 applied a
part-by-part, FIFO-like time test to a real-estate share against the tax authority's objection
(#9), and the Constitutional Court's milder-reading rule (#11) also favours FIFO, which is the
reading most favourable to the taxpayer.

What it costs (#14, own, low): for a monthly saver who sells the whole holding, FIFO and a
quantity average give the same tax (only the last 36 months of buys are taxed), but the cost-ratio
method taxes about six times more (19 356 against 2 953 CZK after 15 years at 5 000 CZK a month),
because it allocates proceeds by cost and the recent, little-grown lots carry a large share of
cost. For a partial sale while still contributing, FIFO gives zero tax and the cost ratio about
1.2 % to 1.4 % of the proceeds. For the user (buy and hold, U-10; buys more in a crash, U-11) this
is relevant only if he ever sells part of the ETF while monthly buying continues, or sells
everything within three years of his last buys.

**Zero-cost mitigation (own inference, low):** keep the lots to be sold free of recent buys. Two
simple ways: (a) stop buying the ETF you plan to sell at least three years before the sale and
direct new contributions to an equivalent all-world ETF with a different ISIN (DECISIONS D2 names
Amundi Prime All Country World and SPDR MSCI ACWI as acceptable equivalents; their Trading 212
availability is unchecked); then every unit sold has passed the test under any method; (b) for an
unplanned sale there is no unit count that is safe under the cost ratio (every unit carries the
same mix), so record the method used and keep the alternative computation. The bot's tax module should keep per-fill lots and compute both FIFO and
the cost-ratio result before any sale.

### Deviations from the pre-registration

- Prior confirmed on points (1) and (2): no official position, terms unchanged, per-fill dates
  only in the support e-mail and the records.
- Prior partly refuted on point (3): the "FIFO per lot" assumption is weaker than D7 says; the only
  official statement near the point rejects accounting methods for § 10 income (#7).
- Not done: foreign tax-authority cross-check (two searches found nothing usable); the penize.cz
  and epravo.cz articles (refused; archive copy blocked by the permission policy); KV KDP minutes
  before 2015 (fractional trading at retail brokers started around 2019, so low value); full texts
  of the court decisions (database document limit reached; passages from search results used,
  marked as copies).
- No strategy was assessed, so the 4.4 checklist does not apply. `tools/benchmark.py --grid` was
  run with BENCHMARK.md defaults only to record the standard grid (data/benchmark_grid.txt); the
  lot-method effect is computed separately in data/lot_method.py (parameters there: 5 000 CZK a
  month, 7 % gross, TER 0.14 % from BENCHMARK.md, 15 % tax, no 100 000 CZK limit per U-14).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 Trading 212 cl. 13.4 beneficial owner | Invest Terms PDF, downloaded again 2026-12-20 | Word for word: "we will hold the legal ownership of the whole Share and hold on your behalf the proportion that corresponds to your Fractional Share. This means that you will be the beneficial owner of the Fractional Share you hold with us." | None |
| #7 GFŘ rejects accounting methods | ZAPIS_KV_KDP-06_2020.docx, downloaded again | Word for word: "Aplikace účetních metod je v případě příjmu podle § 10 nepřijatelná." and "lze výhradně použít poměrovou metodu" | None; scope (company shares) stated in the row |
| #8 D-59 acquisition date | Pokyn_GFR-D-59.pdf, downloaded again | Word for word: "u zaknihovaných cenných papírů den zápisu tohoto cenného papíru na majetkový účet ... tj. připsáním na účet majitele" | None |
| #4 only whole shares transferable | help-centre page, fetched again | "No, only whole shares can be transferred." | None |

Extra counter-evidence search (search log #27): a meaning-based search for decisions holding that
income from a right to a share held by a dealer is not a securities sale (NSS, ÚS, from 2018)
returned only company-share and share-exchange cases; nothing against the conclusion. Confidence
caps checked: #3 and #4 lowered to medium (undated pages); #7 and #8 are guidance from 2020 and
2022 (primary-old, medium); #9 to #11 are database copies (medium); #12 and #14 own (low).

## Implications for EvilTrade

- **D7 (tax):** keep "fractions: best reading securities, low", and add: (1) no KV KDP minute
  2015 to 2026 and no court decision on fractions; (2) **lot matching is unsettled**: the GFŘ
  rejected FIFO and average for § 10 income in a company-share case (2020) and required a
  cost-ratio split; a regional court (2026, real estate) took the FIFO-like view; (3) tax-module
  rule: store every fill as a lot with execution and settlement date, and before any sale compute
  the tax under FIFO and under the cost ratio; (4) count the 3 years from settlement.
- **D1 passive part, U-12:** AutoInvest plus whole units by hand stays right. The cheaper
  protection is about lots, not fractions: avoid selling an ETF that still receives monthly buys;
  if a sale is foreseeable, switch new money to an equivalent ETF with a different ISIN three
  years before.
- **Benchmark:** unchanged for a holder who never sells within three years of the last buy. A
  partial sale during contributions could cost up to about 1.3 % of the proceeds under the
  cost-ratio reading (own, low).
- **Questions for the user:** Do you expect to sell part of the ETF holding at some point while
  still buying monthly (for example to fund a purchase)? If yes, the research recommends sending
  new contributions into a second, equivalent all-world ETF from about three years before that
  sale; if no, nothing changes.

## Open questions

- 2026-12-20 | 20261220T1500_Fractional-Shares-Time-Test-CZ | CZ regulation and taxes | D7 | P2 | Which lot-matching method applies to the 3-year test for identical securities bought in many lots (FIFO, quantity average or the GFŘ cost-ratio split of KV KDP 558B/29.01.20, which called accounting methods "nepřijatelná" for § 10 income)? Search for a GFŘ or court position specific to securities (KV KDP minutes before 2015, NSS, tax-adviser journals) and decide the default of the bot's tax module; a partial sale during contributions costs 0 % (FIFO) versus about 1.2 % to 1.4 % of proceeds (cost ratio).
- 2026-12-20 | 20261220T1500_Fractional-Shares-Time-Test-CZ | Platforms and fees | D2, D7 | P3 | Is an equivalent all-world UCITS ETF with a different ISIN (Amundi Prime All Country World, SPDR MSCI ACWI) available at Trading 212 in AutoInvest, so that new contributions can be redirected three years before a planned sale of VWCE (lot-matching mitigation)?

## Sources

1. Act No. 586/1992 Coll., Income Tax Act, version 157 (valid 1.8.2026 to 31.12.2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-20, full text (law).
2. Trading 212 Markets Ltd, "Invest Terms", last updated and published 11.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-20, full text (PDF).
3. Trading 212 Markets Ltd, "Pies and AutoInvest Terms", last updated and published 02.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Pies-and-AutoInvest-Terms_EN.pdf, accessed 2026-12-20, full text (PDF).
4. Trading 212 Help Centre, "Can I trade with fractional shares?" (undated), https://helpcentre.trading212.com/hc/en-us/articles/9511997937437, accessed 2026-12-20, official page.
5. Trading 212 Help Centre, "What is a portfolio transfer?" (undated), https://helpcentre.trading212.com/hc/en-us/articles/16105401083805, accessed 2026-12-20, official page.
6. Finanční správa, KV KDP "Zápisy z jednání", year pages 2015 to 2020 (https://financnisprava.gov.cz/cs/dane/prispevky-kv-kdp/zapisy-z-jednani/2015 ... /2020) and 35 linked minute files, accessed 2026-12-20, official page (full text).
7. Finanční správa, minute of the KV KDP meeting closed 17.6.2020, contribution 558B/29.01.20, https://financnisprava.gov.cz/assets/cs/prilohy/d-prispevky-kv-kdp/ZAPIS_KV_KDP-06_2020.docx, accessed 2026-12-20, official page (full text).
8. GFŘ, Pokyn D-59, č. j. 75325/22/7100-10111-702407, https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf, accessed 2026-12-20, full text.
9. Krajský soud v Ostravě, 25 Af 16/2025 of 26.8.2026, DirectCase record https://www.directcase.ai/app/d/cz_cs_nss/169403 (search-result passages), accessed 2026-12-20, third-party copy (original at https://vyhledavac.nssoud.cz, not opened).
10. Nejvyšší soud, 29 ICdo 196/2023 of 31.3.2026, DirectCase record https://www.directcase.ai/app/d/cz_cs_ns/13650 (search-result passages), accessed 2026-12-20, third-party copy (original at https://www.nsoud.cz, not opened).
11. Ústavní soud, IV. ÚS 650/05 of 16.8.2007 (https://www.directcase.ai/app/d/cz_cs_us/67448) and Nejvyšší správní soud, 5 Afs 33/2004 of 27.6.2005 (https://www.directcase.ai/app/d/cz_cs_nss/67732), search-result passages and headnote, accessed 2026-12-20, third-party copy (originals at https://nalus.usoud.cz and https://vyhledavac.nssoud.cz, not opened).
12. Trading 212 support reply to the user, 2026-12-14, archived verbatim in this repository: [correspondence/20261214_Trading212-Support-U8.md](../../correspondence/20261214_Trading212-Support-U8.md), accessed 2026-12-20, third-party copy (repository archive of an e-mail).

Reviewed runs used for context: 20261213T0900 (fraction readings, worst case), 20261214T0300 (no lot rule in ITA or D-59; 25 Af 16/2025), 20261214T1500 (AutoInvest whole units).

Leads not accessed:
- penize.cz article 460293 on fractions (HTTP 403; an archived copy at web.archive.org exists, snapshot 2026-11-16, but reading it was blocked by this session's permission policy).
- epravo.cz, "Nástin problematiky tzv. frakčních akcií" (HTTP 403; archived snapshot 2026-06-15 exists, not read for the same reason).
- Full texts of the court decisions above (DirectCase document limit reached; originals not opened).
