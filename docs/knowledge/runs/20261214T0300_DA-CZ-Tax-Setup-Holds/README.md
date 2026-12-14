# Devil's advocate: can the leading Czech tax set-up (D7) fail for this user in 2026 to 2027?

- Run: 20261214T0300_DA-CZ-Tax-Setup-Holds
- Status: complete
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

## TL;DR

The core of D7 survives the attack: the 3-year time test (s. 4(1)(u)), the 100 000 CZK
gross-proceeds exemption (s. 4(1)(t)) and the s. 10 classification have identical wording in
the 2026 and the 2027 consolidated versions of the Income Tax Act, no bill pending in Parliament
on 14 Dec 2026 touches them, and the government's draft programme commits to "nezvyšovat žádné
daně" (#1, #2, #3, #4). One part of the pre-registered prior was **wrong**: nothing exempts
proceeds of lots that already passed the 3-year test from the 100 000 CZK sum; the statute counts
"příjmy z úplatného převodu cenných papírů" without exception, the GFŘ guidance says the two
exemptions "nelze kombinovat", and a professional accounting portal says time-tested proceeds
**are** counted (#1, #5, #6). So the yearly limit has to be tracked across **all** of the user's
securities sales (every broker, and in my reading also sales inside the DIP), not only the bot's.
No statute or GFŘ guidance fixes a lot-matching method; a regional court accepted a FIFO-like
rule for sequentially acquired real-estate shares against the tax authority's objection (#7, #8).
A currency gain on the Trading 212 EUR balance is taxable, possibly without the 50 000 CZK
exemption (#9, #10). In money all of these are small (at most about 1 point a year in the
worst case for the half overlay, a few hundred CZK on a full liquidation) and each has a
zero-cost mitigation; D7 stays, with three added rules for the bot's tax module.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The 100 000 CZK exemption covers "příjmy z úplatného převodu cenných papírů, pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč"; the only carve-outs are capital income and securities in business assets. No exception for proceeds exempt under (u). | [1] | § 4 odst. 1 písm. t), version 157 | primary | high |
| 2 | § 4 (all exemptions) and § 10 (other income) are word-for-word identical in version 157 (2026) and version 158 (valid from 1 Jan 2027); the only relevant 2027 change is the filing threshold (50 000 → 100 000 CZK; employee's other income 20 000 → 40 000 CZK, exempt income excluded). | [1], [2] | § 4, § 10, § 38g(1), (2); text diff in data/search_log.md #4 | primary (own diff of primary texts) | high |
| 3 | Of the bills that amend the ITA listed on 14 Dec 2026 (oil windfall tax, pension savings reform passed by the Chamber 9 Dec 2026, start-up investor deduction, family and spouse credits, EET), none concerns § 4(1)(t)/(u) or securities sales of natural persons. | [3], [4] | Monitor of changes to 586/1992, all 139 entries; pension bill page (stage "Postoupeno senátu") | primary (legislative tracker of a legal publisher), own (keyword filter) | medium |
| 4 | The government's draft programme (November 2025): "Zavazujeme se nezvyšovat žádné daně." It contains no proposal on capital gains of individuals. | [5] | Section "Snížíme daně rodinám…", p. 5 | copy (draft hosted by a broadcaster) | low (draft, political intent) |
| 5 | GFŘ guidance: the 100 000 CZK exemption applies when "úhrn uvedených příjmů nepřesahuje stanovený limit 100 000 Kč a neposuzuje se okamžik nabytí", otherwise the time test applies; "Osvobození z důvodu výše příjmu a časového testu nelze kombinovat." It still cites the pre-2024 letters w) and x). | [6] | Pokyn GFŘ D-59, K § 4 odst. 1, point 20, pp. 5–6 (effective 1 Jan 2023) | primary-old | medium |
| 6 | "Do úhrnu příjmů se započítávají veškeré příjmy z prodeje cenných papírů, tedy i ty, které mohou být osvobozeny z důvodu splnění tzv. časového testu." | [7] | Portál POHODA, "Zdanění cenných papírů u fyzických osob" (2018), section on the 100 000 CZK test | secondary | medium (with #1, #5; no authority decides it explicitly) |
| 7 | The ITA contains no rule on which of several identical securities is sold (no FIFO or average rule; searched by wording), and D-59's notes to § 4 and § 10 say nothing on lot matching. | [1], [6] | ITA full text search; D-59 "K § 10" | own (search of primary texts) | medium |
| 8 | Krajský soud v Ostravě, 25 Af 16/2025 (26 Aug 2026): for a real-estate share acquired in steps the time test is judged "samostatně ve vztahu ke každé jeho postupně nabyté části"; a FIFO-like order is "nikoliv mechanické převzetí účetní metody, jak uvedl žalovaný" but an interpretation of § 4(1)(b). The tax authority (defendant) had applied a pro-rata method. | [8] | headnote; paras. 17–18 (database excerpts only) | copy (court database excerpt; regional court; real estate, not securities) | low for securities |
| 9 | A currency gain "při směně peněz z účtu vedeného v cizí měně" is income, except on a regulated market; the sentence still points to § 10(1)(q), which is now the employee-option item, in both 2026 and 2027 wording. | [1], [2], [9] | § 10 odst. 4 last sentence; § 10 odst. 1 písm. q), r) | primary | high for the wording, low for the classification |
| 10 | GFŘ: "Za jinou věc se považuje také nehmotná věc, např. právo na pohledávku nebo měnový pár." Income from "jiná věc" (§ 10(1)(b)) is excluded from the 50 000 CZK exemption of § 10(3)(a). | [6], [9] | D-59 "K § 10 odst. 1 písm. b)"; § 10 odst. 3 písm. a) | primary-old (D-59), primary (law) | medium |
| 11 | Q-076 still open: no Financial Administration statement on fractions found; secondary sites contradict each other (one claims a GFŘ statement recognising the tests for fractions, the penize.cz summary claims the opposite); the penize.cz article could not be opened (access blocked in this session). | search log #14–#16 | n/a | own | low |
| 12 | Under the "all proceeds count" reading, liquidating a 10-year plan of 1 000 CZK a month (about 172 000 CZK) in one calendar year taxes only the gain on lots held 3 years or less: about 604 CZK; splitting the sale over two calendar years (each ≤ 100 000 CZK) avoids it. Smaller plans stay under the limit. | own | data/liquidation_split.txt | own | low |
| 13 | Worst case for the 50/50 partial overlay (run 13/0300 parameters) if the 100 000 CZK exemption is lost every year: net CAGR at 10 years 6.35 % → 5.39 % (base 6.5 % gross; benchmark 6.82 %); break-even at 7 % benchmark, 3 years, rises from 6.96 % to 8.17 % gross (1 989 → 2 334 bps per round trip). | own | data/grid_exemption.txt, data/projection_exemption.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the attack tried, and the result per point

**1. Law change for 2026 to 2027.** The future version 158 changes only the filing thresholds
(#2). The legislative monitor shows no bill touching the securities exemptions (#3), and the
pension reform that passed the Chamber on 9 Dec 2026 is about supplementary pension savings (#3).
The draft programme promises no tax rises (#4). A change effective for tax year 2027 would now
need a bill that is not yet filed and an exceptionally fast passage, so this risk is **low** for
2027; beyond 2027 nothing can be said (political risk, not evidence). D7 survives this point.

**2. Do 3-year-exempt proceeds count toward 100 000 CZK?** The pre-registration expected "no".
The evidence points the other way. The statute's object is all "příjmy z úplatného převodu
cenných papírů" (#1); it has carve-outs, but not one for time-tested sales. The GFŘ describes
the two exemptions as alternatives that "cannot be combined" and applies the 100 000 CZK test
"without regard to the moment of acquisition" (#5), which reads naturally as: first add up every
securities sale of the year; if the sum is at most 100 000 CZK, everything is exempt; if not,
only lots passing the 3-year test are exempt. A professional portal states this explicitly (#6).
Opposite claims exist only on blogs (search log #8), which are not admissible. I found no court
decision (search log #9). **Conclusion: the safe reading is that all securities proceeds of
the year count, across all brokers.** Consequences:
- The overlay's rule "keep yearly gross proceeds at or below 100 000 CZK" (D7) must count the
  user's other sales too, including old lots and, in my reading, sales inside the DIP: the ITA
  has no DIP-specific exemption of securities sales (search log #12; own reading, low).
- For the leading options at the user's sizes this changes little. A half overlay on a
  100 000 CZK account sells at most about 50 000 CZK in a switch year; the static mix rebalances
  a few per cent. The limit binds only for a full liquidation of a grown account or if the user
  has large sales elsewhere in the same year. On a full liquidation the cost is tiny (#12), and
  splitting the sale across 31 December avoids it.
- Worst case, if other sales push the user over the limit every year, the half overlay's
  short-term exits become taxable: about 1 point a year off its 10-year net CAGR (#13). That
  is a cost of the overlay option (U-10 c), not of buy and hold, whose 3-year-old lots stay
  exempt in any case.

**3. Lot identification.** No statutory method and no GFŘ guidance (#7). Broker statements and
most practitioners use FIFO, which also favours the taxpayer (oldest lots first are the ones
that pass the 3-year test). The one recent decision found (#8) accepted a FIFO-like order for
real estate against the tax authority, which had used a pro-rata split, so the risk that an
office challenges FIFO is real but the court's reasoning supports the taxpayer; it is a regional
court, not final as far as the excerpt shows, and about real estate. For this user the method
matters only in a year whose total proceeds exceed 100 000 CZK; below that every lot is exempt
anyway. Mitigation: keep per-lot records with acquisition date (D-59 [6], note on acquisition dates, point e): for book-entry
securities the day of crediting to the owner's account), state
FIFO in the records, and use it consistently.

**4. Fractions (Q-076).** No new primary evidence. The contradicting secondary claims (#11)
confirm that the question is open, not that it went against the taxpayer. The mitigation of run
13/0900 (whole units once a contribution reaches one unit) stands.

**5. A gap the earlier runs did not price: FX gains on the EUR balance.** D4 pays orders from an
EUR balance of the multi-currency account. Converting EUR back to CZK at a better rate than it
was bought creates income under § 10(4) (#9). Which item it is remains unclear (the reference to
letter q) is a drafting leftover; the GFŘ counts a currency pair as a "jiná věc", which would put
it under § 10(1)(b) without the 50 000 CZK exemption, #10). Trading 212 is not a regulated market,
so the exception does not help. Amounts are small (a 5 % EUR/CZK move on 1 000 EUR is about
1 250 CZK of gain), but the bot's tax record has to log EUR purchases and conversions as
separate lots, or the design should avoid holding idle EUR cash: convert only what is spent,
and convert sale proceeds back promptly.

**6. Business-income reclassification, insurance.** Not re-researched (parked Q-021, P3): at
one to twelve trades a year the fact pattern is far from the cases where trading was business
income (reviewed run 20261210T0600).

### Benchmark comparison (worst case of point 2)

`benchmark.py` with run 13/0300's partial-overlay parameters (1 round trip a year, position
fraction 0.35, trade FX 0.15 %; other parameters BENCHMARK.md defaults) was run with
`--active-small-sales-exemption 100000` and `0` (data/grid_exemption.txt). At the 7 % scenario
and 3 years, break-even rises from 6.96 % (1 989 bps per round trip) to 8.17 % (2 334 bps); at
0 %, 4 % and 10 % the pattern is the same (+1.2 points). The `--project` run (pessimistic, base,
optimistic 5.5 / 6.5 / 7.3 % gross, volatility 12.5 %, from run 13/0300) gives at 10 years
on 100 000 CZK: 168 391 / 185 070 / 199 468 CZK with the exemption against 155 929 / 169 077 /
180 305 CZK without it; the benchmark ends at 193 358 CZK (data/projection_exemption.txt).
The tool also shows that a 100 000 CZK account liquidated after 1 year is taxed (benchmark CAGR
5.51 % instead of 6.51 %), the same cliff.

### Counter-arguments and limitations

- The strongest case for the taxpayer-friendly reading of point 2: (u) exempts the income
  outright, so arguably it is no longer "income" to be summed in (t). The GFŘ text is
  ambiguous enough to allow this, and some advisers hold it. No authority settles it. The
  research keeps the conservative reading because a wrong optimistic assumption costs tax plus
  penalties, a wrong conservative one costs nothing.
- Findings 6 and 8 rest on a secondary article from 2018 and court-database excerpts (the full
  decision could not be opened: database rate limit). D-59 is from 2023 and uses the old letters.
- The legislative monitor is a private publisher's tracker; psp.cz could not be reached.
- Not covered: DIP-specific rules beyond the ITA search; crypto (separate 100 000 CZK limit,
  #1 wording of (zj) recorded in sources).

### Deviations from the pre-registration

Prior confirmed for the law change (point 1), lot identification (no prescribed method) and
fractions (no statement). **Prior refuted** on the main mechanical point: time-tested proceeds
do count toward the 100 000 CZK sum under the best-supported reading. Added a point not in the
plan (FX gains on the EUR balance) because the D4 design depends on an EUR balance. psp.cz
prints and explanatory memoranda could not be read (connection dropped), and the penize.cz
retry was blocked in this session.

### Does the target survive?

**Yes, with amendments.** The non-business s. 10 set-up and the two exemptions hold for 2026
and 2027. What fails is one simplification in D7 ("stay under 100 000 CZK" counted on the bot's
own sales). The fix is a rule, not a change of direction.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 wording of § 4(1)(t) | zakonyprolidi.cz version 157, raw HTML, re-fetched | identical ("pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč") | none |
| #5 GFŘ "nelze kombinovat" | D-59 PDF re-downloaded, text extracted | sentence present word for word | none |
| #6 all proceeds count | Portál POHODA page re-fetched | sentence present word for word; dated 22 Nov 2018 on page | confidence kept at medium only together with #1 and #5 |

Extra counter-evidence search: "novela … 2027 časový test … zrušení / zkrácení" (search log
#18) found no 2027 proposal, only the 2025 to 2026 changes of the 40 M CZK cap already recorded.
Confidence caps checked: #3 tracker plus own filter (medium), #4 draft copy (low), #5 and #10
primary-old (medium), #6 secondary (medium cap for fact of record), #8 copy and analogy (low),
#11 to #13 own (low).

## Implications for EvilTrade

- **D7:** survives its first devil's-advocate run (criterion 2). Proposed amendment of the
  leading option: count **all** securities sales of the user in a calendar year (every account,
  old lots, likely the DIP) against the 100 000 CZK limit; keep FIFO per-lot records with the
  crediting date; log EUR cash as FX lots or avoid idle EUR balances; split any large
  liquidation across two calendar years. Confidence: high for the 2026/2027 law, medium for
  "all proceeds count", low for lot matching and FX classification.
- **D1 / U-10:** buy and hold and the static mix are unaffected. The half overlay keeps its
  tax-free exits only while the user's total securities sales stay at or below 100 000 CZK a
  year; otherwise about 1 point a year comes off (#13).
- **D4:** the EUR-balance design adds a small taxable FX item; record it.
- **Bot design (tax module):** a yearly "proceeds budget" input for sales outside the bot,
  and a warning before any order that would push the year over 100 000 CZK.
- **Questions for the user:** (1) Do you sell securities elsewhere (other brokers, funds, inside
  the DIP) in amounts that could bring your yearly total of sales, not gains, near
  100 000 CZK? A yes or no is enough. (2) Optional: a one-off confirmation from a tax adviser on
  whether time-tested sales count toward the 100 000 CZK sum.

## Open questions

- D7, D1 | P2 | Do sales of securities held inside a DIP (dlouhodobý investiční produkt) count toward the 100 000 CZK sum of § 4(1)(t), and does § 4(1)(u) apply to them unchanged? (run 20261214T0300)
- D7, D4 | P3 | How is a gain from converting an EUR balance at Trading 212 back to CZK classified (§ 10(1)(b) "jiná věc" per GFŘ D-59, or § 10(1)(r) with the 50 000 CZK exemption), and how should the bot record EUR lots? (run 20261214T0300)
- D7 | P3 | Is there any GFŘ, KV KDP or court source that decides whether proceeds exempt under § 4(1)(u) count toward the 100 000 CZK sum in § 4(1)(t)? (run 20261214T0300)

## Sources

1. Act No. 586/1992 Coll., Income Tax Act, consolidated version 157 (1 Aug 2026 to 31 Dec 2026). zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586. Accessed 2026-12-14. Full text. Also read via DirectCase get_law (§ 4(1)(t), § 10(3), § 10(4)), https://www.directcase.ai/app/laws/cz?code=sb_1992_586.
2. Same act, future version 158 (from 1 Jan 2027). https://www.zakonyprolidi.cz/cs/1992-586/zneni-20270101. Accessed 2026-12-14. Full text.
3. zakonyprolidi.cz, version history and "Monitor změn" of 586/1992. https://www.zakonyprolidi.cz/cs/1992-586/historie, https://www.zakonyprolidi.cz/cs/1992-586/monitor?ps=200. Accessed 2026-12-14. Official page (legal publisher's tracker).
4. zakonyprolidi.cz monitor, "Návrh zákona, kterým se mění zákon č. 427/2011 Sb., o doplňkovém penzijním spoření…". https://www.zakonyprolidi.cz/monitor/8250894.htm. Accessed 2026-12-14. Official page.
5. Návrh programového prohlášení vlády České republiky, listopad 2025 (PDF hosted by Česká televize). https://fs2-ct24.ceskatelevize.cz/file/ZmYxMGRjNjk3YTE1MzlhMLIIMGGSWxhY_5Xhey3AZnGLW4pzEEyjrU28C4wpan9EYBs-QcRv7YYA-LBOgWACT4bfzwj1g6IzPXD_cgMlKvc.pdf. Accessed 2026-12-14. Third-party copy (original on vlada.gov.cz not searched).
6. GFŘ, Pokyn č. GFŘ-D-59, č. j. 75325/22/7100-10111-702407, effective 1 Jan 2023. https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf. Accessed 2026-12-14. Full text.
7. Portál POHODA (Stormware), "Zdanění cenných papírů u fyzických osob", 22 Nov 2018. https://portal.pohoda.cz/dane-ucetnictvi-mzdy/dan-z-prijmu/zdaneni-cennych-papiru-u-fyzickych-osob/. Accessed 2026-12-14. Full text.
8. Krajský soud v Ostravě, 25 Af 16/2025, 26 Aug 2026, via DirectCase. https://www.directcase.ai/app/d/cz_cs_nss/169403. Accessed 2026-12-14. Database excerpts only (headnote, paras. 17–18); full text not accessible (rate limit).
9. ITA § 10 odst. 1 písm. q), r), odst. 3 písm. a), odst. 4 as in [1] and [2].
10. Daně a účetnictví (dauc.cz), "Změny v osvobození příjmů fyzických osob od daně, 1. část". https://www.dauc.cz/clanky/3376/zmeny-v-osvobozeni-prijmu-fyzickych-osob-od-dane-1-cast. Accessed 2026-12-14. Full text (secondary; used only for context, quotes D-22 with the same wording as D-59).
11. Financial Administration, Annex 2 to the 2025 return with instructions (5405-P2_21). https://financnisprava.gov.cz/assets/tiskopisy/5405-P2_21.pdf. Accessed 2026-12-14. Full text; checked, says nothing on the 100 000 CZK sum.

Leads not accessed:
- penize.cz article 460293 on fractions (access attempt blocked in this session).
- psp.cz prints and explanatory memorandum of the 2014 change to § 4(1) (connection dropped).
- Full text of 25 Af 16/2025 (database rate limit; try nssoud.cz search).
