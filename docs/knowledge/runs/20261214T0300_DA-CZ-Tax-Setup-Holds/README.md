# Devil's advocate: can the leading Czech tax set-up (D7) fail for this user in 2026 to 2027?

- Run: 20261214T0300_DA-CZ-Tax-Setup-Holds
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-074, Q-076   Decisions: D7 (also D1, D4)
- Research question: Can the leading tax set-up (non-business natural person, s. 10 ITA, 3-year and 100 000 CZK exemptions, per-lot records, whole units) fail for this user in 2026 to 2027?
- Devil's advocate: yes (target: D7 "the tax set-up works"; positive lean)
- Plan: today's plan row for 03:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **The core of D7 survives.** For tax years 2026 and 2027 the
  s. 10 classification, the 3-year time test (s. 4(1)(u)) and the 100 000 CZK gross-proceeds
  exemption (s. 4(1)(t)) stand as the earlier runs read them, and no adopted amendment changes
  them before 2028. Expected weak points, in order of likely size: (1) **the 100 000 CZK sum** is
  per taxpayer across all brokers and all securities (including the user's holdings outside this
  project and DIP-unrelated securities), so the overlay's "stay under 100 000 CZK" rule depends on
  sales the bot does not see; I expect the statute to count only proceeds not exempt under
  another provision (so 3-year-exempt sales probably do not count), at medium confidence because
  the wording may not say so explicitly; crypto has its own separate limit; (2) **per-lot
  identification**: the law prescribes no method; I expect that the taxpayer must prove the
  holding period of the specific unit sold and that FIFO is the accepted or safest convention, so
  a monthly plan creates many lots and a partial sale may mix lots under and over 3 years;
  (3) **fractions** remain unsettled (low); I expect not to find an official Financial
  Administration statement (Q-076), or that the penize.cz article's title ("you do not lose the
  tax relief") contradicts the search-engine summary recorded by run 20261213T0900; (4) a
  **pending bill** of the new government (2026) changing s. 4(1) is possible but I expect none
  adopted with effect in 2027.
- Why this prior: run 20261210T0600 read versions 157 and 158 of the ITA and found no change of
  the exemptions for 2027; run 20261213T0900 found no guidance on fractions; the 100 000 CZK
  limit was introduced by the 2024 consolidation package and the 40 M CZK cap for securities was
  removed from 2026 by Act 360/2025, which suggests a recent and stable settlement.
- What would refute or change it: an adopted or advanced (passed by the Chamber) amendment of
  s. 4(1)(t)/(u) or s. 10 effective for 2027; statutory wording or GFŘ guidance that 3-year-exempt
  proceeds count toward the 100 000 CZK sum; GFŘ guidance or case law requiring a specific lot
  method that breaks the 3-year test for monthly-plan lots, or rejecting broker records as proof
  of holding period; an official statement that fractions are not securities; evidence that
  s. 10 income of an employee triggers health or social insurance, or that a low-frequency
  automated strategy is business income (s. 7).
- Search plan:
  - Law text: ITA 586/1992 s. 4(1)(t), (u), (zj), (zk), s. 4(3), s. 10(1), (4), (5), s. 38g,
    current and future consolidated versions (zakonyprolidi.cz, DirectCase get_law); history of
    s. 4(1)(t) wording (Act 349/2023, Act 360/2025, Act 180/2026) and explanatory memoranda
    (psp.cz prints) on what "úhrn" includes.
  - Pending legislation: psp.cz list of bills amending 586/1992 in the 10th electoral term
    (2025 onwards), government programme statements on capital gains tax, DirectCase
    legislation_changes for the ITA.
  - Guidance: financnisprava.gov.cz (GFŘ information on exemptions of securities income,
    pokyn D-22/D-59 on s. 10, KV KDP minutes on lot identification "FIFO", "identifikace cenných
    papírů", "průměrná cena"), Q-076: Financial Administration press or news on fractions;
    retry penize.cz article 460293.
  - Case law: NSS decisions on proof of holding period and lot identification ("časový test"
    "prokázání doby držby", "FIFO").
  - Counter-evidence searches (opposite answer, the set-up fails): "osvobozené příjmy se
    započítávají do limitu 100 000", "časový test FIFO neuznán", "daňová reforma 2027 zrušení
    časového testu", "zdanění kapitálových zisků 2027 návrh", "frakční akcie finanční správa
    stanovisko".
  - Secondary only for pointers: Czech professional tax journals and Chamber of Tax Advisers.
