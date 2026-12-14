# Panic guard: does a pre-committed re-entry rule remove the cost of a panic sale?

- Run: 20261214T1800_Panic-Guard-Reentry-Rule
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-077   Decisions: D1, D6
- Research question: Does a pre-committed re-entry rule (after any manual sale the bot schedules re-entry after N months or on the 10-month SMA signal) remove most of the cost of a panic sale at near-zero expected cost, on long data and after Czech tax?
- Devil's advocate: no
- Plan: today's plan row for 18:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).
- Context note: the plan was written at 00:00, before two user statements recorded later today in
  project memory and the open-questions Inbox (both not yet in DECISIONS.md): the user's answer to
  U-11 ("would not sell in a crash, would rather buy more") and the 2026-12-14 direction change
  (the bot is meant for active strategies that beat buy and hold; the real account may not be
  lost). Both lower the value of a panic guard for the passive holding. The run keeps the planned
  question (PROTOCOL 6.1) but also asks the transferable question for the new direction: does a
  drawdown stop with a pre-committed re-entry rule (a kill switch for an active strategy account)
  help or hurt, according to the stop-loss literature?

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  (1) On long data (US from 1926, developed and single countries from 1975/1990) a panic sale at a
  25 % to 45 % drawdown followed by a **fixed re-entry after 6 to 12 months** or **on the 10-month
  SMA turning up** costs, on average across episodes, roughly 0 to 1 point a year over the
  following decade, versus about 2 to 5 points for "wait until the old peak" and 4+ points for
  "never return". So a re-entry rule removes most (about 70 % to 100 %) of the expected cost of a
  panic sale. The spread across episodes is wide: in 1929 to 1932 and 2008 a 6-month fixed
  re-entry re-enters too early and can be worse than staying out; in V-shaped crashes (1987, 2020)
  any delay costs several points of the rebound.
  (2) SMA re-entry is more robust across episodes than a fixed date (it waits out long bears and
  re-enters within months of a V-shaped bottom) but whipsaws.
  (3) The guard's own expected cost is near zero because it only acts after a sale the user made
  anyway; its real cost is design and operator attention.
  (4) Czech tax: at the user's sizes (up to 100 000 CZK) a single panic sale usually stays under
  the 100 000 CZK gross-proceeds exemption, so the tax effect is small; above it, selling lots
  held under 3 years taxes gains (often none at a drawdown) and re-entry restarts the 3-year clock,
  which matters only if the investor sells again within 3 years.
  (5) Behavioural literature: commitment devices (Thaler and Benartzi SMarT, Ashraf, Karlan and
  Yin) work for saving; there is little direct evidence on re-entry commitments after a sale.
  (6) Stop-loss literature (Kaminski and Lo): a stop-loss with re-entry adds value only when
  returns have momentum/serial correlation or regime switching; for a random walk it lowers the
  expected return. For an active strategy account, a drawdown kill switch is therefore mainly a
  risk control, not a return enhancer, and its re-entry rule must be fixed in advance.
- Why this prior: run 20261213T1200 (reviewed) found on MSCI ACWI in CZK 2000 to 2026 that a
  panic sale with re-entry after 6 to 12 months was mostly beneficial while "wait for the old
  price" or "never" cost a median 2 to 6 points a year; Elkind et al. (2022) found 30.9 % of
  panic sellers never return and selling helps only in rapidly falling markets; long-sample trend
  evidence (run 20261214T0900, unreviewed) shows SMA rules help in slow deep bears.
- What would refute or change it: (a) on long data the fixed or SMA re-entry rule leaves a median
  cost of 2 points a year or more after a panic sale (then the guard does not remove "most" of the
  cost); (b) the result depends on one or two episodes (1929, 2000-2009) and reverses in others;
  (c) peer-reviewed evidence that commitments to re-enter are not kept (people override them) or
  that reminders do not change investor behaviour; (d) Czech tax makes the sale plus re-entry
  materially costlier at 50 000 to 100 000 CZK than assumed.
- Search plan: own simulation on Kenneth French data (US market 1926+, developed 1990+,
  international countries 1975+), reusing run 20261214T0900's data fetch; peer-reviewed papers on
  stop-loss rules with re-entry (Kaminski and Lo 2014; Lo and Remorov 2017), panic selling
  (Elkind et al. 2022), commitment devices (Thaler and Benartzi 2004; Ashraf, Karlan and Yin
  2006; Beshears et al.), investor re-entry after crises (Hoffmann, Post and Pennings 2013;
  Giglio et al. 2021), reminders and nudges in investing; Czech Income Tax Act s. 4(1)(w)/(x)
  (current numbering), s. 10 on zakonyprolidi.cz. Key terms: "stop-loss rules re-entry", "panic
  selling re-entry", "commitment device investment", "reminders investor behavior", "investors
  return to stock market after crisis". Opposite-answer searches: "stop-loss rules reduce
  returns", "commitment devices fail / not kept", "reminders no effect investment", "time out of
  market cost missing best days".

## TL;DR
On 112, 77 and 51 drawdown episodes (thresholds 25 %, 35 %, 45 %) in US data from 1926 and 22
other markets from 1975 or 1990, a panic sale followed by **"wait for the old price"** cost a
median 3.3 to 6.9 points a year over the next decade and **"never return"** 6.9 to 8.5 points; a
pre-committed re-entry **after 3 to 6 months** or **on the 10-month SMA** cut the median cost to
about −1.4 to +0.5 points, so the guard removes roughly 80 % to 100 % of the median cost (#1, #3).
It is not near-zero per episode: a quarter to over a half of the episodes still cost more than
1 point a year, and the worst tenth 2.4 to 3.0 points (#2), and the result rests on my own
calculation (low confidence). The literature agrees on the mechanism: what makes panic selling
expensive is not coming back (30.9 % never do, #5), and stop-loss rules add value only when
returns have momentum, which index returns after crashes partly do (#6, #7). For this user the
value of a panic guard is now small (the user says they would buy more in a crash, and want an active
bot), but its lesson carries over: any kill switch of an active strategy needs a re-entry rule
fixed in advance (#7, #8).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Median cost of a panic sale (points a year over the 120 months after the sale, vs buy and hold, before tax) at thresholds 25 % / 35 % / 45 %: "wait for old peak" −3.28 / −4.77 / −6.87; "never" −6.89 / −7.56 / −8.54; fixed re-entry after 6 months −0.18 / +0.12 / −0.22; after 3 months −0.28 / +0.03 / +0.47; on the 10-month SMA −0.61 / −0.86 / −1.35; after 12 months −0.16 / −1.22 / −2.83; after 24 to 36 months −1.27 to −4.17. | [1] | `data/panic_guard.txt`, median column per threshold | own | low |
| 2 | The guard does not make a panic sale cheap in every episode: share of episodes still costing more than 1 point a year (T 35 %): fixed 6 months 36 %, SMA 47 %, against 94 % for "wait for old peak"; 10th percentile of the cost about −2.4 to −3.0 points a year for fixed 6 months and SMA at all thresholds. | [1] | `data/panic_guard.txt`, columns p10 and share<-1pt | own | low |
| 3 | Country episodes cluster in the same crises. Taking the median per sale year first (16 to 32 distinct years), the ranking holds but the guard looks less good: T 35 % fixed 3 m −0.11, fixed 6 m −0.82, SMA −1.03, peak −4.47, never −7.67 points a year. | [1] | `data/panic_guard.txt`, "clustered by sale year" lines | own | low |
| 4 | The SMA re-entry keeps the investor out a median 7 months after a panic sale (90th percentile 9 to 12, maximum 22 to 33); capping it at 12 months changes almost nothing. | [1] | `data/panic_guard.txt`, "sma rule: months out" lines; rule sma\|12 | own | low |
| 5 | Among 298 556 households at a large US brokerage (2003 to 2015), 30.9 % of panic sellers never returned to risky assets; of those who did, more than 58.5 % re-entered within half a year. | [5] | abstract; introduction (second finding); section 5 | peer-reviewed (accepted manuscript) | medium |
| 6 | Panic selling "is suboptimal if executed in an improving market, but it is beneficial as a stop-loss mechanism in rapidly deteriorating markets"; the benefit of stop-loss rules depends on investors returning to the market. | [5] | highlights; section 2.3 | peer-reviewed (accepted manuscript) | medium |
| 7 | Under a random walk the "stopping premium" of a stop-loss rule is always negative; with momentum (positive serial correlation) it can be positive. On index futures 1993 to 2011, stop-loss at monthly intervals raised return by 1.5 % and cut volatility by 5 % in one calibration. The rule is defined by an exit **and a separate re-entry** condition. | [4] | introduction pp. 3-5; Definition 1; Proposition 1 | working-paper (original pre-review manuscript of a JFM article) | low |
| 8 | On a large sample of individual US stocks, tight stop-loss strategies underperform buy and hold because of trading costs; outperformance needs high serial correlation; downside-risk reduction is modest; after exiting, a re-entry decision is needed. | [6] | thesis abstract; chapter introduction | working-paper (PhD thesis; chapter published in JFM 2017) | low |
| 9 | Pre-commitment works for saving: 78 % of employees offered "Save More Tomorrow" joined and 80 % stayed through the fourth pay raise. | [7] | abstract | peer-reviewed (abstract only) | medium |
| 10 | A commitment product was taken up by only 28.4 % of those offered it, but raised savings balances by 81 percentage points after 12 months relative to control. | [8] | abstract | peer-reviewed (abstract only) | medium |
| 11 | Randomised reminders increase saving in three field experiments. | [10] | abstract | peer-reviewed (abstract only) | medium |
| 12 | In 2008 to 2009 Dutch brokerage investors' return expectations and risk tolerance fell in the worst months and recovered towards the end; they kept trading and did not de-risk on average. | [9] | abstract | peer-reviewed (abstract only) | medium |
| 13 | Czech tax (version valid 1 Aug to 31 Dec 2026): proceeds from selling securities are exempt if their yearly sum does not exceed 100 000 CZK (s. 4(1)(t)), or for a security held more than 3 years (s. 4(1)(u)). | [2] | s. 4(1)(t), (u) | primary | high |
| 14 | Timing rules can avoid about 80 % of extreme down days and lower volatility, but do not improve long-run average return over buy and hold. | [11] | abstract | working-paper (abstract only) | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Method (own simulation, `data/panic_guard.py`).** An episode starts in a market the first
month the total-return index closes 25 %, 35 % or 45 % below its all-time high; a new episode
needs a new high. The investor holds 100 % equity until then, sells at that month-end (the
"panic"), and follows one rule: fixed re-entry after 3, 6, 12, 24 or 36 months; re-entry at the
first month-end at or above the 10-month SMA; re-entry when the old peak is regained; or never.
Outcome: annualised return over the next 120 months minus buy and hold, with TER 0.14 %, 0.17 %
per trade side and cash = T-bill − 0.30 % (same cost model as runs 13/0300 and 14/0900). Data:
French Data Library, US 1926 to 2026, developed markets from 1990, 21 countries from 1975, USD
investor with US cash (as in run 14/0900; the "foreign equity, home cash" structure resembles a
CZK investor in a world ETF). The panic month is the *first* crossing, not the bottom, which is
how real panic sales happen (they cluster during large moves, #5).

**Answer to Q-077.** Yes for the median, no for "near-zero in every case". Leaving the market
and waiting for the old price is the documented failure (−3 to −7 points a year over the next
decade, #1), close to "never return" (−7 to −9). Any rule that brings the money back within
about 3 to 7 months cuts that to roughly −1.4 to +0.5 points, which is 80 % to 100 % of the median
cost removed (#1). Fixed re-entry after 3 to 6 months was as good as or better than the SMA in
medians; the SMA was the steadier rule in the sense that it never sat out for years (median
7 months, #4) and its spread was a little narrower at 45 %. Longer fixed waits (12 months and
more) lose much of the benefit at deep thresholds, because the deepest falls rebound fast from
the bottom (US 1932, 2009). Tails remain: in a third to a half of episodes the guarded investor
still trails buy and hold by over 1 point a year for a decade, about 10 % of final wealth (#2),
and clustering by crisis year makes the guard look about 0.5 to 1 point worse than the raw
median (#3). The single biggest gain was in 1930 (US, sale at −35 %), where every rule beat buy
and hold because the market kept falling; this is Elkind et al.'s "stop-loss in rapidly
deteriorating markets" (#6).

**Why the result looks like this.** Kaminski and Lo show that a stop-loss lowers expected return
under a random walk and can raise it only if returns are persistent (#7); Lo and Remorov find
tight stops on single stocks lose to costs (#8); Malkiel et al. find timing lowers volatility but
not long-run return (#14). The panic sale is a stop-loss the investor did not choose. Its
expected cost is "time out of the market × equity premium" plus or minus what momentum around
crashes gives back. Keeping the time out short (re-entry rule) bounds the first term, which is
exactly what #1 shows.

**Will a user keep the commitment?** No study found tests pre-committed re-entry after a panic
sale directly; this is the main evidence gap. The nearest evidence is from saving: pre-commitment
plans are joined and kept by most of those who join (#9), but voluntary take-up of a binding
commitment can be low (#10), and simple reminders change behaviour (#11). Investors' fear in
2008 to 2009 was temporary and recovered by the end of the crisis (#12), which supports a
time-based reminder ("in 6 months, or when the trend turns up, you re-enter") rather than
waiting for the investor to feel safe. Counter-argument found in the search log: a lab study
(UCD WP 19/21, not opened) suggests people overestimate their demand for commitment, and Elkind
et al.'s 30.9 % who never return (#5) show that some sellers simply leave; a reminder cannot
force a re-entry. Since the bot may not trade at Trading 212 on its own, the guard is in any case
a reminder, not an order (DECISIONS D4).

**Czech tax.** A single panic sale at the user's sizes is exempt under the 100 000 CZK yearly
sum (#13): a 100 000 CZK account after a 35 % fall is worth about 65 000 CZK. Losses are the
usual case at a drawdown, so tax would be small anyway. Re-entry restarts the 3-year clock
(s. 4(1)(u)) for the new lots, which matters only if the user sells again within 3 years and
above the 100 000 CZK sum. The real tax risk is outside this project: if a panic sale hit the
user's own larger monthly-investment portfolio, the 100 000 CZK sum could be exceeded, and lots
held under 3 years would be taxed on any gain (own reading; the sum is per taxpayer across all
sales, run 20261214T0300, unreviewed).

**Benchmark tool** (`data/benchmark_runs.txt`, defaults of BENCHMARK.md: TER 0.14 %, half spread
0.02 % strategy / 0.01 % benchmark, FX 0.15 % in and out, tax 15 %, 3-year test, 100 000 CZK
exemption). One round trip a year costs 0.04 % a year in trading costs; break-even gross return
6.87 % (1 year) and 6.88 % (3 years) against the 7 % scenario, 687 to 688 bps per round trip as
total edge (`--grid --round-trips 1`, full grid in the file; 0 %, 4 %, 10 % and the volatility
column there too). The tool treats a strategy as trading every year, so its 100 000 CZK rows
(tax every year) overstate the cost of one panic sale. `--project` with gross 7.0 % (guard, best
case), 6.0 % (guard at its clustered median, about −1 point) and 2.2 % ("wait for old peak",
about −4.8 points) at 50 000 CZK over 10 years: 97 697, 88 938 and 61 727 CZK against 96 679 CZK
for the benchmark. These are conditional on a panic sale in year one; they are not expected
returns of a strategy.

**Strategy checklist (PROTOCOL 4.4).** The guard is a behavioural safeguard, not a return
strategy, and is not claimed to be profitable. (1) Sample: US 1926 to 2026, developed 1990+,
21 countries 1975+, monthly. (2) Out-of-sample: the rules were fixed in the pre-registration
(3, 6, 12 months, SMA) and not tuned; 24 and 36 months and the 12-month cap were added as
"stay out" baselines; 9 rules × 3 thresholds = 27 cells, so reading the single best cell is
data-snooping. (3) Costs included (0.17 % per side, TER, cash spread). (4) Post-publication: n/a.
(5) Replication: direction agrees with run 13/1200 on MSCI ACWI in CZK. (6) Multiple testing:
the conclusion uses the whole family of short re-entry rules, not one cell. (7) EU retail: one
ETF sale and buy. (8) Feasible at all sizes. (9) Benchmark: above. (10) Return over time: as
`--project` above, conditional on a panic.

**Transfer to the new direction (active strategies).** The user now wants an active bot and says
the real account may not be lost (Inbox, 2026-12-14). A drawdown kill switch on an active
strategy is a stop-loss in the sense of #7 and #8: it lowers expected return unless returns are
persistent, and tight stops lose to costs. Two consequences for the design: (a) a **market**
stop (cut exposure after an x % fall) needs its re-entry rule fixed in advance, or it becomes the
costly "wait for the old price" branch of #1; (b) a **model** kill switch (the strategy itself
looks broken) is different: re-entry should depend on a pre-registered re-validation, not on
time, and every kill-and-restart variant counts as a trial for the deflated Sharpe ratio (D6).

**Counter-arguments and limitations.** Only my own calculation supports the numbers; 77 episodes
at 35 % come from about 24 distinct crisis years; country series are in USD with US cash, not
CZK; month-end data miss intramonth panic; the 10-year horizon is cut short for recent episodes
(minimum 60 months); no tax in the simulation. The 1930 episode alone helps every rule strongly.
The behavioural link (will a reminder be followed?) rests on saving studies, not on investing.

**Deviations from the pre-registration.** (1) Confirmed: short re-entry rules remove most of the
median cost and the cost of "peak" and "never" is large (3 to 9 points rather than the 2 to 5
expected for "peak"). (2) Partly refuted: the pre-registration expected fixed 6 to 12 months to
cost 0 to 1 point; 12 months costs 1.2 to 2.8 points at 35 % to 45 %, and the SMA was not more
robust than a 3 to 6 month fixed date in medians. (3) The guard is not near-zero in every
episode (#2). (4) Searches for Beshears et al., Giglio et al. and investor-flow studies were not
opened in full (run 13/1200 already covered Giglio et al.); the pre-registration's tax paragraph
named s. 4(1)(w)/(x), the correct provisions are s. 4(1)(t) and (u). (5) Only two primary
sources (law text, French data) instead of three; no regulator report on re-entry was found.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #5 30.9 % never return, 58.5 % within half a year | [5] PDF downloaded again, text searched for the archived sentence | Matches word for word | none |
| #7 stopping premium negative under random walk; +1.5 % return, −5 % volatility | [4] PDF downloaded again, three archived phrases searched | All three match | evidence type lowered to working-paper because the open copy is the pre-review "Original manuscript" (cap low) |
| #13 100 000 CZK sum and 3-year test | [2] page fetched again | Both phrases and the version line "01.08.2026 - 31.12.2026" match | none |

Extra counter-evidence search: "best and worst stock market days cluster ... missing best days
market timing after crash" found Malkiel, Saha and Grecu (2009): timing lowers volatility but
not long-run return (#14). This supports the view that a panic sale costs return unless the
investor re-enters quickly; it does not change the conclusion. Confidence caps (PROTOCOL 4.3)
checked: own rows low; abstract-only peer-reviewed rows medium; working papers low; law high.

## Implications for EvilTrade

- **D1 / U-11.** The panic guard is a cheap safeguard (a reminder rule: "re-enter after 6 months
  or when the 10-month SMA turns up, whichever first"), and it removes most of the median cost of
  a panic sale (low confidence). But the user has said they would not sell in a crash and would
  rather buy more, and that they do not want a passive watchdog bot (both 2026-12-14, to be
  recorded by the review). So it does not change D1 and does not justify a bot on its own. If
  any bot is built, add it as a minor feature at near-zero cost.
- **D6 / active bot design.** Any drawdown or model kill switch of an active strategy must have
  its re-entry rule written down before the test, and kill-and-restart variants count as trials.
  A market stop-loss is a return drag unless the strategy's returns are persistent (#7, #8).
- **D7.** No change; a single sale at these sizes stays within the 100 000 CZK sum.
- **Benchmark.** No parameter change.
- Questions for the user: None.

## Open questions
- 2026-12-14 | 20261214T1800_Panic-Guard-Reentry-Rule | Risk management | D6, D5 | P2 | For the active strategies now in scope: what kill-switch design (strategy drawdown limit, model-failure test, volatility targeting) and pre-registered re-entry rule does the evidence support, how much does each cost in expected return (stop-loss value needs persistent returns), and how are kill-and-restart variants counted in the deflated Sharpe ratio?
- 2026-12-14 | 20261214T1800_Panic-Guard-Reentry-Rule | Risk management | D1 | P3 | Is there direct evidence (field or brokerage data) that investors who set a re-entry plan or receive re-entry reminders after selling in a crash actually re-enter sooner than those who do not?

## Sources
1. Own simulation, `data/panic_guard.py`, output `data/panic_guard.txt`; `data/benchmark_runs.txt` (tools/benchmark.py). 2026-12-14.
2. Act No. 586/1992 Sb., on income taxes, s. 4(1)(t) and (u), consolidated version 01.08.2026 to 31.12.2026 (version 157), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-14, official page (law text).
3. Kenneth R. French Data Library (F-F Research Data Factors, Developed 3 Factors, International Countries), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, downloaded 2026-12-14 with the fetch script of run 20261214T0900, full data.
4. Kaminski, K. M. and Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234-254, https://dspace.mit.edu/handle/1721.1/114876 (original manuscript; published version https://doi.org/10.1016/J.FINMAR.2013.07.001), accessed 2026-12-14, full text (pre-review manuscript).
5. Elkind, D., Kaminski, K., Lo, A. W., Siah, K. W. and Wong, C. H., "When Do Investors Freak Out? Machine Learning Predictions of Panic Selling", Journal of Financial Data Science 4(1) (2022) 11-39, https://dspace.mit.edu/handle/1721.1/141712, accessed 2026-12-14, full text (accepted manuscript).
6. Remorov, A., "Dynamic Trading and Behavioral Finance", PhD thesis, MIT Sloan, June 2016 (includes the work published as Lo and Remorov, Journal of Financial Markets 34 (2017) 1-15), https://dspace.mit.edu/handle/1721.1/107017, accessed 2026-12-14, full text.
7. Thaler, R. H. and Benartzi, S., "Save More Tomorrow: Using Behavioral Economics to Increase Employee Saving", Journal of Political Economy 112(S1) (2004) S164-S187, https://econpapers.repec.org/RePEc:ucp:jpolec:v:112:y:2004:i:s1:p:s164-s187, accessed 2026-12-14, abstract only.
8. Ashraf, N., Karlan, D. and Yin, W., "Tying Odysseus to the Mast: Evidence From a Commitment Savings Product in the Philippines", Quarterly Journal of Economics 121(2) (2006) 635-672, https://econpapers.repec.org/RePEc:oup:qjecon:v:121:y:2006:i:2:p:635-672, accessed 2026-12-14, abstract only.
9. Hoffmann, A. O. I., Post, T. and Pennings, J. M. E., "Individual investor perceptions and behavior during the financial crisis", Journal of Banking & Finance 37(1) (2013) 60-74, https://econpapers.repec.org/RePEc:eee:jbfina:v:37:y:2013:i:1:p:60-74, accessed 2026-12-14, abstract only.
10. Karlan, D., McConnell, M., Mullainathan, S. and Zinman, J., "Getting to the Top of Mind: How Reminders Increase Saving", Management Science 62(12) (2016) 3393-3411; NBER WP 16205, https://econpapers.repec.org/RePEc:nbr:nberwo:16205, accessed 2026-12-14, abstract only.
11. Malkiel, B. G., Saha, A. and Grecu, A., "The Clustering of Extreme Movements: Stock Prices and the Weather", Princeton CEPS Working Paper 186 (2009), https://econpapers.repec.org/RePEc:pri:cepsud:186, accessed 2026-12-14, abstract only.

Leads not accessed: Beshears, Choi, Harris, Laibson, Madrian and Sakong, "Which early withdrawal
penalty attracts the most deposits to a commitment savings account?" (J. Public Economics 2020);
UCD Working Paper WP19/21 on overdemand for commitment (https://www.ucd.ie/economics/t4media/WP19_21.pdf);
Hoopes, Langetieg, Nagel, Reck, Slemrod and Stuart, "Who Sold During the Crash of 2008-9?" (NBER
w22209); Klement (2013), "Assessing stop-loss and re-entry strategies" (SSRN, blocked from the
container); Lo and Remorov (2017) published version (paywalled).
