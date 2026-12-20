# Devil's advocate: what the 20 % stop costs an ETF core in Czech crowns

- Run: 20261220T0600_DA-Stop-Cost-In-CZK
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-181   Decisions: D6, U-25 (D1 only indirectly)
- Research question: Devil's advocate (positive lean): is the claim "an automatic 20 % stop with one restart is too costly on an ETF core" wrong for a CZK investor in MSCI ACWI / VWCE, i.e. does the stop cost at most a few percent of buy and hold's 10-year result in CZK samples?
- Devil's advocate: yes (target: D6 / U-25 proposal "an ETF core carries no automatic stop, only an alert; the 20 % stop with one restart only on active capital", runs 20261219T0300 and 20261219T1500)
- Length: about 3 100 words of text without the pre-registration and Sources, slightly above the soft limit because five CZK samples, their USD controls and two check frequencies answer one pre-registered criterion; splitting would have duplicated the simulation.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. The figure "median 0.999 of buy and hold, never fired since 2010" for MSCI ACWI net in CZK
     (run 20261219T1500, monthly checks, 10-year windows starting 2001 to 2016) is partly an
     artefact of (a) **monthly** checks, which miss intramonth troughs (March 2020, 2022), and
     (b) the **short sample**: about half of its 192 windows start after 2009 and contain no
     bear market that a month-end check in CZK sees.
  2. Part of the effect is structural: the koruna tends to weaken against the USD and EUR in
     global equity crashes (2008, 2020, 2022), which cushions the drawdown of an unhedged world
     ETF in CZK. The literature on currency hedging (USD and EUR as "safe-haven" currencies
     whose value rises when world equities fall) should support that mechanism. But it does not
     hold in a slow bear market with a weakening dollar: in 2000 to 2003 the koruna rose strongly
     against the USD, so in CZK that bear market was deeper than in USD.
  3. Expected numbers: on the longest CZK sample (US equities in CZK, daily, 1993 to 2026, and
     developed markets in CZK, monthly, 1993 to 2026) the stop with one restart (R2-1) fires in
     a clear majority of 10-year windows and keeps a median of about 0.80 to 0.95 of buy and
     hold's 10-year result, with a 10th percentile below 0.75. On MSCI ACWI / World net in CZK
     with **daily** checks from 2001 the median stays high (about 0.90 to 1.00), because the
     2001-start windows are the only ones that contain a deep CZK drawdown.
  4. Verdict expected: the target **survives, weakened**: the stop is cheaper in CZK than the USD
     figures (0.50 to 0.83) suggest, so INDEX.md / DECISIONS.md should quote CZK figures beside
     USD ones, but it is not "a few percent" in every CZK sample, and its worst cases remain
     large. The relative kill (K1) cannot fire on a pure ETF core in any currency (the core is
     the benchmark), so it is reported only as that identity.
- **Why this prior:** reviewed run 20261219T1500 (CZK 0.999 monthly; USD samples 0.50 to 0.83);
  reviewed run 20261216T1800 (ACWI CZK monthly hits a 20 % drawdown in about a third of 5-year
  windows, "monthly data understate"); the known history of USD/CZK (about 38 in 2001, about 15
  in mid-2008, about 22 in early 2009); the safe-haven currency literature (Campbell,
  Serfaty-de Medeiros and Viceira 2010) that a later run should confirm from the source.
- **What would refute or change it:**
  (a) **Target refuted** (stop is cheap for a CZK investor): R2-1 median 10-year ratio ≥ 0.95
  **and** 10th percentile ≥ 0.85 in every CZK sample (ACWI net CZK daily and monthly 2001+,
  World net CZK daily 2001+, US in CZK daily 1993+, developed in CZK monthly 1993+), with both
  daily and month-end checks where daily data exist. Then U-25's wording ("keeps about 50 % to
  83 %") is wrong for this user and the whole-account stop is a cheap option.
  (b) **Target survives intact:** R2-1 median < 0.90 in at least two CZK samples, or < 0.85 in one.
  (c) **Survives, weakened:** anything in between, e.g. medians 0.90 to 0.95, or medians high but
  10th percentiles below 0.85.
  (d) The structural explanation is refuted if, over the same period and same index, the CZK
  version of the index has deeper drawdowns than the USD version in the 2008 and 2020 crashes.
- **Own calculation (PROTOCOL 4.7), pre-registered.** No new rule is tested; the rules are the
  reviewed R2-1 and plain buy and hold, re-used from run 20261219T1500 (`graduated.py`
  `simulate`), plus R0 (absolute 20 % stop, no restart) as context. Logged in `trials.md` as
  descriptive risk-rule rows, not strategy trials.
  - R2-1: stop when equity ≤ 0.80 × running peak (checked at every bar of the data: daily or
    month-end), exit at the next close (daily) or the same month-end (monthly, convention of the
    earlier runs); one restart at the first month-end close with the index above its 10-month
    average of month-end closes, peak reset to equity; a second stop stays flat. Costs 10 bps
    per unit traded, as before. Also a variant with **daily data but month-end-only checks**
    (stop decided only at a month-end close) to isolate the check frequency.
  - Cash while stopped: CZK rate. Primary: the CNB two-week repo rate history (cnb.cz,
    from 8 Dec 1995; before that the first value 11.30 % is back-filled and labelled).
    Sensitivity: the flat 2.44 % a year of the earlier runs.
  - Samples, all in CZK:
    S1 MSCI ACWI net in CZK, **daily**, as computed by MSCI (app2.msci.com, code 892400,
    currency CZK), 2000-12-29 onward; S2 the same at month-end (comparison with run
    20261219T1500); S3 MSCI World net in CZK daily (code 990100) 2000-12-29 onward;
    S4 US total market (Kenneth French daily, Mkt-RF + RF) converted with the CNB daily USD/CZK
    fixing, 1993-01-04 onward (the longest daily CZK history available free); S5 French
    developed markets monthly converted with the CNB month-end USD/CZK fixing, 1993 onward.
    Control: S3 in USD over the same dates, and S4 in USD from 1993, to isolate the currency
    effect (same index, same dates, only the currency changes).
  - Measures: 5- and 10-year windows starting at every month start: median and 10th percentile
    of the R2-1 / buy-and-hold ratio, share of windows ≥ 0.99, share of windows in which the
    stop fires, share where the user is needed (second stop), worst drawdown of buy and hold and
    of R2-1 from the start; the dates of every stop and restart on the full path; drawdowns of
    the CZK and USD versions of each index in 2000–03, 2008–09, 2020 and 2022.
  - Czech tax: full-path FIFO with the 3-year time test (`tools/backtest/cz_tax.py` via the
    `after_tax` routine of run 20261219T1500), 15 %, no 100 000 CZK exemption (U-14), on S1 and
    S4 from their starts and from 2010.
  - `benchmark.py --grid` and `--project` with the R2-1 window medians converted to gross
    returns (7 % × ratio^(1/10), the convention of runs 20261219T0300 / 1500).
  - Hold-out: none needed (no parameter is chosen); the 2010+ part is reported separately.
- **Search plan:** (1) currency and equity crashes: Campbell, Serfaty-de Medeiros and Viceira
  (2010) "Global currency hedging" (Journal of Finance), Ranaldo and Söderlind (2010) safe-haven
  currencies, BIS / CNB papers on koruna behaviour in risk-off episodes; (2) CNB inflation /
  financial-stability reports on CZK depreciation in 2008–09 and March 2020 and appreciation
  2002–08; (3) home-bias and unhedged foreign equity risk for small open economies; (4)
  **opposite answer** searches: "emerging market currency equity correlation investor
  perspective drawdown deeper", "koruna appreciation losses foreign equities Czech investors
  2000s", "currency hedging reduces drawdown non-US investor", and studies arguing that unhedged
  foreign equity is riskier for the domestic investor; (5) stop-loss theory already reviewed
  (Kaminski and Lo) only as context, not re-cited unless re-opened.

## TL;DR

The target survives, and it is stronger than before. The figure "the 20 % stop with one restart
barely fired on MSCI ACWI in CZK (median 0.999 of buy and hold)" comes from **month-end checks**,
not from the koruna. Measured on MSCI's own **daily** ACWI and World net series in CZK, the same
stop (R2-1) fired in 100 % of 10-year windows since 2001 and kept a median of only **0.65 / 0.63**
of buy and hold's 10-year result (10th percentile 0.54 / 0.51). On US equities in CZK since 1993
the median was 0.67 (#1, #2, #3). Those are as bad as the USD figures (0.68 to 0.78 on the same
dates, #4), because the intramonth troughs of 2015–16 (−22.8 %) and 2020 (−25.7 %) in CZK were
deep enough to trigger the stop while the month-end closes (−15.3 % and −17.4 %) were not (#5,
#7). The koruna does cushion fast global crashes (2020, 2022; correlation −0.46 between world
equities and USD/CZK, consistent with the literature on emerging-market currencies), but it
deepened the 2000–03, 2015–16 and early 2025 drawdowns (#6, #8, #9). A month-end-only stop is
cheap in CZK history (median 1.00) but it is a different rule: it lets losses reach 31 % to 36 %
and in USD it costs 0.70 to 0.86 (#2, #4). U-25's recommendation (no automatic stop on an ETF
core, alert only) stands; its wording should quote the daily CZK figures.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | MSCI ACWI net in CZK, **daily** checks, 10-year windows starting 2001-01 to 2016-12 (n = 192): R2-1 median ratio to buy and hold **0.652**, 10th percentile 0.542, stop fired in 100.0 %, user needed (second stop) at window end in 91.1 %; MSCI World net in CZK daily: **0.634** / 0.511, fired 100.0 %. With flat 2.44 % cash instead of the CNB repo rate: ACWI 0.687 / 0.523. | [1] on [2], [4] | `data/czk_stop.txt`, blocks S1, S1f, S3, "10-year windows" | own | low |
| 2 | Same ACWI CZK daily data with checks **only at month-end closes**: R2-1 median 1.000, 10th percentile 1.000, fired in 48.4 % of decades, worst drawdown from peak −35.9 %; MSCI's own month-end series (S2) gives 1.000 / 1.000 (flat 2.44 % cash: 1.000, worst −31.2 %), reproducing run 20261219T1500's 0.999. | [1] on [2] | blocks S1 ("me" rows), S2, S2f | own | low |
| 3 | Longest CZK samples: US total market in CZK, daily 1993-01 to 2026-10 (n = 286 decades): R2-1 median **0.667**, p10 0.441, fired 100 % (month-end checks: 1.315 / 0.951, fired 81.8 %); developed markets in CZK, monthly 1993–2026: 1.212 / 1.000, fired 65.7 %. Medians by start year fall below 0.87 for every start from 2002 on (US in CZK daily). | [1] on [3], [4], [5] | blocks S4, S5, "by start year" | own | low |
| 4 | USD controls on the same indices and dates (10-year R2-1, daily checks / month-end checks): ACWI 0.784 / 0.697, World 0.757 / 0.859, US 1993+ 0.683 / 0.854; developed monthly 0.697. | [1] on [2], [5] | blocks S1u, S3u, S4u, S5u | own | low |
| 5 | ACWI net in CZK: largest intramonth drawdown from the running peak −22.81 % (trough 2016-02-11) and −25.74 % (2020-03-23), against month-end minimums −15.27 % and −17.37 %; early 2025 −19.87 % intramonth (2025-04-21), −13.96 % at month-end. | [1] on [2] | self-check computation (README "Self-check"); episode block | own (recomputes primary data) | low |
| 6 | Same index, only the currency differs (ACWI net daily, drawdown within the episode): 2000–03 CZK −54.7 % vs USD −41.8 %; 2007–09 −54.7 % vs −58.4 %; 2011 −16.7 % vs −23.1 %; 2015–16 −22.8 % vs −19.2 %; 2020 −25.7 % vs −33.7 %; 2022 −16.7 % vs −26.4 %; H1 2025 −19.9 % vs −16.1 %. | [1] on [2] | block "Drawdown from the running peak inside each episode" | own (recomputes primary data) | low |
| 7 | Monthly correlation of MSCI World USD returns with USD/CZK changes: −0.460 (2001–2026, n = 312), −0.578 since 2010; in months with world equities ≤ −5 % the dollar rose on average +3.27 % against the koruna since 2010 (+1.43 % in 2001–09). | [1] on [2], [3] | block "Monthly correlation" | own | low |
| 8 | Literature on the mechanism: the USD, EUR and CHF "moved against world equity markets" 1975–2005; capital leaves emerging markets "in global down markets, leading to depreciation (appreciation) of emerging (developed) currencies"; CHF and JPY appreciate against the USD when US stocks fall. | [7], [9], [8] | abstracts | abstract (peer-reviewed) | medium |
| 9 | The koruna is not a reliable cushion: CNB research finds it appreciates under slight euro-area stress but "depreciates in response to a financial stress shock" when tensions intensify; the CNB described a significant depreciation from "financial market panic" in March 2020, and a CNB box links dollar strength to global risk aversion. | [14], [6], [15] | WP 2014/07 abstract; situation report 26 Mar 2020, slide "Assessment ... (ii)"; Inflation Report box | working-paper (abstract) / primary / primary-old | low / medium |
| 10 | Monitoring frequency matters in theory: a discretely monitored barrier behaves like a continuous one shifted away by exp(0.5826 σ √Δt); for σ ≈ 15 % and monthly checks that is about 2.5 % (own arithmetic), so a month-end 20 % stop acts like a continuous stop of about 22 % on a smooth path, while real crashes that reverse within the month escape it entirely. | [11] | abstract | abstract (peer-reviewed) / own | medium (formula) / low (application) |
| 11 | Counter-evidence: "At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility"; stop rules improve absolute expected return in falling markets. | [10], [12] | abstracts | abstract (peer-reviewed) | medium |
| 12 | Counter-perspective on hedging: for German, Japanese, British and American investors 1975–2009, currency hedging "substantially reduced the volatility" of foreign investments, also at horizons up to five years. | [13] | abstract | working-paper (abstract) | low |
| 13 | After Czech tax (15 %, FIFO, 3-year test, no exemption), full paths: ACWI CZK daily 2001–2026 buy and hold 5.07 % a year vs R2-1 1.75 % (end wealth 0.434 of buy and hold); from 2010 11.22 % vs 4.74 % (0.361); US in CZK 1993–2026 9.99 % vs 5.51 % (0.245). | [1] | "After Czech tax" blocks | own | low |
| 14 | `benchmark.py` (BENCHMARK.md defaults, both exemptions 0, 1 round trip a year): break-even 8.09 % gross over 3 years in the 7 % scenario (809.1 bps per round trip); R2-1 on the ETF core at 2.2 / 2.5 / 7.0 % gross ends 10 years at 500 000 CZK with 597 970 / 613 113 / 885 690 CZK vs 966 791 CZK. | [1] | `data/grid.txt`, `data/projection.txt` | own | low |

Every row has its excerpt or output line in `data/sources.md`. Rows 8 to 12 explain or challenge
the own results; they do not raise their confidence (PROTOCOL 4.7).

## Analysis

**Setup and validation.** `data/czk_stop.py` reuses the reviewed loaders (`restart_rules.prep`,
`french`) and the tax routine of run 20261219T1500 and re-implements R0 / R2-1 with a switch
for the check frequency. The MSCI CZK series are computed by MSCI itself (daily from 2000-12-29;
the endpoint refuses dates before 1997, so no longer MSCI history). The US and developed series
are converted with CNB fixings (the 14:30 Prague fixing carried to the US close, which adds daily
noise but no bias over months). Cash earns the CNB two-week repo rate (back-filled 11.30 % for
1993-01 to 1995-12, about 3 years). Validation: on MSCI's monthly ACWI CZK the code gives R2-1
1.000 against 0.999 in run 20261219T1500 (which used EUR levels times the ECB rate), and the
stop dates of the USD control (August 1998, December 2000) match the reviewed US runs.

**1. The 0.999 was a monthly-check artefact.** With the same index and dates, switching from
month-end checks to daily checks moves the median from 1.000 to 0.652 (#1, #2). The reason is
visible in the raw series (#5): in 2015–16 and 2020 the ACWI in CZK fell more than 20 % below its
peak within the month and recovered before the month ended. A month-end rule never saw those
troughs; a daily rule sold near them, waited for the 10-month average, and in windows starting
2010 or later the 2020 fall was the second stop, so the account stayed flat through 2020–2026.
That is the same failure the reviewed USD runs found (stops in 2011 and 2016 left the account
flat from 2016). The user's limit ("a drawdown of 20 % from the account's peak stops all
trading", PROTOCOL 4.6) describes a bot that watches its equity at least daily, so the daily
figure is the relevant one.

**2. The longer CZK sample does not rescue the target either.** US equities in CZK from 1993
(the longest free daily CZK history) give 0.667 with daily checks (#3). The early start years
look excellent (medians 1.4 to 2.6 for windows starting 1993–2001) because the stop sold in
September 1998 and December 2000 and avoided the 2000–03 bear market, which was **deeper in CZK
than in USD** (−60.8 % vs −49.2 % on US equities, −54.7 % vs −41.8 % on ACWI, #6) because the
koruna rose from about 42 to about 26 per dollar. Every start from 2002 on is below 0.87. So the
long sample replaces one lucky regime (no month-end 20 % fall after 2009) with another (the
stop dodged a slow bear market), and the median over all windows is still about two thirds.

**3. The koruna effect is real but episodic.** The pre-registered structural hypothesis is
partly confirmed. World equities and USD/CZK move against each other (−0.46 monthly, −0.58 since
2010, #7), and the koruna cushioned the fast crashes of 2011, 2020 and 2022 by 6 to 10 points
(#6), as the literature on developed "safe-haven" and emerging "risk" currencies predicts (#8)
and as the CNB itself described in March 2020 (#9). But the cushion has three limits. It helped
little in 2008 (−54.7 % vs −58.4 %) because the koruna was at a record high in mid-2008 and
fell only in the second half. It reverses in slow, dollar-weakening bear markets (2000–03) and
in dollar-specific falls (2015–16, early 2025), when the CZK drawdown is the deeper one. And the
CNB's own research says the sign depends on the stress regime (#9). Refutation criterion (d) is
therefore not met for 2008 and 2020 (CZK shallower), so the mechanism stands, but it does not
make the daily stop cheap: the USD controls of the same indices are even slightly better than
CZK (0.784 vs 0.652 on ACWI) because the CZK version crossed −20 % in 2015–16 and the USD
version did not.

**4. What month-end checks really buy.** The month-end variant is not free money. It is a looser
limit: worst drawdowns of 31 % to 36 % in CZK (#2) and about 44 % to 47 % in USD (`czk_stop.txt`, "me" rows of S1u, S3u, S4u), which breaks the
user's 20 % cap. Its low cost in CZK rests on two episodes in 26 years and is not robust across
currencies (0.70 to 0.86 in USD, #4). Theory agrees on the direction: discrete monitoring acts
like a wider barrier (#10), and Kaminski and Lo find that stop rules applied at longer sampling
frequencies can even add return (#11), which is consistent with the CZK month-end figures. This
is the strongest pro-stop evidence found, and it supports only a different rule than the one
U-25 asks about.

**5. Pre-registered verdict.** (a) "Refuted" needed medians ≥ 0.95 and 10th percentiles ≥ 0.85 in
every CZK sample with both check frequencies: failed in S1, S3, S4 daily. (b) "Survives intact"
needed a median below 0.90 in at least two CZK samples: met (0.652, 0.634, 0.667). Verdict: **the
target survives intact**. The pre-registration expected "survives, weakened" with daily ACWI
medians of 0.90 to 1.00 and long-sample medians of 0.80 to 0.95; the measured stop cost is larger
than that prior.

**Risk-rule checklist (adapted from PROTOCOL 4.4; R2-1 on a 1x ETF core).** 1. Samples above
(CZK: 2001–2026 daily MSCI, 1993–2026 daily US and monthly developed; USD controls). 2. Nothing
tuned; 2010+ reported separately in the full paths (S4 from 2010: R2-1 0.265 of buy and hold
with daily checks, 0.951 with month-end checks). 3. 10 bps per switch, CNB repo cash, FIFO tax.
4. The stop rule is the user's own (2026-12-15), not a published edge. 5. Reproduces run
20261219T1500's monthly CZK figure; USD controls match earlier runs. 6. Two rules re-measured,
logged descriptively in `trials.md`. 7. Any UCITS world ETF; daily checks need a bot or a daily
manual look. 8. Feasible at every account size. 9. Below buy and hold in every daily-check
sample, before and after tax (#13). 10. Return over time: gross pessimistic / base / optimistic
2.2 / 2.5 / 7.0 % a year (= 7 % × ratio^(1/10) for 0.634 World daily, 0.652 ACWI daily, 1.000
month-end checks; the convention of runs 20261219T0300 and 1500); volatility about 10 % to 15 %
(flat for part of the decade); worst loss from the start −27 % to −35 % (daily) and −31 % to −36 %
(month-end); about 0.1 to 0.3 round trips a year (modelled as 1, which overstates the cost and
tax drag of the optimistic case); position fraction 1. `--project` after 10 years at
250 000 / 500 000 / 1 000 000 CZK, base 306 557 / 613 113 / 1 226 227 CZK against
483 396 / 966 791 / 1 933 582 CZK (1, 3, 5 years in `data/projection.txt`). Grid: break-even 6.90 %
(1 year) and 8.09 % (3 years) gross in the 7 % scenario, 689.5 and 809.1 bps per round trip;
other scenarios and the 20 % volatility column in `data/grid.txt`.

**Counter-arguments and limitations.** (a) Only 26 years of MSCI data in CZK and 34 years of
converted US data, about 2.6 to 3.4 independent decades; every median above rests on a handful
of episodes. (b) The CZK did not exist before 1993 and no long free FX series for a European
proxy was reachable (Fed, FRED, Bundesbank refused), so no pre-1993 test. (c) Daily checks at
the close with a one-day lag; an intraday check would fire even more often. (d) The repo rate is
an upper bound for what a retail account earns in cash; the flat 2.44 % sensitivity moves the
medians by about 0.03 (#1). (e) The user holds VWCE in EUR; a world ETF in EUR converted to CZK is
what MSCI's CZK series models, apart from tracking difference. (f) All literature rows rest on
abstracts (full texts of Campbell et al. and Kaminski and Lo were blocked), so they are medium
at most and explain rather than prove.

**Deviations from the pre-registration.** None in rules, samples or code design. Additions: a
monthly correlation of world equities and USD/CZK, and a split of US-in-CZK medians by start
year, both descriptive. The relative kill K1 was not re-run: on a pure ETF core it compares the
core with itself and can never fire (identity noted in the pre-registration). The
"opposite answer" searches found the Kaminski–Lo and Arratia–Dorador results (#11), which favour
stops; they are weighed in point 4. The trials row was appended after the run (descriptive
re-measurement of rules registered on 2026-12-17/18, no new candidate).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1/#5 daily stop fires where month-end does not | MSCI ACWI CZK daily JSON re-read with an independent 6-line script | intramonth −22.81 % (2016-02-11) and −25.74 % (2020-03-23) vs month-end −15.27 % / −17.37 % | added as row #5 |
| #8 USD, EUR, CHF move against world equities | [7] econpapers raw HTML, grep of the sentence | confirmed word for word | none |
| #9 koruna depreciates under intense stress | [14] econpapers raw HTML, grep | confirmed word for word | none |
| #2 reproduces 0.999 | S2f (flat 2.44 %, MSCI monthly CZK) vs run 20261219T1500 | 1.000 vs 0.999 | noted in Analysis |

Extra counter-evidence search ("Czech koruna safe haven or risk currency correlation with
global equities CNB working paper risk-off depreciation", search log #16): found CNB WP 2014/07
and the CNB box (#9), both saying the koruna weakens under strong stress, i.e. the cushion exists
in severe crashes; nothing showing that a daily-checked 20 % stop on a world ETF is cheap for a
CZK investor. Conclusion unchanged. Caps: own rows low; abstract-only peer-reviewed rows medium
(#8, #10 formula, #11); working-paper abstracts low (#12, #9 WP part); the CNB situation report
is primary (medium as a single empirical statement), the undated CNB box primary-old (medium).

## Implications for EvilTrade

- **D6 / U-25:** the recommendation "no automatic stop on an ETF core, alert only; the 20 % stop
  with one restart only on active capital" **survives this devil's-advocate run intact**. The
  CZK caveat added on 2026-12-19 (INDEX.md, DECISIONS.md, Q-181: "on ACWI in CZK the stop barely
  fired") should be replaced: with daily checks the stop costs a CZK investor in a world ETF
  about as much as a USD investor (median about 0.63 to 0.67 of buy and hold's 10-year result,
  10th percentile 0.44 to 0.54, fires in every decade since 2001). The 0.999 belongs to a
  month-end-only check, which is a looser limit (losses to 31 % to 36 %).
- **U-25 wording:** "keeps about 50 % to 83 %" can stay; add "also in Czech crowns with daily
  checks (about 63 % to 67 %)".
- **D1:** unchanged (this run tests a risk rule, not an edge).
- **Bot design:** if the user wants a whole-account stop anyway, the harness must state its
  check frequency; month-end checks and daily checks are different rules with different costs
  and different loss caps.

Questions for the user: None new (U-25 covers it; the review may add the CZK figures to it).

## Open questions

1. Replace the CZK caveat in INDEX.md / DECISIONS.md / U-25 ("on MSCI ACWI in CZK the stop
   barely fired, median 0.999") with the daily-check CZK figures (median 0.63 to 0.67, p10 0.44
   to 0.54, fires in 100 % of decades); the 0.999 is a month-end-check artefact. (D6, U-25; P2)
   (run 20261220T0600)
2. Should every stop figure in the knowledge base state its check frequency, and should
   `tools/backtest/` take the check frequency as an explicit parameter (daily, month-end), since
   the two give medians of 0.65 and 1.00 on the same CZK data? (D6, bot design; P3)
   (run 20261220T0600)

## Sources

1. Own calculation: `data/czk_stop.py` (imports `french`, `prep` from run 20261217T0300 and `after_tax` from run 20261219T1500, which uses `tools/backtest/cz_tax.py`), output `data/czk_stop.txt`; inputs via `data/fetch_inputs.sh`, sha256 in `data/inputs.sha256`; `tools/benchmark.py` outputs `data/grid.txt`, `data/projection.txt`. 2026-12-20.
2. MSCI, end-of-day index levels, MSCI ACWI (892400) and MSCI World (990100), net total return, in CZK and USD, daily 2000-12-29 to 2026-12-18 and ACWI CZK month-end, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (parameters in `fetch_inputs.sh`), accessed 2026-12-20, full data (primary, licence-restricted, not committed).
3. Czech National Bank, daily FX market fixings 1993–2026, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/rok.txt?rok=YYYY, accessed 2026-12-20, full data (primary).
4. Czech National Bank, history of the two-week repo rate, https://www.cnb.cz/cs/casto-kladene-dotazy/.galleries/vyvoj_repo_historie.txt, accessed 2026-12-20, full data (primary).
5. Kenneth R. French Data Library, F-F Research Data Factors (daily) and Developed 3 Factors (monthly), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-20, full data (primary).
6. Czech National Bank, Bank Board press conference, "2nd Situation Report on Economic and Monetary Developments", 26 March 2020, https://www.cnb.cz/export/sites/cnb/en/monetary-policy/.galleries/bank_board_minutes/2020/tk_02sz2020_aj.pdf, accessed 2026-12-20, official page (full text).
7. Campbell, J. Y., Serfaty-de Medeiros, K. and Viceira, L. M., "Global Currency Hedging", Journal of Finance 65(1) (2010) 87-121, https://econpapers.repec.org/RePEc:bla:jfinan:v:65:y:2010:i:1:p:87-121, accessed 2026-12-20, abstract only.
8. Ranaldo, A. and Söderlind, P., "Safe Haven Currencies", Review of Finance 14(3) (2010) 385-407, https://econpapers.repec.org/RePEc:oup:revfin:v:14:y:2010:i:3:p:385-407, accessed 2026-12-20, abstract only.
9. Cho, J.-W., Choi, J. H., Kim, T. and Kim, W., "Flight-to-quality and correlation between currency and stock returns", Journal of Banking & Finance 62 (2016) 191-212, https://econpapers.repec.org/RePEc:eee:jbfina:v:62:y:2016:i:c:p:191-212, accessed 2026-12-20, abstract only.
10. Kaminski, K. M. and Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234-254, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, accessed 2026-12-20, abstract only.
11. Broadie, M., Glasserman, P. and Kou, S., "A Continuity Correction for Discrete Barrier Options", Mathematical Finance 7(4) (1997) 325-349, https://econpapers.repec.org/RePEc:bla:mathfi:v:7:y:1997:i:4:p:325-349, accessed 2026-12-20, abstract only.
12. Arratia, A. and Dorador, A., "On the efficacy of stop-loss rules in the presence of overnight gaps", Quantitative Finance 19(11) (2019) 1857-1873, https://econpapers.repec.org/RePEc:taf:quantf:v:19:y:2019:i:11:p:1857-1873, accessed 2026-12-20, abstract only.
13. Schmittmann, J. M., "Currency Hedging for International Portfolios", IMF Working Paper 10/151 (2010), https://econpapers.repec.org/RePEc:imf:imfwpa:10/151, accessed 2026-12-20, abstract only.
14. Adam, T., Benecká, S. and Matějů, J., "Risk Aversion, Financial Stress and Their Non-Linear Impact on Exchange Rates", CNB Working Paper 2014/07, https://econpapers.repec.org/RePEc:cnb:wpaper:2014/07, accessed 2026-12-20, abstract only.
15. Czech National Bank, Inflation Report box "The CZK/USD exchange rate at a time of uncertainty" (undated on the page, older than 12 months), https://cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/The-CZK-USD-exchange-rate-at-a-time-of-uncertainty, accessed 2026-12-20, official page.
16. Runs: reviewed [20261219T0300_Stop-Form-Absolute-vs-Relative](../20261219T0300_Stop-Form-Absolute-vs-Relative/README.md), [20261219T1500_Graduated-Drawdown-Control](../20261219T1500_Graduated-Drawdown-Control/README.md), [20261217T0300_Restart-Rule-After-DD-Stop](../20261217T0300_Restart-Rule-After-DD-Stop/README.md), [20261216T1800_Account-Size-Returns-And-DD-Stop](../20261216T1800_Account-Size-Returns-And-DD-Stop/README.md).

Leads not accessed: full texts of Campbell et al. 2010 (Harvard DASH, NBER w13088 and
scholar.harvard.edu returned HTML, 403 or a verification page) and Kaminski and Lo 2014 (MIT
DSpace verification page); Fed H.10 / FRED DEXGEUS / Bundesbank BBEX3 for a pre-1993 European
currency proxy; MSCI history before 1997 from the app2 endpoint.

## Review note (2026-12-20, review 20261220T2100)

Row #5 measures each drawdown from the peak **inside the episode window** (from 2015-05-01, as in
the episode block of `czk_stop.txt`), not from the all-time running peak. Recomputed by the review
from the same MSCI file (sha256 identical): from the all-time peak the 2015–16 trough is −24.37 %
intramonth (2016-02-11) and −16.98 % at the deepest month-end; 2020 (−25.74 % / −17.37 %) and 2025
(−19.87 % / −13.96 %) match. The correction makes the intramonth versus month-end gap larger, so the
conclusion is unchanged. `czk_stop.py` was re-run on freshly downloaded inputs and reproduced
`czk_stop.txt` exactly.
