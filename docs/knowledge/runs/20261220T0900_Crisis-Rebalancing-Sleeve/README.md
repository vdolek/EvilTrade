# Crisis-rebalancing sleeve: does "buy when others must sell" beat buy and hold?

- Run: 20261220T0900_Crisis-Rebalancing-Sleeve
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-157   Decisions: D1 (passive part), D6, U-11
- Research question: Does a pre-registered "buy when others must sell" rule (a cash or bond sleeve deployed into the index after drawdowns of 20 % / 30 %, rebuilt afterwards) beat 100 % buy and hold in return after costs and Czech tax over long samples, net of the sleeve's lower return?
- Devil's advocate: no
- Length: about 3 000 words of text without the pre-registration and Sources, near the soft limit; three samples, a DCA form and the tax path answer one pre-registered criterion, so the topic was not split.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** No. A cash sleeve deployed after 20 % / 30 % index drawdowns
  **trails 100 % buy and hold in return** in every long sample, by roughly 0.3 to 1.5 points a
  year for a 20 % sleeve (about half that for 10 %), because the sleeve earns cash for the long
  stretches between crises (equity premium about 5 to 7 points a year in US data, so the
  expected drag is about sleeve share x equity premium x share of time un-deployed), while the
  gain from buying lower is concentrated in a few episodes. It should **beat a static 80/20
  mix with yearly rebalancing** in most samples (it holds more equity on average after a crash
  and buys at lower prices), and the gap to buy and hold should be smallest in samples with
  deep, V-shaped crashes (US 1929-1932, 2008-2009) and largest in calm, rising samples
  (2010-2026 hold-out). In monthly DCA form (the user's actual practice: part of each
  contribution parked until a fall) it should also trail plain DCA. Czech tax: deployment is a
  purchase (no tax); the rebuild sells, but with FIFO the oldest lots go first, so the 3-year
  test mostly holds; interest on the CZK cash sleeve is taxed at 15 % yearly, which adds a small
  extra drag.
- **Why this prior:** reviewed runs found that every rule that holds cash part of the time
  trails buy and hold in return (trend overlay 1 to 3 points a year in CZK, 20261212T1500; static
  mix and partial overlay, 20261213T0300 and 20261214T0900; the 20 % stop with restart,
  20261217T0300); Vanguard and academic work on lump sum versus dollar-cost averaging find that
  keeping money out of the market loses about two thirds of the time; rebalancing-premium
  literature (e.g. Hallerbach; Dichtl, Drobetz and Wambach) says rebalancing gains are small
  and come from volatility harvesting between assets of similar return, not between equity and
  cash; the user would not sell in a crash and would rather buy more (U-11), so the rule is the
  formalised version of his habit, which is why it gets a run.
- **What would refute or change it:** the primary rule S20 (below) ending with a higher
  terminal wealth than buy and hold over the full US sample 1926-2026 **and** a median 10-year
  ratio to buy and hold above 1.00 in at least 2 of the 3 samples **and** a higher after-tax
  result than buy and hold on the CZK sample; or a peer-reviewed study that finds drawdown-
  triggered cash deployment beating full investment out of sample. Weaker change: if S20 trails
  buy and hold by less than 0.2 points a year with a clearly smaller maximum drawdown, it is a
  cheap risk tool worth reporting to the user (not a success under his criterion).
- **Own backtest (PROTOCOL 4.7), fixed before running:**
  - Data (free, not committed; download script + sha256, as run 20261220T0600): (1) US total
    market and T-bill, Kenneth French daily factors, compounded to month-end, 1926-07 to latest;
    (2) Developed markets, French Developed 3 factors, monthly USD, 1990-07 to latest, cash =
    US T-bill; (3) MSCI ACWI net in CZK, month-end, 2001-01 to latest, cash = CNB two-week repo
    rate (an optimistic proxy for CZK broker cash). In-sample / hold-out split reported for US:
    1926-07 to 2009-12 / 2010-01 to latest (same split as earlier runs). No parameter is tuned;
    all variants below are fixed now.
  - Signal: drawdown of the **index** month-end close from its running month-end peak, known at
    the month-end close; trades at that close (monthly data, same convention as earlier runs).
  - **S20 (primary):** start 80 % index / 20 % cash. When the drawdown first reaches 20 %, move
    half of the sleeve's then-current cash into the index; when it reaches 30 %, move the rest.
    Rebuild: at the first month-end when the index closes at or above its previous peak (new
    high) after any deployment, rebalance to 80/20 of total wealth (selling index). No other
    trading (the sleeve's share drifts between crises).
  - **S10:** the same with a 10 % sleeve.
  - **S20-Y:** S20 plus a yearly rebalance to 80/20 every January month-end when no deployment
    is outstanding (keeps the sleeve at a constant share).
  - **M80 (control):** static 80/20 with a yearly January rebalance, no triggers.
  - **BH:** 100 % index.
  - **DCA variants** (secondary, US and CZK samples): a contribution of 1 unit every month-end;
    DCA-BH invests it at once; DCA-S20 sends 80 % to the index and 20 % to the cash sleeve, the
    sleeve (all accumulated cash) is deployed half at a 20 % and the rest at a 30 % drawdown, and
    after a new high contributions resume the 80/20 split (no selling). Compared on terminal
    wealth over 10-year windows.
  - Costs: 10 bps per unit traded (index side), as earlier runs; cash earns the cash rate with no
    spread. CZK sample after Czech tax: 15 % on realised index gains with FIFO lots and the
    3-year test (tools `cz_tax.LotBook`), no 100 000 CZK exemption (U-14), and 15 % yearly on
    cash interest; liquidation at the end.
  - Metrics: CAGR and difference to BH over each full sample and the US hold-out; maximum
    drawdown; terminal-wealth ratio to BH over all rolling 10-year windows (start every month):
    median, 10th and 90th percentile, share > 1; same against M80; number of deployments.
  - **Success criterion (stated before results):** as in "What would refute" above. All five
    rules and the DCA pair are logged in `trials.md` as one family before the results are read.
  - `tools/benchmark.py`: grid, break-even and `--project` for the resulting gross return range
    (position fraction and round trips from the simulation).
- **Search plan:** peer-reviewed and working-paper literature on (a) rebalancing premia and
  contrarian / drawdown-triggered rebalancing (Hallerbach 2014 "Disentangling rebalancing
  return"; Dichtl, Drobetz and Wambach 2016; Granger, Greenig, Harvey, Rattray and Zou "Rebalancing
  risk"); (b) "buy the dip" and cash-on-the-sidelines tests (AQR or academic "buy the dip"
  studies; Estrada); (c) lump sum versus dollar-cost averaging (Constantinides 1979; Vanguard
  2012 / 2023; peer-reviewed replications); (d) the equity premium as the opportunity cost
  (Dimson, Marsh and Staunton yearbook). Terms: "buy the dip" strategy backtest, "drawdown
  rebalancing", "dry powder" cash equity, "contrarian rebalancing" threshold, "dollar cost
  averaging" lump sum. **Search for the opposite answer:** "buy the dip outperforms buy and
  hold", "crash rebalancing" / "rebalancing after market declines" outperformance, "value
  averaging outperforms", "cash reserve deploy after crash beats fully invested". Primary data:
  Kenneth French library, MSCI index levels, CNB repo history; Czech tax text (ZDP § 4(1)(w),
  § 8) only as already reviewed in earlier runs.

## TL;DR

No. A cash sleeve deployed into the index after 20 % / 30 % drawdowns ("buy when others must sell")
**trailed 100 % buy and hold in return in every sample**: the primary rule S20 (80/20, half the
sleeve at a 20 % drawdown, the rest at 30 %, back to 80/20 at the next high) lost 0.68 points a year
on US equities 1926–2026, 0.44 on developed markets 1990–2026, 0.19 on MSCI ACWI in CZK 2001–2026
and 1.69 in the US 2010–2026 hold-out, and ended a median 10-year window at 0.91 / 0.96 / 0.91 of
buy and hold (own, low; #8). It did **no better than a plain static 90/10 mix** with the same average
equity share, so the crisis trigger itself adds about nothing; its only edge is over a static 80/20
mix (#9, #12). Published evidence agrees: 196 dip-buying rules on the S&P 500 underperform passive
equities (AQR), a bond "war chest" deployed after dips earns less than buy and hold (Estrada), and
holding cash to invest later loses about two thirds of the time (Vanguard) (#1, #2, #4; medium). In
monthly-contribution form the sleeve ties at best (developed: median 1.001) and trails in the US
and CZK samples. The user's habit of buying more in a fall (U-11) is best expressed by **investing
every contribution at once and never selling**, not by parking cash for a crash.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Across 196 dip-buying rules on the S&P 500 (1965–2025) the average Sharpe ratio was 0.04 below passive equities, over 60 % underperformed; since 1989 the gap was −0.27; only 16 of 196 had a significant alpha. | [1] | pp. 4–7, Exhibits 3–4 | working-paper (industry study) | medium (with #2, #4: several consistent studies) |
| 2 | A stock portfolio with a bond "war chest" deployed after dips (US, 1871–2025) earned 9.2 % against 9.4 % a year for buy and hold, with lower volatility and a slightly smaller drawdown, and no better risk-adjusted return; Estrada's review cites Felix and Warwick (2021): dip-buying trails lump-sum investing by a large margin over 10-year periods in six developed markets. | [2] | Abstract; Sections 2, 3.4 | working-paper | medium (with #1, #4) |
| 3 | Counter-evidence: after S&P 500 drawdowns of 20 % or more (1940–2025) the average next-12-month return was 17.3 % against 12.8 % unconditionally (22.8 % after 30 %); this is a conditional entry return that ignores the cash held while waiting. | [3] | Fig. 1 | working-paper (vendor material) | low |
| 4 | Holding cash to invest later loses to investing at once about two thirds of the time, because US stocks beat T-bills in 76 % of years 1976–2022; cash is the opportunity cost of the risk premium. | [4] | p. 1 summary; p. 2 | working-paper (industry study) | medium (with #1, #2) |
| 5 | Rebalancing stock-bond portfolios beats buy and hold in risk-adjusted terms (Sharpe, Sortino, Omega) in US, UK and German data, but the choice of rebalancing rule (periodic, threshold, range) is of only minor economic importance. | [5] | Abstract | abstract (peer-reviewed) | medium |
| 6 | Rebalancing return decomposes into a volatility return and a dispersion discount (theory plus US 1974–2013); a gain needs assets of similar return; between equity and cash the dispersion of returns works against it. | [6] | Abstract | abstract (peer-reviewed) | low (the "equity vs cash" step is own inference) |
| 7 | A lower average purchase price from DCA or value averaging ("invest more after poor returns") does not raise expected return unless returns are autocorrelated; the apparent gains are a measurement bias. | [7] | Abstract; Ch. 3 summary | working-paper (PhD thesis) | low |
| 8 | Own backtest, S20 minus buy and hold, CAGR: −0.68 pp (US 1926-07 to 2026-10), −0.51 (US to 2009), −1.69 (US 2010+), −0.44 (Developed 1990-07+), −0.19 (ACWI CZK 2001+); median 10-year ratio 0.912 / 0.958 / 0.908, share of windows ahead 21.6 % / 25.6 % / 19.8 %; S10 halves the loss (−0.33 / −0.22 / −0.08 pp). | [8], [9], [10] | data/sleeve.txt | own | low |
| 9 | Own backtest: S20 beats a static 80/20 mix in 91 % / 85 % / 92 % of 10-year windows (median ratio 1.041 / 1.041 / 1.033), but trails a static 90/10 mix with yearly rebalancing (same average equity share) by 0.15 pp (US), 0.01 (Developed), 0.07 (ACWI CZK) and 0.48 (US 2010+). | [8], [9] | data/sleeve.txt, data/m90_check.txt | own | low |
| 10 | Czech time test: gains from selling a security held more than 3 years are exempt (§ 4(1)(u) ZDP, version 1 Aug to 31 Dec 2026); with FIFO the rebuild sells the oldest lots, and in the CZK backtest the sleeve rules paid no securities tax. | [11]; data/sleeve.txt | § 4(1)(u); "After Czech tax" | primary (law) / own | high (law) / low (backtest) |
| 11 | Interest on cash in an account is capital income under § 8(1)(c) ZDP (taxed at 15 %); in the CZK backtest it cost the S20 sleeve 1.3 % of start capital over 2001–2026 and turned −0.19 pp pre-tax into a 5.3 % lower after-tax end wealth than buy and hold (−16 % over 2010–2026). | [11]; data/sleeve.txt | § 8(1)(c); "After Czech tax" | primary (law) / own | high (law) / low (backtest) |
| 12 | Monthly contributions (the user's practice): parking 20 % of each contribution until a 20 % / 30 % fall gives a median 10-year ratio to plain DCA of 0.968 (US, 31 % of windows ahead), 1.001 (Developed, 51 %), 0.954 (ACWI CZK, 38 %). | [8], [9] | data/sleeve.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Why the sleeve loses.** The arithmetic is simple and matches the pre-registered prior. S20 holds
on average 87 % to 93 % equity (sleeve.txt, "avg equity share"), so it gives up roughly
(1 − average equity share) × equity premium over cash: on US data about 0.10 × 6.9 ≈ 0.7 points a
year, which is the measured −0.68. The deployment does happen at good prices: forward returns after
deep drawdowns are higher than average (#3; S20 deployed in 10 US episodes, including 1929, 1974,
2002 and 2008), but each crash also lowers the sleeve's own buying power, the 1929 episode stayed
deployed for 184 months, and the drawdowns come rarely (ACWI in CZK reached 20 % at a month-end
only once since 2001, in 2001–2014; 2020 and 2022 stayed below 20 % in CZK). The decisive check is
row #9: a dumb static 90/10 mix with the same average equity share does as well or better than the
trigger rule. Buying in crises does not add return beyond what the extra average equity exposure
already explains, which is what AQR (#1) and Hayley (#7) predict: a contrarian entry rule has no
alpha unless returns mean-revert strongly at that horizon, and buying the dip sits against
time-series momentum.

**Robustness.** All five pre-registered variants and all three samples point the same way; no
variant beats buy and hold on any full sample. The best case is the CZK sample (−0.19 pp a year),
because the koruna's appreciation made cash relatively more valuable in 2001–2014 and the CNB repo
rate was used as the cash rate (optimistic for broker cash). Even there the sleeve ended below buy
and hold in 80 % of 10-year windows, and after Czech tax on cash interest the gap widened. The US
hold-out (2010–2026, two shallow deployments) is the worst case: −1.69 pp a year.

**Tax.** Deployment is a purchase and creates no tax. The rebuild is a sale, but with FIFO the
oldest units go first, and in the CZK path they were always older than three years, so no
securities tax arose (#10). The cash sleeve, however, earns interest that is taxable each year
(#11), so in Czech conditions the sleeve has a small extra drag that buy and hold does not.

**DCA form.** With monthly contributions the parked 20 % is small relative to wealth late in a
10-year window, so the drag shrinks; on developed markets 1990–2026 it ties (median 1.001), but on
US 1926+ and ACWI in CZK it trails (0.968 and 0.954). Vanguard's lump-sum result (#4) is the same
mechanism.

**Strategy evidence checklist (PROTOCOL 4.4).**
1. Sample: US total market 1926-07 to 2026-10 (monthly from French daily), Developed 1990-07 to
   2026-10, MSCI ACWI net in CZK 2001-01 to 2026-11; literature S&P 500 1871/1965–2025.
2. Out-of-sample: no parameter tuned; US 2010+ hold-out reported (−1.69 pp); literature tested on
   long samples only.
3. Costs: 10 bps per unit traded; cash at T-bill / CNB repo; tax on CZK sample with FIFO and
   interest tax. The rule trades a few times per decade, so cost is negligible.
4. After publication: the idea is old; AQR finds dip-buying worse since 1989 than over 1965–2025.
5. Independent replication: own result agrees with AQR, Estrada and Vanguard in direction.
6. Multiple testing: one pre-registered family of 5 rules plus a DCA pair; logged in `trials.md`;
   no rule wins, so the deflated Sharpe ratio is not needed to reject it.
7. EU retail access: trivially accessible (VWCE plus broker cash or a CZK money-market fund).
8. Account sizes: works identically at every size (no minimums).
9. Net against the benchmark: trails in every sample (−0.19 to −0.68 pp a year full samples).
10. Return over time: gross yearly return range expressed relative to the 7 % benchmark scenario:
    pessimistic 7 − 1.7 = 5.3 %, base 7 − 0.6 = 6.4 %, optimistic 7 − 0.2 = 6.8 %, less the ETF's
    0.14 % TER (the tool charges no TER to the active side) → 5.16 / 6.26 / 6.66 %; volatility about
    14 %; max drawdown about 4 to 5 points smaller than buy and hold; about 0.1 round trips a year;
    modelled with `--round-trips 0` (long-held, untaxed; see data/projection.txt). At 500 000 CZK
    after 10 years: 824 000 / 915 000 / 950 000 CZK against 967 000 CZK for the benchmark; at
    1 000 000 CZK: 1.65 / 1.83 / 1.90 million against 1.93 million. The 1-year rows at
    ≥ 100 000 CZK favour the sleeve artificially (the tool taxes the benchmark's 1-year sale but
    not the untaxed active side) and should be ignored; the P(>bench) column reflects volatility
    against a deterministic benchmark, not skill. `--grid` (data/grid.txt): break-even gross return
    equals the benchmark scenario minus about 0.1 point at every size, i.e. the sleeve must earn
    what the index earns, which by construction it cannot while it holds cash.

**Counter-arguments and limitations.**
- The strongest case for the rule is #3: entry returns after 20 %+ drawdowns are clearly higher.
  But the comparison that matters is wealth against full investment, not entry return; on that,
  every source and every own sample says the waiting costs more than the better entry earns.
- A bond sleeve instead of cash would narrow the gap in some periods (bonds rallied in 2008), but
  bonds also lost with equities in 2022, and Estrada's bond war chest still trailed (#2).
- The sleeve reduces maximum drawdown only a little (US 83.2 % vs 83.9 %; ACWI CZK 53.0 % vs
  56.9 %); as a risk tool it is weaker than a static mix (M80: 74.7 % / 43.8 %).
- Behavioural value: a pre-committed "buy in a crash" rule may help an investor who would
  otherwise freeze or sell; the user already says he would buy more (U-11), so this value is small
  for him, and it can be had at no cost by simply continuing his monthly purchases.
- Own backtests are monthly, without intramonth triggers; daily checks would deploy slightly
  earlier in 2020 and 2022 (US total market daily drawdown reached 34.2 % in March 2020, own check on French daily data), which could only help
  marginally in those two short episodes.

**Deviations from the pre-registration.** (1) Static 90/10 and 95/5 controls (m90_check.py) were
added after the results to separate the effect of the trigger from the effect of average exposure;
descriptive only and logged in `trials.md`. (2) DirectCase law lookups hit a rate limit; the law
text was read on zakonyprolidi.cz instead (the time test is § 4(1)(u) in the version in force).
(3) The pre-registration expected the gap to be smallest in samples with deep V-shaped crashes; the
smallest gap was in the CZK sample (one long episode), the largest in the calm US hold-out, so the
second half held and the first half could not be tested cleanly. The main prior (trails buy and
hold by roughly 0.3 to 1.5 points for S20; beats static 80/20) was confirmed. The "weaker change"
condition (gap below 0.2 points with a clearly smaller drawdown) is met formally only on ACWI CZK
full sample (−0.19 pp, 53.0 % vs 56.9 %) and fails in its 10-year windows and after tax.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 Estrada: 9.2 % vs 9.4 %, SR 0.013 vs 0.015 | PDF re-downloaded, pdftotext, grep | verbatim match (line 491–493) | none; SR figures quoted as printed (they differ from Exhibit 2's scale) |
| #1 AQR: −0.04 Sharpe, >60 %, −0.27 since 1989, 16 of 196 | PDF re-downloaded, grep | verbatim match | none |
| #4 Vanguard: two thirds; 76 % / 68 % | PDF re-downloaded, grep | verbatim match | none |
| #8 own numbers | sleeve.py re-run after the label fix | identical figures | turnover column relabelled (it is cumulative traded amount, not a multiple of start) |

Extra counter-evidence search (search log #16, "war chest / dry powder ... outperform fully
invested"): found only vendor material on conditional forward returns (T. Rowe Price, row #3) and a
blog backtest against a 75/25 mix, not against full investment; nothing reverses the conclusion.
Confidence caps checked: industry studies and working papers are `working-paper`, medium only
together (#1, #2, #4); peer-reviewed abstracts capped at medium; own results low; law rows high
(primary, read in full, dated version).

## Implications for EvilTrade

- **D1 passive part:** unchanged; plain buy and hold stays the best passive choice. The
  crisis-rebalancing sleeve is **dropped** as a candidate improvement (Q-157 answered: it does not
  beat buy and hold in return, low / medium). It is not a job for a bot.
- **U-11:** the user's instinct to buy more in a fall is sound in the sense of "never sell", but
  holding cash in reserve for it costs about 0.2 to 0.7 points a year (up to 1.7 in a calm decade).
  The efficient form of the habit is to invest each monthly contribution immediately and, if extra
  savings exist, to invest them when available rather than waiting for a crash.
- **D6:** nothing changes; the sleeve is not a risk tool worth its cost either (smaller drawdown
  reduction than a static mix).
- Benchmark comparison: S20 base case ends 10 years about 52 000 CZK behind on 500 000 CZK and
  about 104 000 CZK behind on 1 000 000 CZK (7 % scenario, data/projection.txt).
- Questions for the user: None.

## Open questions

None appended to the Inbox. The answer closes Q-157 and could only re-open with a peer-reviewed
out-of-sample study showing drawdown-triggered deployment beating full investment, which this
run's searches did not find.

## Sources

1. Cao, Chong and Villalon, "Hold the Dip", AQR Alternative Thinking 2025 Issue 4, AQR Capital Management, 2025. https://www.aqr.com/-/media/AQR/Documents/Alternative-Thinking/AQR-Alternative-Thinking---Hold-the-Dip.pdf (accessed 2026-12-20, full text)
2. Estrada, "Buy the Dip? Not So Fast", IESE Business School working paper, May 2026. https://blog.iese.edu/jestrada/files/2026/06/BTD-USA.pdf (accessed 2026-12-20, full text)
3. Klassen, Shuggi and Giroux, "Turning sideline cash into opportunity", T. Rowe Price, 2026. https://www.troweprice.com/en/us/insights/turning-sideline-cash-into-opportunity (accessed 2026-12-20, full text, vendor material)
4. Finlay and Zorn, "Cost averaging: Invest now or temporarily hold your cash?", Vanguard Research, February 2023. https://corporate.vanguard.com/content/dam/corp/research/pdf/cost_averaging_invest_now_or_temporarily_hold_your_cash.pdf (accessed 2026-12-20, full text)
5. Dichtl, Drobetz and Wambach, "Where is the value added of rebalancing? A systematic comparison of alternative rebalancing strategies", Financial Markets and Portfolio Management 28(3), 2014, 209–231. https://econpapers.repec.org/RePEc:kap:fmktpm:v:28:y:2014:i:3:p:209-231 (accessed 2026-12-20, abstract only)
6. Hallerbach, "Disentangling rebalancing return", Journal of Asset Management 15(5), 2014, 301–316. https://ideas.repec.org/a/pal/assmgt/v15y2014i5d10.1057_jam.2014.29.html (accessed 2026-12-20, abstract only)
7. Hayley, "Cognitive error in the measurement of investment returns", PhD thesis, Cass Business School, City University London, 2015. https://openaccess.city.ac.uk/id/eprint/13172/ (accessed 2026-12-20, full text, accepted version)
8. Kenneth R. French Data Library, daily Fama/French factors and Developed 3 factors. https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html (accessed 2026-12-20, official page; data)
9. MSCI ACWI Index (892400), net, CZK, end-of-month levels, MSCI index level service (accessed 2026-12-20, official data; see data/fetch_inputs.sh)
10. Czech National Bank, history of the two-week repo rate. https://www.cnb.cz/cs/casto-kladene-dotazy/.galleries/vyvoj_repo_historie.txt (accessed 2026-12-20, official page)
11. Act No. 586/1992 Coll. on Income Taxes, consolidated version 1 Aug 2026 to 31 Dec 2026, zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586 (accessed 2026-12-20, official text)

Leads not accessed: S&P Global Market Intelligence, "Buying the Dip" (2018, single stocks; the PDF link returned HTML); Dichtl, Drobetz and Wambach EFMA 2012 working paper (link returned HTML); Felix and Warwick (2021), cited by [2], not opened; Goldman Sachs notes by Mueller-Glissmann et al. (2024), cited by [2] as finding dip-buying worked after 2010 but less over longer samples, not public.
