# Daily review 2026-12-20

- Run: 20261220T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5
- Note: no separate start commit was pushed before the checks (PROTOCOL 3.3); the slot was free
  (no folder `20261220T2100_*` on `origin/master` at 21:05 Prague) and nothing was lost. The same
  slip happened on 2026-12-19; the next reviews should push the start commit first.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-20 plan and its six research runs. Review folders
stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch
exists on origin (`git branch -r`, 21:06).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261220T0000_Daily-Plan | reviewed | Pipeline health correct; 6 slots with value of information; pillar rule respected (Markets and products covered as required); devil's advocate in the positive direction as alternation demands |
| 20261220T0300_EU-Retail-Investment-Strategy-2027 | reviewed | 5 of 6 checks confirmed, 1 source not accessible (EUR-Lex blocks automated fetches; quote archive consistent) |
| 20261220T0600_DA-Stop-Cost-In-CZK | reviewed | 3 confirmed, 1 partly; `czk_stop.py` reproduced `czk_stop.txt` exactly on fresh inputs (all 9 sha256 identical); review note on row #5 |
| 20261220T0900_Crisis-Rebalancing-Sleeve | reviewed | 5 of 5 confirmed; `sleeve.py` and `m90_check.py` identical on fresh inputs |
| 20261220T1200_Forward-Paper-Test-Power | reviewed | 5 of 5 confirmed; power arithmetic recomputed independently; `power.py` and `x1_cross_region.py` identical (fresh French regional files) |
| 20261220T1500_Fractional-Shares-Time-Test-CZ | reviewed | 5 of 5 confirmed (KV KDP 06/2020 docx, Trading 212 terms and help centre, repository correspondence); `lot_method.py` identical |
| 20261220T1800_Live-Results-Retail-Algo-Traders | reviewed | 5 of 5 confirmed (ASIC REP 828 Table 11, SEBI study, EconPapers abstracts, Utah working paper) |

Artefact check (PROTOCOL 7.2): every research run has its pre-registration in the `Start:` commit,
unchanged since (diffed against `git show <start>`; the only difference is the section's last
line, an artefact of the start file ending there), a search log with counter-evidence searches
(3 to 5 lines each), a quote archive covering the Key findings rows, and a Self-check section.
Confidences are within the caps of PROTOCOL 4.3 in the rows checked. No run needs rework.

## Verification log

Random rows: `random.seed('<run folder>'); random.sample(range(1, n+1), 2)` with n = number of Key
findings rows: 0300 → #5, #12; 0600 → #5, #9; 0900 → #3, #9; 1200 → #4, #12; 1500 → #4, #13;
1800 → #15, #17. Decision-changing rows were added by judgement (marked D).

**Confirmed share: today 28 of 30 checked claims confirmed (93 %), 1 partly, 1 source not
accessible, 0 not confirmed. In total (11 days): 333 of 349 confirmed (95 %), 12 partly, 4 source
not accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 (D) directive 2023/0167(COD) "Awaiting Parliament's position in 1st reading"; 12/11/2026 vote, no decision | OEIL live page | confirmed |
| 0300 | opus-5-5 | #2 (D) rejected 300 to 286, 23 abstentions; PRIIPs approved 311 to 261 | Arthur Cox live page | confirmed |
| 0300 | opus-5-5 | #8 (D) no execution-only inducement ban in the agreed text | Arthur Cox ("ultimately removed"); Council 9538/26 recital 6a | confirmed |
| 0300 | opus-5-5 | #9 (D) Art. 25 amended only in paras 1–3, 6, 8; "shall not proceed ... unless the retail client asks" | Council 9538/26 PDF, amending points (a), (c), (d) | confirmed |
| 0300 | opus-5-5 | #5 (random) agreement 17/18 Dec 2025; Coreper 5 June 2026; ECON 33/23/2 | Council 8703/26 PDF; EPRS page | confirmed |
| 0300 | opus-5-5 | #12 (random) T+1 from 11 Oct 2027 | EUR-Lex (empty response to automated requests, three URL forms) | source not accessible (archive consistent) |
| 0600 | opus-5-5 | #1 (D) ACWI CZK daily R2-1 median 0.652, p10 0.542, fired 100 %; World 0.634 | `czk_stop.py` re-run, inputs sha256 identical | confirmed (identical) |
| 0600 | opus-5-5 | #13 (D) after tax ACWI CZK 5.07 % vs 1.75 % a year; US in CZK 9.99 % vs 5.51 % | same re-run | confirmed (identical) |
| 0600 | opus-5-5 | #5 (random) intramonth −22.81 % (2016-02-11), −25.74 % (2020-03-23) vs month-end −15.27 % / −17.37 % "from the running peak" | independent recomputation from MSCI JSON | partly: 2020 and 2025 exact; 2015–16 is measured from the episode-window peak, from the all-time peak −24.37 % / −16.98 % (review note) |
| 0600 | opus-5-5 | #9 (random) koruna "depreciates in response to a financial stress shock"; CNB March 2020 "financial market panic" | EconPapers CNB WP 2014/07; CNB situation report PDF | confirmed |
| 0900 | opus-5-5 | #1 (D) 196 dip-buying rules, Sharpe −0.04 vs equities, −0.27 since 1989, 16 significant | AQR "Hold the Dip" PDF | confirmed |
| 0900 | opus-5-5 | #2 (D) war chest 9.2 % vs 9.4 % a year; Felix and Warwick cited | Estrada working paper PDF | confirmed |
| 0900 | opus-5-5 | #8 (D) S20 minus buy and hold −0.68 / −0.44 / −0.19 / −1.69 pp | `sleeve.py` re-run | confirmed (identical) |
| 0900 | opus-5-5 | #3 (random) after 20 % drawdowns 17.3 % next 12 months vs 12.8 %, 22.8 % after 30 % | T. Rowe Price page, Fig. 1 table | confirmed |
| 0900 | opus-5-5 | #9 (random) S20 trails static 90/10 by 0.15 / 0.01 / 0.07 / 0.48 pp | `m90_check.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #2 (D) P(excess > 0) 0.542 / 0.584 / 0.625 (1 y), 0.560 / 0.618 / 0.674 (2 y); significant 0.068 / 0.089 / 0.116 | independent normal-approximation recomputation | confirmed |
| 1200 | opus-5-5 | #3 (D) 546 / 137 / 61 years for 80 % power; MinTRL 271 / 68 / 30 / 17 / 11 years | same | confirmed |
| 1200 | opus-5-5 | #10 (D) X1 pooled net −0.43 (t −0.23) full, −1.69 since 2010; verdict failure | `x1_cross_region.py` re-run on fresh French regional files | confirmed (identical) |
| 1200 | opus-5-5 | #4 (random) P(DSR ≥ 0.95) = 0 in 4 000 paths; M1 median DSR 0.42 to 0.50 | `power.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #12 (random) JKP: 153 factors, 93 countries, updated through December 2025, CC BY-NC 4.0 | jkpfactors.com live | confirmed |
| 1500 | opus-5-5 | #7 (D) GFŘ: "Aplikace účetních metod je v případě příjmu podle § 10 nepřijatelná"; "částečný souhlas" | KV KDP 06/2020 docx, contribution 558B | confirmed |
| 1500 | opus-5-5 | #2 (D) Invest Terms of 11.12.2026: beneficial interest, fractions not transferable | Trading 212 Invest Terms PDF | confirmed |
| 1500 | opus-5-5 | #14 (D) FIFO 0 tax vs cost ratio 1.17 % to 1.34 % of proceeds | `lot_method.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #4 (random) only whole shares can be transferred | Trading 212 help centre | confirmed |
| 1500 | opus-5-5 | #13 (random) support: purchases "aggregated into a single combined position quantity"; each fill "retains its own original execution date" | `correspondence/20261214_Trading212-Support-U8.md` | confirmed |
| 1800 | opus-5-5 | #1 (D) algo 8,873 clients 62.22 %; copy 26,243 66.53 %; managed 121 52.89 % | ASIC REP 828 PDF, Table 11 | confirmed |
| 1800 | opus-5-5 | #3 (D) "only 15% of 84.2 lakh traders used algo", "overstates"; 99 % of FPI/prop profit from algo | SEBI PDF | confirmed |
| 1800 | opus-5-5 | #4 (D) Chart 20: algo −51,728 crore, non-algo −118,396 crore | SEBI PDF | confirmed (30.4 % own ratio correct) |
| 1800 | opus-5-5 | #15 (random) robo-advice: undiversified adopters better; diversified "no effect on average performance" | EconPapers RFS and CESifo abstracts | confirmed |
| 1800 | opus-5-5 | #17 (random) robots raise gains from trade from 55 % to 84 % | Utah working paper PDF | confirmed |

## Issues found and fixes made

- **CZK stop caveat withdrawn (important; it fed U-25 and D6).** INDEX.md, DECISIONS.md D6 and the
  BENCHMARK.md R2-1 row said that on MSCI ACWI in CZK the 20 % stop "barely fired" (median 0.999).
  Run 0600, reproduced exactly, shows this holds only for month-end checks; with daily checks the
  stop keeps a median 0.63 to 0.67 of buy and hold in CZK. Replaced in all three files and in U-25;
  review note added to [20261219T1500](../20261219T1500_Graduated-Drawdown-Control/README.md).
- Run 0600 row #5: drawdowns measured from the episode-window peak, not the all-time peak (2015–16
  −24.37 % rather than −22.81 %). Review note added; conclusion unchanged (strengthened).
- Run 0900 `projection.txt` was produced with the tool's default 100 000 CZK exemptions instead of 0
  (U-14). With 0 round trips and 10-year rows the benchmark is held over 3 years and the sleeve is
  untaxed, so the 10-year figures carried into BENCHMARK.md are unaffected; the run itself flags its
  1-year rows as not usable. No change.
- Run 1500: INDEX.md's tax line already rated lot matching **low**; a contradiction line now records
  the GFŘ cost-ratio statement against the FIFO-like reading (Q-191).

## Contradictions

- Lot matching for the 3-year test: FIFO-like per-lot reading ([14/0300], low) versus the GFŘ
  cost-ratio statement of 2020 for company shares under § 10 ([20/1500]). Open, Q-191 and U-26;
  matters only for a partial sale of an ETF that still receives buys.
- Stop cost in CZK: [19/1500] (month-end, 0.999) versus [20/0600] (daily, 0.65). Resolved: different
  check frequencies; the daily figure applies to a live stop.
- No other contradiction with INDEX.md or DECISIONS.md. Run 1200's M1 failure on untouched regions
  weakens the closest miss of the final synthesis ([19/1800]) but does not contradict it.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** no leading option changed. D1 firmer (live base rate, M1 failed on fresh regions,
  forward-test power, crisis sleeve rejected); D2 unchanged after the Retail Investment Directive's
  rejection; D6 CZK caveat replaced, fresh-data gate proposed (Q-188); D7 lot-matching risk added.
  U-25 reworded with the CZK daily figures. New questions **U-26** (partial ETF sale while still
  buying) and **U-27** (research slots until U-24). No user answer arrived since 2026-12-17.
- **open-questions.md:** 10 Inbox lines processed: Q-185 to Q-194 (Q-186 done by this review, Q-193
  merged into Q-188); answered Q-033, Q-043, Q-157, Q-179, Q-181, Q-183. **Open P1: 0, P2: 9 (was
  11).** P1 + P2 after review: 22 → 17 → 18 → 15 → 14 → 13 → 19 → 19 → 15 → 11 → 9; falling.
- **INDEX.md:** new lines in Markets and products (Retail Investment Strategy), Strategies (crisis
  sleeve, live base rate), Risk management (stop cost in CZK; two lines corrected), Backtesting and
  data (forward-test power, M1 on fresh regions), Regulation and taxes (fractions and lot matching);
  two contradiction lines; coverage; runs table; run links; last updated.
- **BENCHMARK.md:** "Return over time" row for the crisis cash sleeve (rejected); CZK note of the
  R2-1 row corrected. No parameter value changed.

## Pipeline health

- All six planned runs exist (start commits 03:01, 06:05, 09:08, 12:12, 15:03 and 18:03 Prague), each `complete`, none failed,
  stuck or resumed; no `run/*` branches; no fallback pushes. The plan, every run and this review
  used `claude-opus-5-5`.
- Every own calculation of the day reproduced exactly on freshly downloaded inputs (five scripts).
  Eleventh day with no invented or misquoted figure in the spot checks.
- Process slip: this review pushed no start commit before its checks (also on 2026-12-19).

## Suggestions for the next plan

The research is waiting for the user's direction (U-24) and his word on the slots (U-27).

1. **Platforms and fees is due** (last 2026-12-18; 3-day rule): Q-192 (equivalent all-world ETF in
   Trading 212 AutoInvest, direction-neutral and useful for U-26) or Q-176.
2. **CZ taxes:** Q-191 (lot-matching method for identical securities) is the one P2 that matters
   for the user's own buy and hold whatever he picks.
3. **Devil's advocate, negative lean** (alternation: today attacked a positive lean): e.g. against
   "a forward paper test has no evidential value" or against the live base rate's transfer to a
   futures bot at IBKR (the ASIC data are CFD clients).
4. If the user picks **B**: Q-188 (gate), Q-189, Q-177. If **A**: Q-184 (re-open triggers) and a
   short closing document. If **C**: Q-190 (JKP fresh-country data) and Q-175.

## Weekly checkpoint

**Status of the key decisions (all `tentative`):**

| ID | Leading option | Confidence | What still blocks `decided` |
|----|----------------|------------|-----------------------------|
| D1 | No active bot beats buy and hold for this user; passive part = his own buy and hold (U-10 a) | medium | Only the user's choice of direction (U-24) |
| D2 | Unleveraged UCITS ETFs (VWCE, unhedged); Eurex micro futures only in a scaled futures design | medium | Nothing material; follows D1 |
| D3 | Passive or position (≤ 12 round trips a year); intraday ruled out at every size | medium | Follows D1 |
| D4 | Trading 212 for passive and human-entered orders; IBKR Ireland for any autonomous bot | medium | Only relevant under B |
| D5 | Simple rule-based logic; ML and LLMs as tooling, not as the source of return | medium | Follows D1 |
| D6 | Edge judged only on pre-registered history with an honest DSR; live test checks mechanics and costs; stop only on active capital (proposed) | medium / low | U-25 (stop scope), Q-188 (fresh-data gate); only under B or C |
| D7 | Non-business natural person (§ 10), 3-year test, no 100 000 CZK exemption for this user | high / low | Lot matching (Q-191, U-26) and fractions remain low |

**What the week (2026-12-14 to 2026-12-20) changed:** two direction changes by the user (active
trading that beats buy and hold; then accounts up to 500 000 / 1 000 000 CZK, any horizon, 20 %
stop, leverage test, restart rule) were each researched to the end. Every active family was
tested at the new sizes with venue costs and Czech tax: intraday and overnight effects, a self-run
futures trend book, leverage 2x to 3x, equity plus a trend overlay, European small/mid cap tilts
and momentum. None beats VWCE buy and hold in the base case; the final synthesis (2026-12-19)
proposed directions A / B / C. Today added the live base rate of retail algorithmic traders, the
failure of the closest miss on untouched regions, and the finding that a 1 to 2 year paper test
cannot show an edge. The stop rule was settled as a research recommendation (no automatic stop on
an ETF core) and holds in CZK too.

**Unresolved despite several runs:** the user's 20 % stop and his return goal cannot both hold for
an equity-like bot (U-23, U-25); Czech lot matching and fractions stay low confidence (no
authority has ruled); Trading 212's reading of "one-click approval" versus ESMA stays open.

**End-of-research criteria (DECISIONS.md):** (1) D1 to D7 tentative with at least medium
confidence for the core: met. (2) Every leading option survived a devil's-advocate run: met.
(3) Two days without a change of leading option: met (D1 lean unchanged since 2026-12-15).
(4) No open P1: met. (5) Return-over-time rows: met. **All five criteria are met for the second
day.**

**Recommendation: end the research phase** and take direction A (keep his own buy and hold, no
trading bot), with a yearly re-open check (Q-184). If the user prefers B, the research phase still
ends and the work turns to building the thin learning bot on paper (with the expectation that it
proves nothing about an edge). In either case **reduce the daily slots now** (for example to one
or three a day, or pause them) until he answers; this needs his word (U-27).

**Question to the user:** which of these should happen: (1) continue as is, (2) narrow the research
to named questions (e.g. Q-191, Q-192), (3) reduce the number of daily slots, or (4) end the
research phase (recommended), and which direction (U-24: A / B / C)?
