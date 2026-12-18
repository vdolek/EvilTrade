# Licence for own-account trading of commodity futures by a Czech natural person

- Run: 20261218T0600_Commodity-Futures-Licence-CZ
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-150   Decisions: D7, D2, D1
- Research question: Does own-account trading of commodity futures (gold, crude) through IBKR Ireland by a Czech natural person, with no clients, need an investment-firm authorisation or another licence under ZPKT (§ 4b(1)(d) and the "provided as a business" condition) or MiFID II Art. 2, and would a licence requirement move the income to § 7 (GFŘ D-59)?
- Devil's advocate: no

This is research, not legal or tax advice.

Length: about 3 300 words of text outside tables and the source list, slightly above 3 000,
because the "yes" and "no" readings of one statutory term had to be weighed in one place; splitting
the run would have separated the licence answer from its tax consequence.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. **No licence is needed.** The authorisation requirement of ZPKT (and MiFID II Art. 5) bites
     only on a person who provides investment services or performs investment activities
     "as a regular occupation or business on a professional basis" (MiFID II Art. 4(1)(1)) /
     "podnikatelsky" (expected wording of ZPKT § 4 or § 5). The § 4b exemptions (MiFID II
     Art. 2) are exceptions *from* that requirement; they matter only for someone who would
     otherwise be in scope. A private person investing own money through a licensed broker, with
     no clients, no market making, no venue membership and no HFT, does not "deal on own account"
     as a business in the regulatory sense, so the missing commodity carve-out in § 4b(1)(d) does
     not create a licence duty for him. Expected confidence: medium (statute and directive text
     high, application to a private person an inference unless a regulator says it expressly).
  2. ESMA Q&A or Commission material on Art. 2(1)(d)/(j) discusses commodity-derivative own-account
     dealing only for firms (ancillary activity test, main business at group level); I expect no
     text saying a natural person investing privately needs authorisation, and possibly a recital
     or Q&A that says MiFID II does not cover persons who do not act on a professional basis.
  3. The CNB has no decision or guidance against private commodity-futures traders; CNB sanctions
     for "neoprávněné poskytování investičních služeb" concern persons dealing with clients' money.
  4. Consequently the D-59 § 7 route via "missing authorisation" does not open for commodity
     futures, and the § 7 risk stays the same as for index futures (low, run 20261217T0900).
  5. Practical answer: the overlay may hold gold and crude micro futures on the licence question;
     the residual risk is legal uncertainty, not a known rule.
- Why this prior: the structure of MiFID II (Art. 5 authorisation tied to the Art. 4(1)(1)
  definition with "professional basis"); millions of EU retail clients trade commodity futures and
  options at regulated brokers under the retail client category of MiFID II itself (product
  governance, appropriateness), which would make no sense if each needed a licence; run
  20261217T0900 (reviewed) found § 4b(1)(d) text and raised the question without resolving it.
- What would refute or change it: ZPKT wording that defines investment activity or the licence duty
  without a business / professional-basis condition; an ESMA Q&A, Commission FAQ, CNB statement or
  court decision saying that own-account dealing in commodity derivatives by any person (including
  natural persons) needs authorisation unless Art. 2(1)(j) applies; a CNB sanction against a private
  trader. Partial change: if "podnikatelsky" is interpreted by the § 420 Civil Code test
  (soustavně, za účelem zisku), an automated bot could arguably meet it, which would put the answer
  at "uncertain" rather than "no".
- Search plan:
  - Law texts: ZPKT (zakonyprolidi.cz or DirectCase get_law) § 4, § 4b, § 5 and § 6 (licence duty),
    § 2 definitions; MiFID II 2014/65/EU (EUR-Lex) Art. 1, 2(1)(d), 2(1)(j), 4(1)(1), 4(1)(6),
    5, recitals 18 to 22; Directive (EU) 2021/338 amendments to Art. 2(1)(j); Delegated Regulation
    2021/1833 (ancillary activity); Civil Code § 420; ITA § 7; GFŘ D-59.
  - Regulator: ESMA Q&A on MiFID II/MiFIR commodity derivatives topics (Art. 2(1)(d), (j));
    CNB pages on the licence duty / "neoprávněné poskytování investičních služeb", CNB FAQ.
  - Case law and regulator decisions: DirectCase (NSS, CNB decisions if covered, Finanční arbitr)
    with keywords "obchodování na vlastní účet", "komoditní deriváty", "investiční služba
    podnikatelsky", "bez povolení obchodník s cennými papíry".
  - Secondary: Czech commentary on ZPKT § 4b / § 4 (professional journals), EU commentaries on
    "on a professional basis".
  - Opposite answer: searches aimed at finding that own-account commodity-derivative dealing by any
    person requires authorisation ("dealing on own account commodity derivatives authorisation
    required natural person", "ESMA own account commodity derivatives not exempt licence",
    "obchodování na vlastní účet komoditní deriváty povolení fyzická osoba").

## TL;DR

No source found requires a Czech private person who trades commodity futures (gold, crude) with
his own money through a broker to hold a licence, and the EU framework points the same way: the
licence duty covers only investment services provided "podnikatelsky" (ZPKT § 4(1)) or as a
"regular occupation or business on a professional basis" (MiFID II Art. 5(1)), and MiFID II's
scope excludes "any person with a different professional activity" (#1 to #3). But the answer is
**not settled**: the own-account exemption that protects index, bond and FX futures excludes
commodity derivatives (#4, #5), the CNB's own (old) definition of "podnikatelsky" is a bare
"soustavná činnost ... za účelem dosažení zisku" test that a continuous profit-seeking bot fits
literally (#8, #9), and Germany's regulator applies the analogous licence duty to commodity
derivatives regardless of legal form (#15, #16). Overall: licence **most likely not required**
(low confidence, own inference); for non-commodity futures the § 4b(1)(d) exemption applies on its
words (high). Practical answer: build and test the overlay **without commodity futures as the base
case** and treat gold and crude as an optional add-on that needs a written CNB answer before live
use; the § 7 tax risk for the commodity leg rises from "low" to "low, with a specific hook".

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Czech law: investment services are main and ancillary services "poskytované podnikatelsky"; own-account trading (§ 4(2)(c)) is a main service; nobody may provide main services without a CNB authorisation unless the Act says otherwise. | [1] | ZPKT § 4(1), § 4(2)(c), § 4a (version 60, valid 1 Sep to 31 Dec 2026) | primary | high |
| 2 | EU law: authorisation is required for investment services and activities performed "as a regular occupation or business on a professional basis"; an investment firm is a legal person (natural persons only under extra conditions a Member State may set). | [2] | MiFID II Art. 5(1), Art. 4(1)(1) (EUR-Lex wording, valid from 2023-03-23) | primary | high |
| 3 | MiFID II recital 12: the Directive covers undertakings whose regular occupation or business is investment services or activities "on a professional basis"; "Its scope should therefore not cover any person with a different professional activity." Recital 18 exempts "persons administering their own assets" dealing on own account, but only in instruments that are not commodity derivatives. | [3] | OJ L 173, 12.6.2014, recitals 12 and 18 | primary | high (fact of text); interpretation see #19 |
| 4 | The own-account exemption (ZPKT § 4b(1)(d), MiFID II Art. 2(1)(d)) covers instruments "jinými než komoditními deriváty" and only if the person is not a market maker, venue member/participant, HFT trader or dealing when executing client orders. Index, bond and FX futures traded through a broker therefore fall under it. | [1], [2] | ZPKT § 4b(1)(d); MiFID II Art. 2(1)(d) | primary | high |
| 5 | The only own-account exemption for commodity derivatives (§ 4b(1)(j), Art. 2(1)(j)) requires the activity to be ancillary to a "hlavní podnikatelská činnost" of a group that is not financial; a private employee has no such main business. | [1] | ZPKT § 4b(1)(j) bod 1 | primary (text) / own (application) | high for text; low for application |
| 6 | Gold and crude futures are commodity derivatives: "commodity" means fungible deliverable goods "including metals ... and energy". | [17] | Delegated Regulation (EU) 2017/565 Art. 2(1) | primary | high |
| 7 | In Czech law a securities dealer must be a legal person (§ 5(1)); a natural person who without authorisation carries on an activity that needs one commits an offence (§ 157(1)(a)). So if a private person's commodity-futures trading were an investment service, he could not lawfully do it at all. | [1] | ZPKT § 5(1), § 157(1)(a) | primary (text) / own (consequence) | high for text; low for consequence |
| 8 | CNB (2009): an activity that formally matches an investment service is one "pouze v případě, že je vykonávána podnikatelsky", defined as "soustavná činnost provozovaná samostatně jakoukoli osobou vlastním jménem a na vlastní odpovědnost za účelem dosažení zisku" (based on the old Commercial Code § 2). | [7] | Úřední sdělení of 18 Sep 2009, Věstník 12/2009, section III.1 | primary-old | medium |
| 9 | Same communication: a dealer that trades on own account "v rámci správy vlastního majetku" provides the service if the activity "naplní znaky podnikání"; typical examples include "nákup a prodej v závislosti na očekávaném vývoji trhu (tzv. „časová arbitráž“)". This is the strongest text against the hypothesis. | [7] | section III.1.A.3, p. 4 | primary-old | medium |
| 10 | No repeal of the 18 Sep 2009 communication was found in the CNB repeal notices of 2017 and 7 Apr 2025, nor is it in the current list of conduct communications; its current status is unknown. | [8] | Věstník 13/2017, 4/2025; CNB list page | primary | low (absence of evidence) |
| 11 | NSS (2014): "Podnikatelské poskytování je jedním ze znaků investiční služby i v právní úpravě po 1. 7. 2008"; profit purpose is one of its features. A later NSS judgment (2017) cites the CNB 2009 communication on own-account trading in its legal framework. | [9], [10] | NSS 9 Afs 42/2013 para 77; NSS 6 Afs 169/2016 para 36 (passages) | abstract (passage) | low (review 2026-12-18: source not accessible tonight) |
| 12 | Counter-view in litigation: an appellant argued own-account trading is a main investment service "i v situaci, kdy se nejedná o poskytování služby třetím osobám, ale o správu vlastního majetku"; the Supreme Court's answer could not be read (appeal dismissed). In a criminal case the defendant's objection that own-account trading "není vždy investiční službou" did not succeed (appeal rejected as inadmissible); the case concerned associations trading other people's money. | [12], [11] | NS 27 Cdo 3482/2017 para 15 (party argument); NS 5 Tdo 992/2019 (passages) | abstract (passage) | low |
| 13 | CNB enforcement found concerns public-facing activity: offering to buy shares from the public "naplňuje znaky hlavní investiční služby obchodování na vlastní účet" and needs a licence. No CNB decision or warning against a private person trading only his own money was found. | [18] | CNB warning 15 Sep 2017 | primary-old | medium (warning); low (absence) |
| 14 | The 2017 Czech transposition copied MiFID II Art. 2 letter by letter and notes that MiFID II "výjimky výrazně zúžil"; the explanatory report says nothing about natural persons or commodity derivatives. | [6] | MF CR explanatory report 2017, note to point 44 (§ 4b), p. 29 | primary-old | medium |
| 15 | Germany (perspective): BaFin says the licence duty applies "gewerbsmäßig" (lasting activity with profit intent) and that the legal form, including "natürliche Person", does not matter; KWG § 32(1a) sentence 2 makes own-account dealing ("Eigengeschäft") in commodity derivatives licensable on its own. The Merkblatt does not mention private investors. | [5], [4] | BaFin Merkblatt Eigenhandel/Eigengeschäft (Stand Mai 2024), sections 2.a, 2.b bb; KWG § 32(1a) S. 2 | primary-old (BaFin) / primary (KWG) | medium |
| 16 | Tax link: D-59 treats as § 7(1)(c) income "příjmy ze samostatné činnosti ve smyslu § 420 odst. 1 občanského zákoníku provozované bez příslušného podnikatelského oprávnění"; § 420(1) requires activity "živnostenským nebo obdobným způsobem" with intent to do it "soustavně za účelem dosažení zisku". | [16], [14], [15] | D-59 K § 7 point 2, p. 12; OZ § 420(1) v18; ITA § 7(1)(c) v157 | primary-old (D-59) / primary | medium |
| 17 | Order routing through a broker where the person cannot control the "exact fraction of a second of order entry" is not direct electronic access; this supports the § 4b(1)(d) exemption for a retail API bot. | [17] | Delegated Regulation 2017/565 Art. 20(1) | primary | medium (application to IBKR API is own) |
| 18 | Broker material on the MiFID II narrowing of own-account exemptions addresses "non-financial entities", not private clients. | [13] | Sucden Financial circular, p. 1 | secondary (vendor) | low |
| 19 | Own assessment: a private employee trading his own savings through a retail broker account is not performing an investment activity "as a regular occupation or business on a professional basis", so no authorisation is needed even for commodity futures; but the Czech "podnikatelsky" test, if read as the CNB 2009 or § 420 test, could be met by a continuous profit-seeking bot, and no authority has ruled on it. | #1 to #18 | Analysis section 2 | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. How the question is built

Q-150 came from run 20261217T0900 (reviewed), which found that ZPKT § 4b(1)(d) excludes commodity
derivatives from the own-account exemption and asked whether that creates a licence duty for a
private person. The structure of the law answers half of it. An exemption only matters for someone
who would otherwise need a licence. The licence duty (§ 4a ZPKT, Art. 5 MiFID II) attaches to
"investment services", and an activity is an investment service only if it is provided
"podnikatelsky" (#1) or, in EU terms, "as a regular occupation or business on a professional basis"
(#2). So the decisive question is not § 4b but § 4(1): **is a private person's automated
own-money futures trading "podnikatelsky"?** If not, no licence is needed for any futures. If yes,
the index, bond and FX futures are saved by § 4b(1)(d) (#4, #17), but the commodity futures are not
saved by anything (#5), and because a Czech securities dealer must be a legal person (#7), the
private person could not get a licence either: the activity would simply be unlawful for him (an
offence under § 157, #7).

### 2. Is it "podnikatelsky"?

**For "no":**
- MiFID II is the source of the Czech rule and must guide its reading. Its scope is persons whose
  "regular occupation or business" is investment activity "on a professional basis", and it
  expressly should not cover "any person with a different professional activity" (#2, #3). The user
  is an employee whose occupation is something else; he manages his own savings.
- The narrowing of the commodity exemption was aimed at commodity trading firms (recitals 19 to 23
  follow the G20 call to regulate "participants on commodity derivatives markets"; the remaining
  route (j) is written for non-financial groups, #5). Nothing in the recitals, the Czech
  explanatory report (#14) or the broker circular (#18) addresses private clients.
- MiFID II itself treats private individuals trading derivatives as **retail clients** of
  investment firms (product governance, appropriateness, ESMA product intervention). EU brokers
  onboard retail clients for commodity futures (IBKR Ireland offers micro gold and crude futures to
  EU retail clients; run 20261217T1500, reviewed). A reading under which each systematic retail
  client in commodity futures needs an investment-firm licence, which in Czechia a natural person
  cannot even obtain (#7), would make lawful retail commodity-futures trading impossible for active
  Czech individuals. That is an implausible outcome (own inference).
- Czech courts tie "podnikatelsky" to the features of business (#11), and the business concept
  since 2014 (§ 420 OZ) requires activity "živnostenským nebo obdobným způsobem" (#16), which an
  investor dealing only with a broker, with no customers, arguably lacks; the newest NSS decision
  found by run 20261217T0900 (reviewed) rejected frequency and amount alone as making sales a
  business.
- The CNB's enforcement found concerns public-facing activity (#13), and the CNB 2009 text stresses
  a "zákaznický prvek" even in own-account dealing (#9). No sanction against a private own-money
  trader was found (absence of evidence, low).

**For "yes" (the strongest case against the hypothesis):**
- The CNB's 2009 communication defines "podnikatelsky" as continuous, independent, own-name,
  own-risk activity for profit by "jakoukoli osobou" (#8), and lists buying and selling on expected
  market moves as the typical own-account service (#9). A trend bot running all year for profit
  meets every word. The communication was addressed to securities dealers and predates MiFID II
  and the 2014 Civil Code, but it was not found to be repealed (#10) and an NSS judgment from 2017
  still cites it (#11).
- MiFID II recital 18 shows the legislator **did** think about "persons administering their own
  assets" and chose to exempt them only for non-commodity instruments (#3). One can read this as
  meaning such persons are within scope by default and lose the exemption for commodities.
- Germany: BaFin's test for "gewerbsmäßig" is only lasting activity with profit intent, legal form
  including natural persons is irrelevant, and own-account dealing in commodity derivatives is
  licensable in its own right (#15). BaFin does not say a private investor is excluded. Czech
  supervisors could take a similar line.
- In litigation a party has argued that own-account trading of own assets is an investment service
  (#12); the court's view on that point is unknown.

**Weighing.** The "yes" texts are either old national guidance written for licensed dealers, a
recital that can be read both ways, or a foreign regulator, and none of them has been applied to a
private person. The "no" side rests on the Directive's operative scope (Art. 4(1)(1), Art. 5(1),
recital 12) and on the absurd result of the opposite reading. I therefore keep the pre-registered
answer **"no licence needed"**, but lower it from the expected medium to **low** (own inference;
no regulator, court or Q&A states it for private persons). The gap is specific to commodity
derivatives: for index, bond and FX futures, § 4b(1)(d) exempts the user on its words even if the
activity were "podnikatelsky", as long as he is not a venue member, has no DEA (#17), does no HFT
and executes no client orders (#4) (high for the text; the DEA point is medium).

### 3. Consequence for tax (D-59)

The § 7 hook of D-59 point 2 is "samostatná činnost ve smyslu § 420 ... provozovaná bez
příslušného podnikatelského oprávnění" (#16). For non-commodity futures there is no authorisation
that could be missing, so this hook does not exist (run 20261217T0900, reviewed: § 7 risk low). For
commodity futures the two questions are linked: a finding that the activity is "podnikatelsky" and
needs a CNB authorisation would at the same time supply both elements of D-59 point 2, so a tax
office would have a concrete argument for § 7 (tax plus social and health insurance, about 37.8 %
instead of 15 % of profit; 1.3 to 3.8 points of net yearly return per run 20261217T0900, reviewed).
It would also likely spill over to the whole futures account, because the bot is one activity.
Under the "no licence" reading the risk stays as for index futures. Net: commodity futures add a
**specific but unlikely** regulatory and tax tail risk, with a large consequence (an offence under
§ 157 and § 7 treatment), against a diversification benefit that the 15:00 run has to quantify.

### 4. Practical answer for the overlay (Q-147)

- **Base case: no commodity futures.** Use equity index (Eurex FESX/FSXE, FDXS; CME MES), government
  bond (e.g. Eurex FGBL, CME ZN/MTN-type micro or full contracts where sizes allow), and FX futures
  (CME 6E/M6E). These are covered by § 4b(1)(d) on its words.
- **Sensitivity: with gold and crude.** Report the overlay with and without them so the value of
  the commodity leg is known before anyone asks the CNB.
- **Long-only commodity exposure** (e.g. a physically backed gold ETC) is a debt security, not a
  commodity derivative, and is not affected by this question (fact of instrument type; not checked
  in a primary source in this run, so low), but it cannot short, so it does not replace a trend
  overlay's commodity leg.
- **Before live use with commodity futures:** a written CNB query (draft in
  `data/cnb_query_draft.md`) and, at the same time, the tax-adviser opinion already proposed by run
  20261217T0900 (Inbox there). Cost: free and a few thousand CZK; benefit: removes a tail risk that
  could make the activity an offence.
- Keep the conditions of § 4b(1)(d) as hard design rules for every futures bot: orders only through
  the broker's API or platform, no venue membership, no DEA, no co-location, no market making, no
  third-party money or signals sold to others.

### 5. Deviations from the pre-registration

- Prior 1 ("no licence", medium) is kept in direction but lowered to low: the CNB 2009 definition
  (#8, #9) and recital 18 (#3) are stronger counter-texts than expected, and BaFin (#15) does not
  exclude private persons.
- Prior 2 (ESMA Q&A addresses firms only) could not be tested: the ESMA Q&A PDF was not accessible
  (HTTP 429). Listed under leads.
- Prior 3 (no CNB action against private traders) confirmed only as absence of evidence (#13).
- Prior 4 (D-59 route does not open) holds only under the "no licence" reading; under the other
  reading it opens (section 3).
- Prior 5 (overlay may hold gold and crude) changed to "only as an optional add-on, after a CNB
  answer".
- The DirectCase tools hit their quota, so the full texts of NSS 9 Afs 42/2013, NS 27 Cdo 3482/2017
  and NS 5 Tdo 992/2019 could not be read; they are used from passages only (medium or low).
- No benchmark calculation: this run does not assess a strategy, so PROTOCOL 4.4 and the
  `benchmark.py` grid do not apply; the § 7 cost is taken from run 20261217T0900 (reviewed).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 and #4: ZPKT § 4(1) "poskytované podnikatelsky" and § 4b(1)(d) commodity carve-out; #7 § 5(1) | ZPKT v60 raw text, exact-string grep | All three strings match word for word | none |
| #8 and #9: CNB 2009 definition and "časová arbitráž" | Věstník 12/2009 PDF, pdftotext, exact-string grep after whitespace normalisation | Match word for word | none |
| #3: recital 12 and recital 18 | OJ text from the Publications Office, exact-string grep | Match word for word | none |
| Confidence caps | PROTOCOL 4.3 table | Old CNB and BaFin texts set to primary-old (medium); passages to medium or low; own assessment low; #10 and #13 absence claims low | #3 split into text (high) and interpretation (row #19, low) |

Extra counter-evidence search: a German query on private investors and "Eigengeschäft" in
commodity derivatives under KWG § 32(1a) (`data/search_log.md`, row 35). It returned only copies of the statute and no BaFin or court statement that private
investors need a licence, and none that they do not. Conclusion unchanged.

## Implications for EvilTrade

- **D7 (tax and legal set-up):** add a rule: a live bot holds **no commodity futures** until a
  written CNB answer (or equivalent authority) confirms that private own-account trading is not an
  investment service; keep the § 4b(1)(d) conditions (no venue membership, no DEA, no HFT, no client
  orders, no third-party money) as hard design rules. Index, bond and FX futures: no licence needed
  (high for the text, low for the overall "not podnikatelsky" reading, which is not needed for them).
- **D2 (markets):** the overlay's market universe for the base case is equity index, government
  bond and FX futures; gold and crude only as a tested option.
- **D1:** unchanged by this run; the 15:00 run (Q-147) should report the overlay with and without
  commodities, so that the value of the commodity leg is known.
- **Benchmark:** not applicable (no strategy assessed).
- Questions for the user: None now. If Q-147 finds that gold and crude add materially to the
  overlay, the review may ask the user whether he wants to send the CNB query in
  `data/cnb_query_draft.md` (free) before any live use.

## Open questions

- 2026-12-18 | 20261218T0600_Commodity-Futures-Licence-CZ | Strategies | D1, D2 | P2 | For Q-147 and any later overlay: how much of the trend overlay's benefit (return, drawdown, correlation to equities) comes from commodity futures, i.e. what is lost if the overlay holds only equity index, government bond and FX futures (commodities legally uncertain for a private person, run 20261218T0600)?
- 2026-12-18 | 20261218T0600_Commodity-Futures-Licence-CZ | CZ regulation and taxes | D7 | P3 (P2 if commodities stay in the overlay) | Does the ESMA Q&A on MiFID II commodity derivatives topics (ESMA70-872942901-28) or the FCA's PERG 13 say anything about private individuals dealing on own account in commodity derivatives, and is the CNB communication of 18 Sep 2009 (Věstník 12/2009) still applied? Both were not accessible in run 20261218T0600.

## Sources

1. Zákon č. 256/2004 Sb., o podnikání na kapitálovém trhu (ZPKT), version 60, valid 1 Sep to
   31 Dec 2026. zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/2004-256 . Accessed 2026-12-18.
   Official page (consolidated text), full text.
2. Directive 2014/65/EU (MiFID II), Art. 2(1)(d), Art. 4(1)(1), Art. 5(1), current consolidated
   EUR-Lex wording (valid from 2023-03-23 / 2024-03-28) as served by DirectCase get_law.
   https://www.directcase.ai/app/laws/eu-en?code=32014L0065 . Accessed 2026-12-18. Full text of
   those provisions (copy of EUR-Lex wording; original: https://eur-lex.europa.eu/eli/dir/2014/65/oj ,
   not reachable by script, HTTP 202).
3. Directive 2014/65/EU, original text, OJ L 173, 12.6.2014, Publications Office of the EU (Cellar).
   http://publications.europa.eu/resource/celex/32014L0065.ENG . Accessed 2026-12-18. Full text.
4. Kreditwesengesetz § 32, Bundesamt für Justiz, gesetze-im-internet.de.
   https://www.gesetze-im-internet.de/kredwg/__32.html . Accessed 2026-12-18. Official page.
5. BaFin, Merkblatt "Hinweise zu den Tatbeständen des Eigenhandels und des Eigengeschäfts",
   Stand Mai 2024 (geändert 06.05.2024).
   https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Merkblatt/mb_110322_eigenhandel_eigengeschaeft_neu.html .
   Accessed 2026-12-18. Official page, full text.
6. Ministerstvo financí ČR, důvodová zpráva k návrhu zákona, kterým se mění zákon č. 256/2004 Sb.
   (Act 204/2017), version May 2017.
   https://www.mfcr.cz/assets/cs/media/Navrh_2017_DZ-k-navrhu-zakona-kterym-se-meni-zakon-c-256-2004-Sb-2017-05.pdf .
   Accessed 2026-12-18. Full text.
7. Česká národní banka, Úřední sdělení ze dne 18. září 2009 k povolení k činnosti obchodníka
   s cennými papíry, Věstník ČNB částka 12/2009.
   https://www.cnb.cz/export/sites/cnb/cs/legislativa/.galleries/Vestnik-CNB/2009/v_2009_12_21609560.pdf .
   Accessed 2026-12-18. Full text (3 pages as published in this issue).
8. Česká národní banka, repeal notices: Věstník 4/2025 (7 Apr 2025)
   https://www.cnb.cz/export/sites/cnb/cs/legislativa/.galleries/Vestnik-CNB/2025/vestnik_2025_04_20725560.pdf ,
   Věstník 13/2017 https://www.cnb.cz/export/sites/cnb/cs/legislativa/.galleries/Vestnik-CNB/2017/vestnik_2017_13_21617560.pdf ,
   list page https://www.cnb.cz/cs/legislativa/vykon-cinnosti-a-obezretnostni-pravidla/vykon-cinnosti-a-obezretnostni-pravidla-uredni-sdeleni-cnb/ .
   Accessed 2026-12-18. Full text.
9. NSS, 9 Afs 42/2013, judgment of 23 Oct 2014. https://www.directcase.ai/app/d/cz_cs_nss/7156 .
   Accessed 2026-12-18. Abstract only (verbatim passages; full text not accessible, tool quota).
10. NSS, 6 Afs 169/2016, judgment of 1 Mar 2017. https://www.directcase.ai/app/d/cz_cs_nss/95972 .
    Accessed 2026-12-18. Abstract only (passage).
11. NS, 5 Tdo 992/2019, order of 29 Jul 2020 (rejected as inadmissible).
    https://www.directcase.ai/app/d/cz_cs_ns/101668 . Accessed 2026-12-18. Abstract only (passages).
12. NS, 27 Cdo 3482/2017, order of 25 Apr 2019 (dismissed).
    https://www.directcase.ai/app/d/cz_cs_ns/64300 . Accessed 2026-12-18. Abstract only (passage
    with a party's argument; the court's reasoning not read).
13. Sucden Financial, Information Circular "MIFID II – Removal of own account dealing exemptions"
    (undated, pre-2018). https://www.sucdenfinancial.com/media/zslf253t/final-information-circular-mifid-ii-removal-of-own-account-dealing-exemp.pdf .
    Accessed 2026-12-18. Full text (broker material, context only).
14. Zákon č. 89/2012 Sb., občanský zákoník, version 18 (valid 1 Jan to 31 Dec 2026), § 420.
    https://www.zakonyprolidi.cz/cs/2012-89 . Accessed 2026-12-18. Official page, full text.
15. Zákon č. 586/1992 Sb., o daních z příjmů, version 157 (valid 1 Aug to 31 Dec 2026), § 7.
    https://www.zakonyprolidi.cz/cs/1992-586 . Accessed 2026-12-18. Official page, full text.
16. GFŘ, Pokyn D-59, č. j. 75325/22/7100-10111-702407 (2022).
    https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf .
    Accessed 2026-12-18. Full text.
17. Commission Delegated Regulation (EU) 2017/565, original text, Publications Office (Cellar).
    http://publications.europa.eu/resource/celex/32017R0565.ENG . Accessed 2026-12-18. Full text.
18. Česká národní banka, "Upozornění na nabídky odkupu akcií", 15 Sep 2017.
    https://www.cnb.cz/cs/dohled-financni-trh/ochrana-spotrebitele/upozorneni/Upozorneni-na-nabidky-odkupu-akcii .
    Accessed 2026-12-18. Official page, full text.

Earlier runs used (reviewed): 20261217T0900_Bot-Trading-Business-Income-Risk-CZ (§ 7 cost,
NSS 2025 line), 20261217T1500_Micro-Futures-Access-EU-Retail (retail access to micro futures).

Leads not accessed:
- ESMA, Questions and Answers on MiFID II and MiFIR commodity derivatives topics
  (ESMA70-872942901-28), esma.europa.eu PDF: HTTP 429 challenge.
- FCA Handbook PERG 13 (MiFID perimeter guidance, own-account dealing): JavaScript-only page.
- Full texts of NSS 9 Afs 42/2013, NS 27 Cdo 3482/2017, NS 5 Tdo 992/2019 (DirectCase quota;
  nssoud.cz / nsoud.cz search pages not scriptable).
- Delegated Regulation (EU) 2021/1833 (ancillary activity criteria), not opened.

## Review note (2026-12-18, review 20261218T2100)

Row 11 (NSS 9 Afs 42/2013 para 77) could not be re-opened tonight (DirectCase quota exhausted); its confidence is lowered from medium to low (PROTOCOL 7.3). The conclusion does not rest on it: rows 1, 4, 9 and 14 were re-opened (zakonyprolidi ZPKT, CNB Věstník 12/2009 PDF, MF explanatory report 2017) and confirmed word for word.
