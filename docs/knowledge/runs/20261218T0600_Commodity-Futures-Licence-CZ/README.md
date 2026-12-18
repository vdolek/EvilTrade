# Licence for own-account trading of commodity futures by a Czech natural person

- Run: 20261218T0600_Commodity-Futures-Licence-CZ
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-150   Decisions: D7, D2, D1
- Research question: Does own-account trading of commodity futures (gold, crude) through IBKR Ireland by a Czech natural person, with no clients, need an investment-firm authorisation or another licence under ZPKT (§ 4b(1)(d) and the "provided as a business" condition) or MiFID II Art. 2, and would a licence requirement move the income to § 7 (GFŘ D-59)?
- Devil's advocate: no

This is research, not legal or tax advice.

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
