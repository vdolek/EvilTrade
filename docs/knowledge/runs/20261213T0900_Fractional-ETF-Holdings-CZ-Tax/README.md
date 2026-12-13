# Fractional ETF holdings and the Czech securities tax exemptions

- Run: 20261213T0900_Fractional-ETF-Holdings-CZ-Tax
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-066, Q-060   Decisions: D7, D4
- Research question: Do fractional ETF holdings (Trading 212 beneficial interest held on trust; Revolut and IBKR fractions) count as "cenný papír" for the 100 000 CZK gross-proceeds and 3-year exemptions in § 4(1) of the Czech Income Tax Act, and how is a forced sale of fractions treated?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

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
