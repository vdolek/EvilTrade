# Devil's advocate: does a long-only European small and mid cap momentum book beat VWCE?

- Run: 20261219T0600_DA-Small-Cap-Momentum-Beats-BH
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-170, Q-171   Decisions: D1, D3, D5
- Research question: Does a long-only book of 20 to 40 European small and mid cap momentum names,
  rebalanced monthly or quarterly at IBKR, beat VWCE buy and hold in return at 250 000 to
  1 000 000 CZK after **measured** quoted spreads, commissions, FX and Czech tax (no 100 000 CZK
  exemption)?
- Devil's advocate: yes (target: D1 "no active bot beats buy and hold for this user", the
  negative lean; my job is to make the momentum book win if any credible evidence allows it)
- Length: about 3 200 words of text plus tables (soft limit 3 000); not split because the measured
  costs, the tax drag and the pre-registered test together decide one devil's-advocate verdict.

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The target (D1) **survives**: in the base case the momentum
book does not beat VWCE after measured costs and yearly Czech tax at any standard account size.
Expected numbers: measured round-trip trading cost (full quoted spread plus commission and
exchange fees) for EUR 3 000 to 30 000 orders of about 0.3 % to 0.8 % for index small and mid
caps (SDAX, MDAX, CAC Mid & Small, FTSE 250 class names) and above 1 % for non-index small caps;
a 20 to 40 name book with a hold or buffer rule turning over about 150 % to 300 % one way a year;
total implementation drag (cost plus tax relative to a 3-year-exempt VWCE) about 2.5 to 4 points
a year; break-even gross return about 9 % to 11 % against 7 % for VWCE; base-case gross return
of the book about 8 % to 9 % (the paper excess of run 20261218T1800 with haircuts for
publication decay, crash risk and tracking a 30-name sample). Expected verdict: target survives,
perhaps "weakened" if measured spreads in mid caps prove much smaller than the 0.25 % half-spread
assumed yesterday.

**Why this prior.** (1) Run 20261218T1800 (reviewed): paper hold-out +3.73 points a year
(t = 1.77), 2017 to 2026 +1.87 (t = 0.66), DSR 0.36, break-even 9.6 % to 11.1 % gross with an
assumed 0.25 % half-spread. (2) Novy-Marx and Velikov (2016) and Frazzini, Israel and Moskowitz
(2012), cited there: momentum costs eat about half its gross long-short spread; impact is higher
in small caps. (3) Run 20261215T0600 (reviewed): the only live momentum product above the index
(a momentum factor ETF) has t = 0.57. (4) Momentum crashes (Daniel and Moskowitz) make the left
tail worse than the index's, which matters under the user's 20 % stop.

**What would refute or change it.** The target **falls** (D1 flips to "a candidate exists") only
if the **base case** beats VWCE at the recommended account size: base gross return above the
break-even computed with measured costs, at 3 and 10 years in `benchmark.py --project`, and the
evidence for the base return includes post-publication or out-of-sample results for European (or
international) small-cap momentum net of costs from a source other than this project's own
test. "Survives, weakened" if only the optimistic case wins or if measured costs cut the
break-even below about 9 %. Specific evidence that would move me: (a) exchange or regulator
statistics showing round-trip costs for EUR 10 000 orders in European small and mid caps below
about 0.3 %; (b) peer-reviewed evidence that a long-only, low-turnover (buffered, quarterly)
momentum portfolio keeps most of the premium with turnover below about 100 % a year; (c) a live
European (small-cap) momentum UCITS ETF that beat MSCI World / FTSE All-World after fees over 5
to 10 years.

**Own calculation, fixed now (PROTOCOL 4.7).**
- Costs: a cost table per size band (large, mid, small) from measured sources, then
  `tools/benchmark.py --grid` and `--project` with `--active-small-sales-exemption 0`, accounts
  250 000 / 500 000 / 1 000 000 CZK, round trips per year from the turnover evidence (not tuned),
  `--fee-pct` and `--fee-fixed` from the IBKR Ireland price list, `--trade-fx-pct` 0 (EUR account
  balance; one conversion as deposit cost), stamp duty for UK names where relevant.
- Secondary own trial (descriptive, logged in `trials.md` before running): from Ken French's
  `Europe_25_Portfolios_ME_Prior_12_2` (if available), the **winner quintile in size quintiles 2
  and 3** (more liquid small and mid caps than the bottom size group), equal mix, value-weighted,
  monthly reformation, gross, against the Developed market (VWCE proxy). Same split as run
  20261218T1800: in-sample 1990-11 to 2009-12, hold-out 2010-01 to the latest month. No tuning.
  Purpose: check whether the paper excess survives in the more tradable size band where measured
  costs are lower. If the file is unavailable, the trial is not run and logged as such.
- Success criterion: as in "What would refute or change it".

**Search plan.**
- Costs (Q-171): Deutsche Börse Xetra Liquidity Measure (XLM) for shares (SDAX, MDAX, other
  Prime/General Standard names); Euronext market quality or spread statistics; LSE / FTSE 250 and
  AIM spread statistics; ESMA market-quality or MiFID II transparency statistics; academic papers
  measuring European small-cap bid-ask spreads (e.g. effective spreads by size decile).
- IBKR Ireland commission page for Germany, France, Netherlands, Italy, UK, Nordics (official).
- Momentum evidence: Rouwenhorst (1998, JF) international momentum; Asness, Moskowitz and Pedersen
  (2013, JF) value and momentum everywhere; Fama and French (2012); Jacobs and Müller (2020);
  Daniel and Moskowitz (2016, JFE) momentum crashes; Novy-Marx and Velikov (2016) buy/hold spread;
  Frazzini, Israel and Moskowitz (2018) "Trading costs"; work on momentum turnover reduction
  (holding-period, banding); long-only momentum and small caps (Israel and Moskowitz 2013 "The
  role of shorting, firm size and time on market anomalies").
- Live record: iShares Edge MSCI Europe Momentum Factor UCITS ETF and any European small-cap
  momentum UCITS product; MSCI Europe Momentum index factsheet versus MSCI Europe / World.
- **Opposite answer (for the target, i.e. evidence that the book wins):** "European momentum
  small caps net of transaction costs profitable", "momentum long-only after trading costs
  Europe", "low turnover momentum strategy retains premium". **Against the book:** "momentum
  crash Europe 2009", "momentum decline after publication Europe", "small cap momentum trading
  costs exceed returns".

## TL;DR

The target (D1, "no active bot beats buy and hold for this user") **survives, weakened**. Measured
spreads are much lower than the 0.25 % half-spread assumed yesterday for the liquid part of the
universe (about 9 bps full spread and 7 bps impact for a EUR 10 000 order in STOXX 600 small caps;
4.9 to 18.5 bps for EU stocks above EUR 500 m), so trading costs are no longer the main obstacle;
taxes are (yearly 15 % on gains, about 1.05 points a year of drag on their own, plus UK and French
transaction taxes on buys). In a pre-registered test on the tradable size band (French Europe size
quintiles 2 and 3, winners), the paper excess over the Developed market was +2.96 points a year
gross in 2010 to 2026 (t = 1.29, DSR 0.21) but only +0.87 since 2017 and +0.26 since 2020. Against
a base-case break-even of 9.8 % gross (7 % benchmark, 1 000 000 CZK, 3 round trips) and 8.7 % with
the most favourable costs, the base gross return of about 8.5 % does not win; only the unhaircut
2010 to 2026 paper result does, and only with optimistic costs.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Own test M1 (pre-registered): equal mix of the winner quintile in French Europe size quintiles 2 and 3 (average firm size USD 1 811 m and 4 612 m in 2026-10), value-weighted, reformed monthly, gross. Hold-out 2010-01 to 2026-10: 14.12 % a year vs Developed market 10.79 %; difference +2.96 points a year (log), t = 1.29, tracking error 9.4 %, ahead in 113 of 143 five-year and 83 of 83 ten-year windows. In-sample 1990-11 to 2009-12: +8.99 points, t = 3.09. | [S1], data/m1_test.txt | hold-out and in-sample blocks | own | low |
| 2 | The excess shrinks over time: 2010 to 2016 +5.89, 2017 to 2026 +0.87 (t = 0.28, 32 of 59 five-year windows), 2020 to 2026 +0.26 points a year; size quintile 3 alone +0.29 since 2017 and −1.20 since 2020. Calendar years 2023 and 2024 trailed by 12.8 and 12.7 points. | [S1], data/m1_test.txt | sub-period blocks; calendar table | own | low |
| 3 | M1 hold-out deflated Sharpe ratio 0.21 (active IR 0.40 a year, 53 registered trials, variance proxy 0.0055); maximum drawdown −35.4 % vs −25.5 %; a 20 % drawdown from peak was hit 4 times in 2010 to 2026 (Developed market 3). | [S1], data/m1_dsr.txt, data/m1_dd20.txt | outputs | own | low |
| 4 | STOXX 600 small caps (average cap about EUR 3.85 bn), 2018: quoted spread 9.43 bps (control group; 12.95 bps where the MiFID II tick rose); virtual price impact of a EUR 10 000 market order 6.69 bps (8.52). Mid caps 7.34 bps and 4.57 bps. | [S2] | Table 6, Table 1 | working-paper | low |
| 5 | EU stocks above EUR 500 m: bid-ask spreads about 4.9 to 18.5 bps in H1 2019 (14.4 to 46.6 in H1 2009); below EUR 500 m: 84.2 to 138.9 bps (150.8 to 290.0). | [S3] | Appendix 9, p. 336, fn 640 | secondary | medium (with #4) |
| 6 | IBKR Ireland (Tiered, up to EUR 50 m a month): 0.05 % of trade value, minimum EUR 1.25, maximum EUR 29 per order, exchange and clearing fees extra. | [S4] | Germany / Austria tables | primary | high |
| 7 | Purchases pay transaction taxes: UK shares 0.5 % (SDRT); French companies above EUR 1 bn market cap 0.4 % since 1 April 2025. | [S5], [S6] | Overview; article text | primary ([S5]); secondary ([S6]) | high (UK); medium (France) |
| 8 | Momentum with a 10 %/20 % buy/hold spread turns over 18.8 % a month (vs 34.5 % for plain monthly momentum) and keeps most of the gross return (1.20 % vs 1.33 % a month, long-short, US). | [S7] | Table 6 Panel A; Table 3 | peer-reviewed | medium |
| 9 | The only live European momentum UCITS ETF (IEFM, large and mid caps, TER 0.25 %) earned 9.77 % a year in EUR over the 5 years to 30 Nov 2026; VWCE earned 9.99 % a year in USD, about 10.9 % in EUR with ECB reference rates (1.1363 → 1.0894). | [S8], [S9], [S10] | factsheet tables; ECB series | primary (inputs); own (conversion) | high (inputs) / low (comparison) |
| 10 | Long positions provide about half of momentum profits, and momentum profits show no reliable relation with firm size. | [S11] | abstract | abstract | medium |
| 11 | With measured-cost inputs, a 25-name book taxed yearly (no exemption) needs, at a 7 % benchmark over 3 years: 9.77 % gross (base: 3 round trips, 0.10 % half-spread, 0.186 % fee per side incl. transaction taxes) or 8.67 % (optimistic: 2 round trips, 0.07 %, no FTT countries) at 1 000 000 CZK; 10.21 % / 8.97 % at 500 000; 11.11 % / 9.57 % at 250 000. With zero trading costs the tax alone needs 8.05 %. | `tools/benchmark.py`, data/cost_scenarios.txt, data/cost_table.md | 7 % scenario, 3 years | own (on primary inputs) | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the devil's advocate tried

The goal was to make the momentum book win with the best credible inputs. Three things went in its
favour. (1) **Costs are lower than assumed.** Run 20261218T1800 used a 0.25 % half-spread. The
measured numbers say that a EUR 1 000 to 2 000 order in a European stock above EUR 1 bn costs
about 0.05 % to 0.10 % per side in spread and impact [#4, #5]; only stocks below EUR 500 m cost
0.4 % to 0.7 % per side [#5]. A book restricted to the size band of M1 (USD 1.8 bn and 4.6 bn
average firm size [#1]) lives mostly in the cheap band. (2) **Turnover can be cut.** A buy/hold
spread keeps most of momentum's gross return at a little over half the turnover [#8], which means
about 2 to 3 round trips of the whole book a year rather than 4. (3) **Momentum is not a pure small-
cap or short-side effect:** about half of its profit comes from the long side and it does not
weaken with size [#10], so a long-only book in liquid mid caps is a fair implementation.

### Why it still does not beat VWCE for this user

- **Tax is now the main obstacle.** VWCE held 3 years is tax-exempt; a book that turns over every
  year is taxed at 15 % each year (U-14: no 100 000 CZK exemption). With zero trading costs the
  book already needs 8.05 % gross against 7 % [#11]. That is about 1.05 points a year that no cost
  saving can recover.
- **Transaction taxes on buys.** UK (0.5 %) and French (0.4 %, companies above EUR 1 bn) shares
  are a large part of a European mid-cap universe [#7]. At 2 to 3 round trips they cost about
  0.4 to 0.6 points a year unless the universe excludes them, which removes perhaps a third of the
  candidates (assumed weights, `data/cost_table.md`).
- **The minimum commission punishes small accounts.** With 25 names, an order is about EUR 408 at
  250 000 CZK, so EUR 1.25 is 0.31 % per side [#6]; the break-even rises to 11.1 % gross at that
  size. 1 000 000 CZK is the only size where the book is plausible.
- **The edge is decaying in the tradable band.** M1 earned +2.96 points a year in 2010 to 2026,
  but +5.89 in 2010 to 2016 and +0.87 since 2017 [#1, #2]. The same split appears in yesterday's
  V4 (+1.87 since 2017). The pattern is the opposite of Jacobs and Müller's finding that anomalies
  did not decay outside the US (reviewed run 20261218T1800, #8), so either the last decade is bad
  luck or European momentum is becoming crowded; the data cannot tell which (DSR 0.21 [#3]).
- **No live product confirms the paper excess.** The European momentum ETF trailed VWCE by about
  1.1 points a year in EUR over 5 years [#9] (large caps, not small caps; a weak check, but the
  only live record in this region).

### Verdict against the pre-registered criterion

The pre-registration said the target falls only if the **base case** beats VWCE. Base gross
return: about **8.5 %** in the 7 % scenario (the 2010 to 2026 excess of +3.0 points halved for the
post-2017 decay, tracking a 25-name sample and a buy/hold rule that gives up some gross return
[#8]). Base break-even at 1 000 000 CZK: **9.77 %**. The base case loses (10-year result 1 746 519
against 1 933 582 CZK). It said "survives, weakened" if only the optimistic case wins or if measured
costs cut the break-even below about 9 %. Both happened: optimistic costs give a break-even of
8.67 %, and the optimistic gross return (10 %, the unhaircut hold-out) beats buy and hold with
either cost set. **The target survives, weakened.** No independent post-publication, net-of-cost
evidence for a long-only European small or mid cap momentum book was found (search log #11, #23);
the leads (Schmidt et al. 2015 on mid-size momentum after costs; a German winners-only study) could
not be opened.

### Strategy evidence checklist (PROTOCOL 4.4)

1. **Sample:** Developed Europe (16 countries), size quintiles 2 and 3 winners, monthly USD,
   1990-11 to 2026-10 (French, 202610 database); measured spreads 2018 (STOXX 600) and H1 2019 (EU).
2. **Out-of-sample:** yes, pre-registered hold-out 2010-01 to 2026-10, no tuning; same split as
   run 20261218T1800.
3. **Costs:** paper returns gross; costs from measured spreads [#4, #5], the IBKR price list
   [#6] and transaction taxes [#7], turnover from [#8]; `data/cost_table.md`.
4. **Post-publication:** the hold-out starts 17 years after Jegadeesh and Titman and 12 after
   Rouwenhorst's international evidence; excess +2.96, but +0.87 after 2017.
5. **Independent replication:** V4 (run 20261218T1800, different breakpoints) agrees on sign and
   decay; no live small-cap momentum product; the large-cap momentum ETF trailed VWCE [#9].
6. **Multiple testing:** M1 registered in `trials.md` before the run; DSR 0.21 with 53 trials.
7. **EU retail access:** single shares at IBKR Ireland, no KID needed, no leverage or shorting.
8. **Account sizes:** plausible only at 1 000 000 CZK (break-even 9.8 %, 8.7 % optimistic);
   500 000 CZK needs 10.2 %; 250 000 CZK 11.1 %.
9. **Net against the benchmark:** base case behind (#11, `data/grid_base_1m.txt`: break-even
   1.57 % / 6.24 % / 9.77 % / 13.29 % gross at benchmark 0 / 4 / 7 / 10 % over 3 years; 10.29 % at
   7 % with 20 % volatility; edge needed 326 bps per round trip against a cost of about 57 bps).
10. **Return over time** (`data/projection.txt`, volatility 19 %, 7 % benchmark; gross 7.0 / 8.5 /
    10.0 % = no excess as the DSR allows / halved hold-out excess / full hold-out excess):
    after 10 years 1 000 000 CZK becomes **1 547 040 / 1 746 519 / 1 968 856 CZK** against
    1 933 582 (base costs; share of paths ahead 22 % / 31 % / 41 %), or 1 690 090 / 1 905 990 /
    2 146 402 with optimistic costs; 500 000 CZK becomes 746 032 / 842 595 / 950 265 against
    966 791; 250 000 CZK 346 497 / 391 696 / 442 135 against 483 396. After 3 years at
    1 000 000 CZK: 1 137 464 / 1 179 612 / 1 222 789 against 1 216 005.

### Risk under the user's rules

Momentum adds left-tail risk: M1 fell 54.7 % in the in-sample period and 35.4 % in the hold-out,
against 25.5 % for the Developed market, and hit a 20 % drawdown four times since 2010 [#3]. Under
the user's 20 % stop with one restart (U-23), the book would have stopped at least as often as the
index; a relative kill rule (run 20261219T0300, unreviewed) has little power at a 9 to 10 %
tracking error, so it would not stop a decaying edge in time either.

### Counter-arguments and limitations

- **For the book:** costs in the liquid band are now small; the paper excess was positive in every
  10-year window of the hold-out [#1]; a European rebound (2025: +18.5 points) can repeat. A book
  that excludes UK, French, Spanish, Italian and Irish names avoids transaction taxes, but the
  resulting universe (Germany, Netherlands, Nordics, Switzerland) is not what French's portfolios
  measure, so its paper return is unknown.
- **Against the conclusion's precision:** spreads are from 2018 and 2019 and from a working paper
  and a consultancy study; IBKR fills may differ (Q-015). The FTT weights are assumptions. The
  French size breakpoints for the 5x5 sorts were not confirmed (description page not found); firm
  sizes come from the file itself. VWCE is proxied by the French Developed market (no emerging
  markets).
- **Deviations from the pre-registration:** none in the test design. The expected round-trip cost
  (0.3 % to 0.8 %) was too high: measured inputs give about 0.25 % to 0.6 % including taxes on buys
  (0.14 % to 0.17 % without them); the expected break-even of 9 % to 11 % held (8.7 % to 11.1 %).
  The prior was confirmed for the verdict, but the weakening (optimistic break-even below 9 %) was
  the case named in advance.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #4 STOXX 600 small-cap spread and EUR 10k impact | arXiv 2003.10353v2 re-downloaded, pdftotext | "8.77 9.43" and "6.34 6.69" lines identical to the archive | none |
| #5 Oxera spreads by cap band | Oxera PDF re-downloaded | "4.9−18.5bp" and "84.2−138.9bp" sentences identical | none |
| #8 Momentum turnover with buy/hold spread | Novy-Marx and Velikov PDF re-downloaded | Table 6 row "1.20 0.13 18.8 0.35 0.85" and Table 3 "34.5" identical | none |

Extra counter-evidence search (search log #23) for a post-2010, net-of-cost, long-only European
small/mid momentum result: none accessible; conclusion unchanged. Confidence caps: own rows low;
[S2] single working paper low; [S3] secondary medium (with #4); [S7] peer-reviewed alone medium;
[S11] abstract medium; [S4], [S5] primary high; [S6] secondary medium. All within PROTOCOL 4.3.

## Implications for EvilTrade

- **D1:** unchanged, "no active bot beats buy and hold for this user"; the devil's-advocate attack
  in the negative direction leaves it **standing, weakened**: the best remaining candidate beats
  VWCE only if the 2010 to 2026 paper excess persists in full and costs are optimistic. Q-170
  closes "no" (low). For the synthesis (Q-143): name it as the closest miss, with the honest
  reason (yearly tax and a decaying excess, not trading costs).
- **D3:** if the user ever wants a stock-picking bot as a learning project, a monthly European
  mid-cap momentum book with a buy/hold spread, 20 to 30 names, outside FTT countries, at
  1 000 000 CZK is the least bad design (low); expected result about buy and hold minus 1 to 2
  points a year.
- **D5 / Q-171:** measured spreads now exist for the cost model: 0.05 % to 0.10 % per side for EU
  stocks above EUR 1 bn, 0.4 % to 0.7 % below EUR 500 m (H1 2019); replace the 0.25 % assumption
  for single-stock designs in that band, and add transaction taxes on buys.
- Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:

- 2026-12-19 | 20261219T0600_DA-Small-Cap-Momentum-Beats-BH | Backtesting and data | D5, D6 | P3 | Add measured single-stock cost bands (EU > EUR 1 bn: 0.05–0.10 % per side; < EUR 500 m: 0.4–0.7 %, Oxera H1 2019 and Derksen et al. 2018) and buy-side transaction taxes (UK 0.5 %, FR 0.4 %, ES 0.2 %, IT about 0.1 %) to `BENCHMARK.md` / `benchmark.py` as documented options for single-stock strategies.
- 2026-12-19 | 20261219T0600_DA-Small-Cap-Momentum-Beats-BH | Strategies | D1 | P3 | Has European momentum in the mid-cap band decayed since 2017 (crowding) or is the shortfall noise? Open the leads Schmidt et al. (2015, SFI 15-29) and the FMPM winners-only study, and check the French Europe WML factor by size since 2017.

## Sources

S1. Kenneth R. French Data Library, `Europe_25_Portfolios_ME_Prior_12_2`, `Europe_6_Portfolios_ME_Prior_12_2`, `Europe_3_Factors`, `Developed_3_Factors` (CSV, 202610 database), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-19, official page (data; checksums in data/inputs.sha256, raw files not committed).
S2. Derksen, M., Kleijn, B., de Vilder, R. (2020), Effects of MiFID II on stock price formation, arXiv:2003.10353v2, https://arxiv.org/pdf/2003.10353v2, accessed 2026-12-19, full text (working paper).
S3. Oxera Consulting LLP (2020), Primary and secondary equity markets in the EU, final report for the European Commission, November 2020, https://www.oxera.com/wp-content/uploads/2020/11/Oxera-study-Primary-and-Secondary-Markets-in-the-EU-Final-Report-EN-1.pdf, accessed 2026-12-19, full text.
S4. Interactive Brokers Ireland, Commissions: stocks, ETFs and warrants, Europe, https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, accessed 2026-12-19, official page.
S5. GOV.UK, Tax when you buy shares, https://www.gov.uk/tax-buy-shares, accessed 2026-12-19, official page.
S6. Péan, D. (2025), Taxe sur les transactions financières : 0,4% depuis le 1er avril, Legifiscal, 10 June 2025, https://www.legifiscal.fr/actualites-fiscales/4142-taxe-transactions-financieres-04-1er-avril.html, accessed 2026-12-19, full text (professional journal).
S7. Novy-Marx, R., Velikov, M. (2016), A Taxonomy of Anomalies and Their Trading Costs, Review of Financial Studies 29(1), 104–147; author version Aug 2015, https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf, accessed 2026-12-19, full text.
S8. BlackRock, iShares Edge MSCI Europe Momentum Factor UCITS ETF EUR (Acc) fact sheet, November 2026, https://www.ishares.com/gls-download/literature/fact-sheet/iemo-ishares-edge-msci-europe-momentum-factor-ucits-etf-fund-fact-sheet-en-gb.pdf, accessed 2026-12-19, official page.
S9. Vanguard, FTSE All-World UCITS ETF (USD) Accumulating factsheet, 30 November 2026, https://fund-docs.vanguard.com/FTSE_All-World_UCITS_ETF_USD_Accumulating_9679_EU_INT_UK_EN.pdf, accessed 2026-12-19, official page.
S10. European Central Bank, euro reference rate USD, https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A, accessed 2026-12-19, official page (data).
S11. Israel, R., Moskowitz, T.J. (2013), The role of shorting, firm size, and time on market anomalies, Journal of Financial Economics 108(2), 275–301, summary at https://www.aqr.com/Insights/Research/Journal-Article/The-Role-of-Shorting-Firm-Size-and-Time-on-Market-Anomalies, accessed 2026-12-19, abstract only.

Leads not accessed: Schmidt, Schrimpf, von Arx, Wagner, Ziegler (2015), Size and momentum profitability in international stock markets, SFI 15-29 / CEPR DP10804 (SSRN and CEPR 403); Springer FMPM article 10.1007/s11408-017-0288-x (winners-only momentum after costs; login redirect); Daniel and Moskowitz (2016), Momentum crashes, NBER w20439 (403); Frazzini, Israel, Moskowitz (2018), Trading Costs, SSRN 3229719 (403); IBKR KB 4017 third-party fees (HTTP 500); BOFiP list of French companies subject to the FTT (404); Euronext market-quality reports after 2017 (not found).

## Review note (2026-12-19, review 20261219T2100)

All six checked claims confirmed (`m1_test.py` and `cost_scenarios.sh` reproduced identically on
freshly downloaded French data with identical sha256; Derksen et al. Table 6, Novy-Marx and Velikov
Table 6 Panel A and the Israel–Moskowitz abstract re-opened). The hold-out DSR of 0.21 in row 3
uses the variance proxy of four sibling variants; under the single convention adopted from run
20261219T1200 (active Sharpe ratio, empirical cross-trial variance, 7 families) M1's DSR is 0.49
(0.15 with N = 47). The verdict does not change.
