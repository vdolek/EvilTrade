# Business-income reclassification risk of an autonomous trading bot (CZ natural person)

- Run: 20261217T0900_Bot-Trading-Business-Income-Risk-CZ
- Status: in progress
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
