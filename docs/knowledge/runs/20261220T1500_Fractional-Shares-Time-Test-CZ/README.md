# Fractional ETF units at Trading 212 and the Czech 3-year time test

- Run: 20261220T1500_Fractional-Shares-Time-Test-CZ
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-076 (also Q-066, Q-060)   Decisions: D7, D1 (passive part), U-12
- Research question: Can a Czech natural person who buys fractional ETF units at Trading 212
  (AutoInvest) use the 3-year time test and the purchase date of each fraction, and is there any
  official Financial Administration or court position on fractional rights?
- Devil's advocate: no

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
