# Behaviour gap of low-frequency index investors and rule-based de-risking

- Run: 20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking
- Status: complete
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-052, Q-034   Decisions: D1, D6
- Research question: How large is the behaviour gap of retail investors who hold index funds or ETFs at low frequency, and is there evidence that a pre-committed rule (automatic de-risking, savings plan, default) reduces it by more than the 1 to 3 points a year a trend overlay costs?
- Devil's advocate: no
- Length: about 2 900 words from TL;DR to Open questions, mostly the 15-row Key findings table; not split because gap size and the effect of rules answer one user question (U-9).
- Plan: today's plan row for 12:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  (1) The measured investor return gap (dollar-weighted minus time-weighted return) is real but
  modest for low-cost index funds: roughly 0 to 1 point a year for broad index or allocation
  funds held through savings plans, larger (1 to 2+ points) for sector, thematic, volatile and
  tactical funds and for ETFs traded by active retail investors. Part of the headline gap
  (Dalbar-style 3 to 5 points) is a measurement artefact of the method.
  (2) Investors in automatic, inertial set-ups (401(k) defaults, target-date funds, regular
  savings plans) trade very little in crashes (2008, March 2020); the gap is concentrated in a
  minority of active traders.
  (3) There is little or no direct peer-reviewed evidence that a trend or de-risking *timing*
  rule reduces the investor's own behaviour gap; rules that are themselves "sell after a fall"
  (trend overlays) mechanise the behaviour the gap measures, and tactical funds show larger,
  not smaller, investor gaps. The evidence-backed behavioural fixes are automatic contributions,
  defaults, automatic rebalancing / balanced funds, and not looking.
  Expected conclusion: for this user, the behaviour argument does not justify paying 1 to 3
  points a year for a trend overlay; the cheaper fix is a pre-committed savings plan (AutoInvest)
  plus, if a smaller drawdown is wanted, a static mix with automatic rebalancing.
- Why this prior: Dichev (2007) and Friesen and Sapp (2007) found gaps of about 1.5 points a
  year for stock markets and equity funds; Morningstar's "Mind the Gap" reports smaller gaps for
  allocation and index funds; 401(k) inertia literature (Madrian and Shea; Choi et al.) shows
  defaults dominate behaviour. Earlier runs (20261211T0300, 20261212T1500) found overlays cost
  1 to 3 points a year.
- What would refute or change it: (a) credible evidence (peer-reviewed or regulator data) that
  low-frequency index/ETF investors lose 2 or more points a year mainly by selling after
  crashes; (b) evidence that investors following a rule-based de-risking product (managed
  volatility, trend, target-volatility, robo-advisor with risk rules) have a materially smaller
  gap than buy-and-hold index investors, by more than the overlay's cost; (c) evidence that
  savings plans or defaults do NOT reduce panic selling.
- Search plan: peer-reviewed papers (Dichev AER 2007; Friesen and Sapp JBF 2007; Hsu, Myers and
  Whitby 2016; Clare and Motson; Giglio, Maggiori, Stroebel and Utkus AER 2021 on Vanguard
  investors in COVID; Madrian and Shea QJE 2001; robo-advisor studies such as D'Acunto,
  Prabhala and Rossi RFS 2019; target-date fund studies such as Mitchell and Utkus), regulator
  data (ESMA, FCA, SEC, CNB), Vanguard "How America Saves" and Morningstar "Mind the Gap" only as
  secondary. Key terms: "dollar-weighted returns", "investor return gap", "behavior gap ETF",
  "panic selling March 2020 retail", "target-date fund trading crash", "robo-advisor
  rebalancing behavior", "managed volatility fund investor returns". Opposite-answer searches:
  "investor return gap measurement artefact / overstated", "trend following fund investors
  better timing", "rule-based investing reduces panic selling evidence", "savings plan
  investors sold 2020".

## TL;DR
The measured "behaviour gap" of fund investors is about 1.2 points a year in Morningstar's
dollar-weighted data, but only about 0.2 points for index mutual funds, about 0.5 points for US
equity funds and about 1.1 points for index ETFs (#1, #2), and two peer-reviewed studies find
that the part caused by bad timing is much smaller still, about 0.1 to 0.2 points a year (#3,
#4). Investors in automatic set-ups (target-date funds, managed accounts) barely traded in the
2020 crash, and most self-directed Vanguard investors did not trade either (#7, #8, #9); panic
selling is rare (9 % of households over 13 years) but costly for those who then stay out (#10,
#15). Rule-based de-risking products do **not** close the gap: investors in managed-futures
(trend) funds lost about 2.6 points a year to their own timing (#11), while the evidence-backed
fixes are automation, defaults and all-in-one rebalanced funds (#2, #7, #12). For a typical
investor the behaviour argument is worth about 0.1 to 0.5 points a year, less than the 1 to
3 points a trend overlay costs, so it justifies the overlay only for an investor who expects to
panic-sell and stay out with a probability of roughly a third or more per decade (own estimate).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The average dollar in US funds and ETFs earned 8.7 % a year in the 10 years to 31 Dec 2025, "about 1.2 percentage points per year less" than the funds' 9.9 %; in US stock funds and ETFs 12.8 % against 13.3 % (gap about 0.5 points). | [1] | paras. 2-3 | working-paper (industry study) | low |
| 2 | Morningstar 2024 edition (10 years to 2023): index mutual funds gap −0.2 % a year, index ETFs −1.1 %, allocation funds −0.4 points (narrowest); Morningstar links smaller gaps to automatic contributions and rebalancing (2026 edition repeats that allocation funds capture more). | [2], [1] | [2] passive section and takeaways; [1] "Simplicity and automation won out" | working-paper (industry study, same producer) | low |
| 3 | On the same sample as Morningstar's 2025 study (1.2 % a year gap, 2015 to 2024), poor timing by mutual fund investors costs only 0.10 % a year. | [4] | abstract | peer-reviewed (abstract only) | medium (with #4) |
| 4 | Most of the dollar-weighted shortfall of US stocks 1926 to 2002 (−1.26 % a year) is hindsight bias (−0.95 %), only −0.21 % is bad investor timing; Keswani and Stolin found Dichev's gap not robust to start and end dates. Earlier estimates: 1.6 % a year for US mutual funds (Friesen and Sapp), 0.8 % for UK funds (Clare and Motson). | [5] | abstract p. 2; section III pp. 20-21, Table V; pp. 4-5 | peer-reviewed (accepted manuscript) | medium (with #3) |
| 5 | German brokerage clients who used passive ETFs did not improve portfolio performance, even before costs, because of poor ETF timing and selection; those who trade more time worse. | [6] | abstract | peer-reviewed (abstract only) | medium |
| 6 | The sample was 6 949 investors (1 080 ETF users), 2005 to 2010; ETF portfolios did 1.16 % worse, of which 0.77 attributed to trading (unit and period not stated in the summary). | [7] | paras. 2-4 | secondary | low |
| 7 | In Q1 2020 only 2.1 % of 401(k) participants in target-date funds changed their portfolio, fewer still in robo-advised managed accounts, against 16.6 % of self-directed participants, whose changes "appear not to have reduced" quarterly returns. | [8] | abstract | working-paper (abstract only) | low |
| 8 | Vanguard retail clients (median 225 000 USD, about 60 years) cut their equity share by only 0.63 to 1.05 points on average in Feb to Mar 2020; 67 % to 73 % did not change their portfolios at all. | [9] | "Trading Behavior"; data section | peer-reviewed | medium |
| 9 | In H1 2020, 22 % of Vanguard households traded, 62 % of those moved money into equities, under 1 % abandoned equities completely. | [10] | key insights, 4th bullet | primary (vendor data on own clients) | low |
| 10 | Panic sales (90 % of an account's equity sold within a month, mostly by trades) hit 9.0 % of 298 556 US brokerage households in 2003 to 2015; 30.9 % of panic sellers never returned to risky assets, 58.5 % of returners came back within six months; the median investor earned zero to negative after selling; panic selling helped only as a stop-loss in rapidly falling markets. | [11] | abstract; introduction; section 5 | peer-reviewed (accepted manuscript) | medium |
| 11 | Investors in US "Systematic Trend" (managed-futures) funds earned about −0.4 % a year per dollar against the funds' 2.2 % (10 years to Oct 2025), by chasing returns; 86 % of low-correlation "oddball" funds had a negative investor gap. | [3] | sections "So Metal", "Sobering Results", "Tripwires" | working-paper (industry study) | low |
| 12 | Among over one million 401(k) participants, traders did no better than non-traders; periodic rebalancing helped, high turnover hurt, and holders of only balanced or lifecycle funds earned the highest risk-adjusted returns. | [12] | abstract | working-paper | low |
| 13 | A robo-advising tool reduced, but did not eliminate, the disposition effect, trend chasing and the rank effect. | [13] | abstract | working-paper | low |
| 14 | On one online platform, users of a robo-advisor that cut risk during the COVID-19 crash lost significantly less than matched self-directed investors; returns were similar in normal markets. | [14] | paras. 1-3 | secondary (university news on a peer-reviewed paper) | low |
| 15 | Own backtest, MSCI ACWI net in CZK 2000 to 2026: a buy-and-hold investor who panics once at a 35 % fall trails buy and hold in 77 % to 80 % of the 10-year windows with a panic, by a median 3.8 to 4.6 points a year, if they wait for the old price or never return; with a fixed re-entry after 6 to 12 months the panic sale was mostly beneficial. No 25 % month-end fall occurred in CZK after mid-2009. | [15] | `data/panic_vs_overlay.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**1. How large is the gap for low-frequency index investors?** Three layers of evidence give
three sizes. The headline Morningstar gap is 1.1 to 1.2 points a year across all funds (#1,
#2) and is stable across editions, but it mixes sectors, alternatives and thematic funds. For
the user's case (one broad index fund, bought regularly) the relevant cells are smaller: index
mutual funds −0.2, US equity funds about −0.5, allocation funds −0.4 (#1, #2). Index ETFs are
the exception at −1.1 (#2); Morningstar's own explanation is that ETFs are bought outside
pension plans, ad hoc, which fits the German brokerage evidence that retail ETF users time
badly (#5, #6). Then come the methodological critiques: a dollar-weighted gap is not a timing
cost. Hayley decomposes Dichev's market gap into −0.21 points of timing and −0.95 points of
hindsight bias (#4), and the FAJ re-examination of Morningstar's 2025 sample finds a timing cost
of 0.10 points (#3). Two independent peer-reviewed papers, on different samples and methods,
agree that the *timing* part is about 0.1 to 0.2 points a year (medium). The base rate for a
broad index investor is therefore near zero to half a point a year, and the measured 1 point
for ETF investors is an upper bound driven by investors who trade often.

**2. Who causes the gap, and when?** The 2020 crash is the best natural experiment. Most
investors did nothing: 67 % to 73 % of surveyed Vanguard clients made no change and the rest
cut equity by about a point (#8); under 1 % of Vanguard households left equities (#9); 2.1 % of
target-date investors changed anything against 16.6 % of self-directed 401(k) participants (#7).
Panic selling exists but is concentrated: 9 % of households over 13 years (#10). Its cost
depends on re-entry, not on the sale. Elkind et al. find selling was a useful stop-loss in
fast-falling markets and harmful in improving ones (#10). My own backtest on the user's index
in CZK says the same (#15): selling after a 25 % to 35 % fall and re-entering after 6 to 12
months *helped* in 2000 to 2009, while waiting for the old price or never coming back cost a
median 2 to 6 points a year over the decade in which it happened. 30.9 % of real panic sellers
never came back (#10), which is exactly the costly branch.

**3. Do rules reduce the gap by more than the overlay costs?** Two different things are called
"rules" here.
- *Automation and defaults* (savings plans, target-date funds, managed accounts, all-in-one
  rebalanced funds) are consistently linked with less trading in crashes and smaller gaps (#2,
  #7, #12), and robo-advice reduces classic biases (#13, #14). This evidence is observational
  (selection: people who choose defaults may be calmer) and mostly low confidence, but it all
  points the same way and costs nothing at Trading 212 (AutoInvest).
- *Timing rules that de-risk after falls* are different. No study found in this run shows that
  a retail investor following a trend rule earns more than a buy-and-hold investor because of
  better behaviour. The one direct product test points the other way: investors in systematic
  trend funds lost about 2.6 points a year to their own timing, more than the average fund
  investor (#11). A rule produces signals that feel wrong (exits before rebounds, long periods
  behind the index, as the overlay did after 2009 in run 20261212T1500), and each signal is a
  chance to override or abandon it. The positive robo-advisor crash result (#14) is evidence
  that *automatic* de-risking executed by a system the investor does not override can cut crash
  losses, but it covers one crash on one platform, comes from a news summary, and measures crash
  losses, not long-run returns.

**4. Comparison with the overlay's cost (own estimate, low).** Expected behavioural cost of a
buy-and-hold index investor ≈ probability of a panic-and-stay-out episode per decade ×
conditional cost. With about 7 % of households panicking per decade (9 % over 13 years, #10),
about a third of them staying out, and a conditional cost of 3 to 6 points a year (#15), the
population average is about 0.1 to 0.4 points a year, consistent with #3 and #4. The full trend
overlay costs about 1 to 3 points a year on this index (reviewed, run 20261212T1500; D1); a
50/50 partial overlay a median 0 to 0.8 points (unreviewed, run 20261213T0300). Break-even
probability = overlay cost / conditional cost: about 1/6 to 1/2 for the full overlay (1 to 3
points against 6 points) and up to 1 if the conditional cost is only 3 points. So the overlay
pays for itself on behaviour grounds only if the user judges their own chance of selling in a
deep crash *and staying out* at roughly one in three per decade or higher, and only if they
would not override the overlay itself, which the trend-fund evidence makes doubtful.

**Benchmark tool.** The overlay is not a trading-cost problem: at one round trip a year the cost
drag is 0.04 % a year at every account size and the break-even gross return is 6.87 % (1 year)
and 6.88 % (3 years) against the 7 % scenario, 7.64 % at 100 000 CZK over 3 years where the
overlay loses the 100 000 CZK exemption (`data/benchmark_runs.txt`, `--grid --round-trips 1`,
default parameters of BENCHMARK.md: TER 0.14 %, half spread 0.02 %, no per-trade FX for app
orders from an EUR balance, FX in and out 0.15 %, tax 15 %, 3-year test, 100 000 CZK exemption).
The `--project` rows for gross 4 % to 6 % (overlay at 1 to 3 points below a 7 % index) and for
buy and hold with a 0.5 or 1.1 point behaviour gap (gross 6.5 % and 5.9 %) are in the same
file: at 50 000 CZK over 10 years the 5.9 % row ends at 88 102 CZK against 96 679 CZK for the
benchmark, and the overlay rows at 73 507 to 88 938 CZK. A user with an ETF-investor-sized gap
(1.1 points) and an overlay costing 1 point would be roughly even; at 2 to 3 points the overlay
is clearly worse.

**Counter-arguments and limitations.**
- The behaviour-gap literature is mostly US and older investors (median 60 years in #8);
  younger, app-based European ETF investors may trade more (#2, #5). The user leans towards
  intraday "for the dynamics" (DECISIONS.md, 2026-12-09), a sign of higher-than-average
  trading appetite, which argues for a larger personal gap.
- Averages hide the tail: the decision is about one person, for whom the outcome is either 0 or
  several points a year. Self-knowledge matters more than the base rate.
- The 2020 crash recovered within months; a 2000-2003 or 2008-2009 style bear (the only cases
  where my backtest triggers) tests patience far more. Most trading data come from 2020.
- My backtest has only two qualifying bear markets, ignores tax (a panic sale of lots held
  under 3 years above 100 000 CZK would be taxed, making selling worse) and uses month-end data.
- Morningstar is an industry source and its gap mixes measurement effects (#3, #4).

**Deviations from the pre-registration.** The prior was largely confirmed: modest gap for index
funds, inertia in automatic set-ups, no evidence that timing rules reduce the investor's own
gap, and trend products with larger gaps. Two points were not anticipated: (a) the index *ETF*
gap (1.1 points) is as large as the all-fund gap, larger than the 0 to 1 point expected for
index products; (b) panic selling with a disciplined re-entry was not harmful on this index in
2000 to 2009, so the harmful behaviour is failure to re-enter, which shifts the useful safeguard
from an exit rule to a re-entry rule. The planned searches for Madrian and Shea and for managed
volatility fund flows were not run; the target-date and robo evidence covered the same point.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 timing costs 0.10 % a year | [4] raw abstract text re-read | Matches word for word ("costs them only 0.10% per year"); abstract only, confidence kept at medium with #4 | none |
| #11 systematic trend −0.4 % vs 2.2 % | [3] raw text re-grepped | Matches; period "10 years ended Oct. 31, 2025" | none |
| #7 2.1 % vs 16.6 % | [8] EconPapers abstract re-read | Matches; working paper, abstract only, low | none |
| #10 9.0 %, 30.9 %, 58.5 % | [11] accepted manuscript text | Matches (section 5 and introduction) | none |

Extra counter-evidence search: "robo-advisor clients COVID crash panic selling less" found Liu,
Yang and Wen (POM 2023), the strongest evidence *for* rule-based de-risking (#14). It does not
change the conclusion (one crash, one platform, crash-window losses, not long-run returns), but
it is now in Key findings and the Analysis. Confidence caps checked against PROTOCOL 4.3: no
row above its cap; #3 and #4 are medium only together; #9 is vendor data on its own clients,
capped low as an empirical claim.

## Implications for EvilTrade

- **D1 / U-9.** The "it stops me from selling in a crash" argument is real but small for a
  typical index investor (about 0.1 to 0.5 points a year) and below the overlay's 1 to 3 points.
  It does not by itself rescue the full overlay. It is the user's self-assessment that decides:
  if the user believes they would sell after a deep fall and wait for the old price, the
  overlay's pre-committed re-entry has real value; otherwise plain buy and hold with AutoInvest
  (or a static mix, run 20261213T0300, unreviewed) is cheaper.
- **D6 / bot design.** The cheapest behavioural safeguards are automation (AutoInvest monthly
  contribution), few decisions, and a pre-committed **re-entry rule**: a "panic guard" in which
  the bot, when it sees a manual sale, fixes a re-entry date or signal in advance and reminds the
  user. Its expected cost is near zero, since it only acts if the user sells anyway (needs a
  test, Inbox below). If an overlay is kept, its rules must be fixed in writing with a minimum
  holding period of the rule itself (for example "no rule change for 10 years"), because rule
  abandonment is the documented failure of trend-fund investors (#11).
- **Benchmark comparison.** No change to BENCHMARK.md parameters; the behaviour gap is not part
  of the benchmark (the benchmark assumes perfect holding), which favours the benchmark only if
  the user really holds.
- **Questions for the user.** Supplement to U-9: "If your investment fell by 35 % to 50 % over a
  year (as in 2008), how likely is it that you would sell and wait until things look safer:
  unlikely, possible, likely? Did you sell anything in March 2020 or in 2022?" The answer
  decides whether the behaviour argument for the overlay applies to you.

## Open questions
- 2026-12-13 | 20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking | Risk management | D1, D6 | P2 | Does a pre-committed re-entry rule ("panic guard": after any manual sale the bot fixes re-entry after N months or on the 10-month SMA signal) remove most of the cost of a panic sale at near-zero expected cost, tested on longer data (US index from 1926, MSCI World from 1970) and after Czech tax?
- 2026-12-13 | 20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking | Risk management | D1 | P3 | Is there regulator or peer-reviewed data on how European retail ETF savings-plan investors (for example German Sparplan users, ESMA or BaFin data) behaved in the 2020 and 2022 declines, closer to this user than US 401(k) evidence?

## Sources
1. Morningstar (J. Ptak), "Are you one of the investors that left money on the table?" (Mind the Gap 2026), 14 Aug 2026, https://www.morningstar.com.au/insights/funds/KUFWIAUIQRE5PL4PJUSO6DAP3E/are-you-one-investors-that-left-money-table, accessed 2026-12-13, full text.
2. Morningstar, "Why Investors Missed Out on 15% of Total Fund Returns" (Mind the Gap 2024), 15 Aug 2024, https://www.morningstar.com/personal-finance/fund-investors-who-kept-it-simple-captured-more-return, accessed 2026-12-13, full text.
3. Morningstar (J. Ptak), "Oddball Funds Gave Investors Fits", 24 Nov 2025, https://www.morningstar.com/funds/oddball-funds-gave-investors-fits, accessed 2026-12-13, full text.
4. Fulkerson, Jordan, Riley, Yan, "Bad Timing Does Not Cost Investors 15% of Their Funds’ Returns", Financial Analysts Journal 82(3), 12 May 2026, https://rpc.cfainstitute.org/research/financial-analysts-journal/2026/bad-timing-does-not-cost-investors-funds-returns (doi 10.1080/0015198X.2026.2657253), accessed 2026-12-13, abstract only.
5. Hayley, "Hindsight Effects in Dollar-Weighted Returns", Journal of Financial and Quantitative Analysis 49(1), 2014, 249-269, accepted version at https://openaccess.city.ac.uk/id/eprint/6226/ (doi 10.1017/s0022109014000155), accessed 2026-12-13, full text (accepted manuscript).
6. Bhattacharya, Loos, Meyer, Hackethal, "Abusing ETFs", Review of Finance 21(3), 2017, 1217-1250, https://econpapers.repec.org/RePEc:oup:revfin:v:21:y:2017:i:3:p:1217-1250. (doi 10.1093/rof/rfw041), accessed 2026-12-13, abstract only.
7. HKUST Business School, "Poor Timing and A Heavy Hand Undermine Benefits of ETFs", Aug 2018, https://bm.hkust.edu.hk/bizinsight/2018/08/poor-timing-and-heavy-hand-undermine-benefits-etfs, accessed 2026-12-13, official page (secondary summary of 6).
8. Blanchett, Finke, Reuter, "Portfolio Delegation and 401(k) Plan Participant Responses to COVID-19", NBER WP 27438, June 2020, https://econpapers.repec.org/RePEc:nbr:nberwo:27438, accessed 2026-12-13, abstract only.
9. Giglio, Maggiori, Stroebel, Utkus, "The joint dynamics of investor beliefs and trading during the COVID-19 crash", PNAS 118(4), 2021, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7848746/, accessed 2026-12-13, full text.
10. Vanguard, press release on "How America Invests", 3 Dec 2020, https://corporate.vanguard.com/content/corporatesite/us/en/corp/who-we-are/pressroom/How-America-Invests-20-12-3-20.html, accessed 2026-12-13, official page.
11. Elkind, Kaminski, Lo, Siah, Wong, "When Do Investors Freak Out? Machine Learning Predictions of Panic Selling", Journal of Financial Data Science 4(1), 2022, 11-39, https://dspace.mit.edu/handle/1721.1/141712, accessed 2026-12-13, full text (accepted manuscript).
12. Yamaguchi, Mitchell, Mottola, Utkus, "Winners and Losers: 401(k) Trading and Portfolio Performance", Pension Research Council WP 2006-26, https://pensionresearchcouncil.wharton.upenn.edu/wp-content/uploads/2015/09/401kPerformance11-22-06.pdf, accessed 2026-12-13, full text.
13. D'Acunto, Prabhala, Rossi, "The Promises and Pitfalls of Robo-advising", CESifo WP 6907, Feb 2018 (RFS 32(5), 2019), https://www.cesifo.org/DocDL/cesifo1_wp6907.pdf, accessed 2026-12-13, full text (working paper).
14. University of Minnesota Carlson School of Management, "Robo-advisors Outperform Human Investors Amid Market Crash" (on Liu, Yang, Wen, Production and Operations Management 2023, doi 10.1111/poms.14029), https://carlsonschool.umn.edu/news/robo-advisors-outperform-human-investors-amid-market-crash, accessed 2026-12-13, official page (secondary for the paper).
15. Own calculation, `data/panic_vs_overlay.py` and `data/panic_vs_overlay.txt` (MSCI ACWI net, ECB CZK/EUR, Eurostat CZ 1M rate, fetched with run 20261212T1500's `fetch_data.sh` on 2026-12-13); `data/benchmark_runs.txt` (tools/benchmark.py).

Earlier runs used: 20261212T1500 (reviewed), 20261213T0300 (unreviewed), 20261211T0300 (reviewed).

Leads not accessed: Morningstar "Mind the Gap US 2025" report page (HTTP 202 empty); Bhattacharya et al. full text (OUP 403); Blanchett, Finke, Reuter full text (NBER 403); Liu, Yang, Wen full text (experts.umn.edu 403); Hsu, Myers, Whitby, "Timing Poorly", JPM 2016 (not opened); Dichev, AER 2007 and Keswani and Stolin, FRL 2008 (paywalled); Vanguard "How America Saves 2021"; AMF study "Retail investor behaviour during the COVID-19 crisis" (only the page print opened).
