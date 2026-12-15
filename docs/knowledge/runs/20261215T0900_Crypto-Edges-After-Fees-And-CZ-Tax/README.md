# Crypto edges after retail fees at MiCA venues and full Czech tax

- Run: 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-089 (absorbs Q-019)   Decisions: D2, D3, D1, D7
- Research question: Do documented crypto edges (time-series momentum, funding-rate or basis
  carry, intraday or weekend patterns) survive retail fees at MiCA-authorised venues available
  to a Czech resident and full 15 % Czech tax, and what account size does each need?
- Devil's advocate: no (the plan asks to search as hard for decay and failure evidence as for
  support)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. **Time-series momentum / trend in BTC and ETH** has the best peer-reviewed support of the
     crypto edges (Liu and Tsyvinski, RFS 2021; Liu, Tsyvinski and Wu, JF 2022 for the
     cross-section), but the samples end around 2018 to 2020, post-publication evidence is thin,
     and a long-or-cash trend rule on BTC mainly changes the risk of holding BTC; it is not an
     edge over the global equity ETF benchmark. At low turnover (fewer than about 20 round
     trips a year) it is cheap enough at MiCA venues; whether it "beats" the benchmark depends
     almost entirely on BTC's own future return, which is not forecastable with any confidence.
     Expected: it does not give a documented, net-of-cost, post-publication excess return over
     the benchmark; low confidence either way.
  2. **Funding-rate and basis carry** (long spot, short perpetual or dated future) earned a
     large premium in 2020 to 2021 and less later (BIS work by Schmeling, Schrimpf and Todorov);
     it is market neutral, so its raw return is roughly a cash-plus premium that has shrunk
     towards the risk-free rate. For a Czech retail client it needs a crypto derivative
     (perpetuals are MiFID II derivatives, offered in the EU only by a few licensed venues, with
     ESMA retail leverage caps of 2:1), the derivative leg is taxed with no exemption, and the
     two legs together need an account well above 5 000 CZK. Expected: not implementable at
     test size, and below the benchmark's expected return after tax at scaled size.
  3. **Intraday, day-of-week and weekend patterns** have edges of a few bps per trade (run
     20261215T0300, unreviewed: BTC intraday momentum break-even 3 to 10 bps), below the
     cheapest retail maker fee at a MiCA venue (expected 0.10 % to 0.40 % per side). Expected:
     do not survive.
  4. **Tax**: crypto gains of a natural person are s. 10 income at 15 %; with U-14 (yes) the
     100 000 CZK crypto limit (a separate limit from securities) might still be usable if the
     user has no other crypto sales, but any active strategy with yearly proceeds above
     100 000 CZK is fully taxed; the 3-year test never applies to an active strategy; whether a
     crypto-to-stablecoin swap is a taxable sale is probably yes but unconfirmed.
  5. Overall expected answer: **no crypto edge survives retail fees and Czech tax with
     documented post-publication evidence at any of the four account sizes**; holding some BTC
     is a separate speculative allocation decision, not a bot strategy, and should be shown to
     the user with its volatility and drawdown.
- Why this prior: crypto anomalies are documented mostly in-sample on 2011 to 2020 data;
  retail venue fees found earlier (run 20261210T0900: Kraken Pro 0.40 %/0.80 %, Coinmate
  0.40 %/0.60 %) are large relative to published per-trade edges; finance research on
  post-publication decay (McLean and Pontiff) applies; carry premia compress as markets
  institutionalise (spot ETFs from 2024).
- What would refute or change it: (i) peer-reviewed or strong working-paper evidence that a
  low-turnover crypto trend rule beat buy-and-hold BTC or equities net of costs **after**
  2021, out of sample; (ii) evidence that basis/funding carry still yields well above the
  risk-free rate after 2023 and that an EU retail client can access both legs at a MiCA or
  MiFID venue at small size; (iii) MiCA venues with maker fees of 0.05 % or less for retail
  volume, which would bring short-horizon edges within reach; (iv) an official Czech source
  saying a crypto-to-stablecoin swap is not a taxable event, or that the crypto 100 000 CZK
  limit is separate and usable by this user.
- Search plan:
  - Peer-reviewed / working papers: Liu and Tsyvinski "Risks and Returns of
    Cryptocurrency" (RFS 2021); Liu, Tsyvinski, Wu "Common Risk Factors in Cryptocurrency"
    (JF 2022); Schmeling, Schrimpf, Todorov "Crypto carry" (BIS WP 1087); He, Manela, Ross,
    von Wachter "Fundamentals of perpetual futures"; Shen, Urquhart, Wang (Bitcoin intraday
    momentum); Grobys and Junttila or Fieberg et al. on crypto momentum after publication;
    weekend / day-of-week studies (Caporale and Plastun); Han, Kang, Ryu (TSMOM in crypto).
  - Regulators: ESMA interim MiCA register (CASPs), ČNB list of authorised CASPs, ESMA
    statements on crypto derivatives / CFDs for retail, ESMA or BIS reports on crypto market
    structure.
  - Venue fee pages (official): Kraken (EU), Coinmate, Bitstamp, Bitpanda, Coinbase EU,
    Binance (EU status), and any MiFID-licensed venue offering perpetuals to EU retail
    (Kraken derivatives EU, Bitpanda, Deribit EU?).
  - Czech tax: zakonyprolidi.cz ITA s. 4(1)(zj), (zk), s. 10; KV KDP 625 crypto minutes; GFŘ
    crypto guidance if published.
  - Searches for the opposite answer: "cryptocurrency momentum out-of-sample after
    publication", "bitcoin trend following outperforms buy and hold net of costs",
    "funding rate arbitrage returns 2024 2025", "crypto carry trade returns"; and for decay:
    "cryptocurrency anomalies disappear", "crypto momentum reversal 2022".
  - Benchmark: `tools/benchmark.py --grid`, break-even bps per round trip at venue costs,
    `--project` for the best candidate with 15 % tax; crypto limit set to 100 000 CZK and to 0
    as two cases.

## TL;DR

No documented crypto edge survives retail fees at MiCA-authorised venues and Czech tax with
credible post-publication evidence. Short-horizon patterns (intraday, 1-week time-series
momentum) need 3 to 10 bps per trade while a retail spot trade at Kraken Pro or Coinmate costs
40 to 80 bps per side; cross-sectional coin momentum is fragile and long-short; the funding-rate
carry trade is implementable at Kraken's EU derivatives arm but its premium has collapsed (Sharpe
negative in 2025). The only cheap design, a long-or-cash trend rule on BTC with about 2 round trips
a year, is not an edge over holding BTC in return (it lost to buy-and-hold BTC in 7 of 9 rule
variants over 2020-2026 in this run's own test) and its result against the ETF benchmark is a bet
on Bitcoin's future price, not a documented edge. Crypto exposure, if wanted, is an allocation
decision for the user, not a strategy for the bot.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Bitcoin after 2020: weekly volatility 8.75 %, maximum drawdown -74.94 % (global equities: 2.42 %, -28.04 %), sample to 6 Sep 2025; correlation of the coin market with global equities rose from 1 % before 2020 to 39 % after. | [1] | Table 1 Panel A, post-2020 rows; sec. 3.1 | working-paper (review preprint) | low (consistent with own #2: -72.5 %) |
| 2 | Time-series momentum in crypto is documented in sample to 2018 (Liu and Tsyvinski, RFS). After 2020, a 1-week momentum rule on BTC/EUR at Kraken tier-1 maker fees earned 3.8 % a year after cost and tax against 30.6 % for holding BTC; low-turnover trend rules (SMA 10 to 50 weeks, momentum 4 to 26 weeks) beat holding BTC in only 2 of 9 variants in 2020-2026, but in 7 of 9 variants, with smaller drawdowns, in 2022-2026 (base cost). | [14], [16] | Abstract; data/btc_trend_backtest_output.md | abstract (peer-reviewed) + own | medium for in-sample existence; low for the post-2020 numbers |
| 3 | Cross-sectional crypto momentum is not robust: not evident among survivor coins, profitable only after trimming extremes, "highly sample-dependent", untrimmed net return insignificant at 50 bps costs (break-even 66.68 bps), and subject to severe crashes. | [11], [12] | [11] abstract, Table 5; [12] abstract, sec. 1 | peer-reviewed (same author group, not independent) | medium |
| 4 | The crypto carry trade (long spot, short perpetual) "used to be highly profitable, but profitability has compressed sharply since 2024": Sharpe 6.45 over 2020-2025, 4.06 from 2024, negative in 2025; funding averaged about 8 % a year. Carry can exceed 40 % a year in some periods, driven by leveraged trend-chasing demand and limited arbitrage capital. | [1], [3] | [1] sec. 3.6; [3] abstract | working-paper, abstract | medium (with #5) |
| 5 | The perpetual-spot arbitrage of He et al. earned for BTC 6.38 % a year (2020 to Mar 2024) at their "high" cost tier, but only 0.28 % in 2022 and 1.11 % in 2023; that "high" tier is 0.0675 % spot and 0.0144 % futures and requires 30-day volume above USD 1 mn spot and USD 15 mn perpetuals. | [2] | Table 3 and caption; Table 7, BTC rows | working-paper | medium (with #4) |
| 6 | Retail fees at MiCA venues (2026-12-15): Kraken Pro tier 1 spot 0.40 % maker / 0.80 % taker, futures incl. perpetuals 0.02 % / 0.05 %; Coinmate tier 1 0.40 % maker / 0.60 % taker; instant buy 1 % (Kraken) and about 1.5 % (Coinmate quick trade). Kraken's EU marketing page instead says spot maker "start at 0.25%". | [4], [5], [8], [15] | Fee tables; europe-switch FAQ | primary | high for Coinmate and Kraken futures; medium for Kraken spot (own pages conflict) |
| 7 | Kraken (Payward Europe Solutions Ltd, Central Bank of Ireland, 25/06/2025) and Coinmate (CNB, 27/02/2026) are in ESMA's MiCA CASP register. Kraken offers EEA clients perpetuals under a CySEC MiFID licence after an appropriateness questionnaire and a tax ID; maximum leverage 10x at the smallest position level. | [9], [5], [6], [7] | CASPS.csv rows; EEA eligibility and margin articles | primary | high |
| 8 | Bitcoin intraday time-series momentum has break-even costs of 3, 7 and 10 bps, "not profitable given that the trading fee of Bitstamp is 25bps". | [13] | Sec. 3.7, Table 8 | peer-reviewed | medium |
| 9 | Czech tax 2026: crypto-asset gains are exempt if the year's total crypto proceeds do not exceed 100 000 CZK (a limit separate from securities) or if held more than 3 years; e-money tokens are excluded from the 100 000 CZK exemption. | [10] | § 4(1)(zj), (zk), version 157 | primary | high |
| 10 | Income includes non-monetary income "dosažený i směnou" (achieved also by exchange), so a crypto-to-crypto or crypto-to-stablecoin swap is most likely a taxable transfer at market value. | [10] | § 3(2) | own (inference from statute) | low |
| 11 | Against the benchmark (7 %, 3 years, no exemption): a crypto strategy at Kraken tier-1 maker cost needs 9.85 % gross a year at 2 round trips (492.5 bps per round trip), 20.65 % at 14 and 53.05 % at 50; with 45 % volatility and no loss carry-forward, 11.25 % and 22.05 %. | [16], [4] | data/benchmark_runs.md | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### Three families, one cost wall

**Short-horizon patterns.** The plan named intraday, weekend and day-of-week effects. The only
peer-reviewed, cost-tested study opened here (#8) puts BTC intraday momentum at 3 to 10 bps
break-even, against a cheapest retail spot fee of 40 bps per side at Kraken Pro or Coinmate
(#6). Day-of-week studies found in the search (Aharon and Qadan 2019; Caporale and Plastun 2017)
are in-sample to 2019 and give no cost-tested out-of-sample result, so they were not used as
findings. Liu and Tsyvinski's 1-week time-series momentum (#2) is the best documented crypto
signal, but it trades often: in this run's own test it made about 14 round trips a year and
after Kraken maker fees and tax earned 3.8 % a year after 2020 against 30.6 % for simply holding
BTC; at taker fees it lost money. `benchmark.py` says 14 round trips a year need 20.65 % gross a
year just to match the ETF (#11). The 03:00 run reached the same conclusion for crypto intraday
(unreviewed, run 20261215T0300). **Verdict: does not survive.**

**Cross-sectional coin momentum.** The C-3/C-4 factor literature (Liu, Tsyvinski and Wu) finds
2-week momentum robust after 2020 as a long-short weekly factor (#1 sec. 3.2), but the
independent tests in #3 show it depends on illiquid, later-defaulting coins and on trimming
extremes, and it crashes. It needs shorting altcoins weekly, which a Czech retail client could
only do with perpetuals on a few coins. **Verdict: not implementable and not robust.**

**Carry (long spot, short perpetual).** This is the strongest historical crypto premium
(#4, #5) and, newly, it is technically accessible: Kraken's EU derivatives arm offers perpetuals
to retail after a questionnaire (#7), and its perpetual fee is only 0.02 % maker (#6). A retail
carry round trip costs about 2 × 0.40 % (spot) + 2 × 0.02 % (perpetual) ≈ 0.84 % plus spreads,
roughly five times the "high" (individual trader, USD 1 mn+ volume) tier of #5. But the premium
itself has collapsed: #5 shows 0.28 % and 1.11 % a year at institutional cost in 2022 and 2023,
and #4 reports a negative Sharpe ratio in 2025. Even at the full-sample 8 % funding mean, a
delta-neutral book that must keep margin against a rally earns a cash-like return before the 15 %
tax, carries exchange default risk (the review's footnote recalls Mt. Gox and FTX) and puts the
short leg in the derivative bucket (no exemption, tax detail is the 18:00 slot's question). As a
market-neutral strategy it cannot beat an equity benchmark in return by design unless leveraged.
**Verdict: implementable at scaled size, but no expected excess over cash after 2024; not a
benchmark-beater.**

### The one cheap design: low-turnover trend on BTC

A long-or-cash rule on weekly BTC/EUR closes with 1 to 4 round trips a year costs about 1.8 % a
year at Kraken maker fees, low enough to matter only modestly. The own test (9 rules, all
reported, no selection) shows the familiar trend pattern also seen on equities in earlier runs:
it gives up return in bull phases (lost to holding BTC in 2015-2019 in 9 of 9 variants and in
2020-2026 in 7 of 9) and protects in long bear phases (won in 2022-2026 in 7 of 9 variants with maximum
drawdowns of -36 % to -51 % against -63 %). Against the ETF benchmark, the rule's return is BTC's return times
its time in the market: historically far above 7 % (22.7 % to 38.4 % a year after cost and tax
over 2020-2026), but that is the price path of one asset during its adoption phase, not a
repeatable edge. BTC is also the survivor of thousands of coins, and #1 shows that its drawdowns
of about -75 % persist after 2020 while its correlation with equities rose to 39 %, so it
diversifies less than it used to.

### Strategy evidence checklist (PROTOCOL 4.4), BTC trend rule as the best candidate

1. **Sample:** BTC/EUR weekly, Kraken, 2015-01 to 2026-12 (own); literature samples to 2018
   (#2), 2020-2025 (#1), 2017-2024 (#3).
2. **Out-of-sample:** the own test splits 2015-2019 and 2020-2026 but is not a walk-forward
   test; no peer-reviewed post-2021 net-of-cost BTC trend test was accessible (lead: Cheah et
   al. 2022).
3. **Costs:** Kraken tier-1 maker 0.40 % + 0.05 % half spread (base) and taker 0.80 % (pessimistic);
   15 % tax on positive yearly realised P&L, no carry-forward.
4. **After publication:** time-series momentum was published in 2018 (working paper) and 2021
   (RFS); after 2020 the 1-week rule failed after costs, slower rules did not beat holding BTC.
5. **Replication:** time-series momentum in crypto appears in several studies (#2, #1); its
   profitability after retail costs is not independently replicated.
6. **Multiple testing:** 9 rules × 4 periods were tested and all are reported; the 2022-2026
   "win" holds for all SMA lengths, which argues against a lucky pick, but it is one bear market.
   Trial register (D6 A1): add 9 trials.
7. **EU retail access:** spot BTC at MiCA CASPs (#7), no leverage or shorting needed; Kraken's
   "Buy Crypto" minimum is 1 unit of currency (run 20261210T1200, reviewed); Kraken Pro order
   minimums not verified here.
8. **Account sizes:** works at all four sizes; 2 round trips at 50 000 CZK give about 100 000 CZK
   proceeds, the edge of the crypto exemption (#9).
9. **Net against benchmark:** break-even 9.85 % gross a year at 2 round trips (11.25 % with 45 %
   volatility), i.e. 492.5 bps per round trip (#11); the 7 % benchmark grid in data/ shows the
   same picture at 0 %, 4 % and 10 % (break-even 1.65 %, 6.33 % and 13.37 % at 3 years).
10. **Return over time:** gross yearly return pessimistic -10 %, base +5 %, optimistic +20 %,
    volatility 45 %, maximum drawdown -40 % to -75 %, 2 round trips, position fraction 1.
    Derivation: own post-2020 range 13.6 % to 38.4 % and 2022-2026 range -0.8 % to 19.2 %
    (after cost and tax), haircut for survivor bias and the end of the adoption phase; base set
    below break-even because no source documents an edge over holding BTC and a Sharpe ratio
    "comparable" to equities (#1) applied to a half-invested 45 % volatility position gives about
    5 % to 10 %. `--project` (exemption usable, data/benchmark_runs.md): after 10 years 2 000 CZK
    becomes 568 / 2 732 / 10 615 CZK against 3 867 CZK for the benchmark; 50 000 CZK becomes
    14 202 / 65 500 / 215 033 CZK against 96 679 CZK; the probability of beating the benchmark at
    10 years is 3 % / 18 % to 20 % / 54 % to 57 %. Low confidence.

### Counter-arguments and limitations

- **Strongest case for crypto:** BTC's post-2020 risk-adjusted return matched or beat equities
  (#1), a peer-reviewed paper (Cheah et al., European Journal of Finance 2022, not accessible
  here) reportedly finds time-series momentum forecasts BTC out of sample, and a trend filter cut
  the 2022-2026 drawdown by a third. If BTC keeps an equity-like Sharpe ratio, a trend-filtered
  BTC position has a higher expected return than the ETF simply because it is riskier. That is a
  risk premium bet, not an edge, and it comes with drawdowns the user has not been asked about.
- **Carry may return:** funding premia rise in leveraged bull markets (#3); the 2025 collapse may
  be temporary. Even then the retail cost and the exchange default risk remain.
- **Own backtest limits:** weekly closes on one venue, trading at the signal close, cash earns 0,
  tax simplified (per-spell P&L), early years thin. It is evidence type `own`, low.
- **Deviations from the pre-registration:** the prior was confirmed on all five points. Two
  surprises: (a) EU retail **can** now trade crypto perpetuals (Kraken EEA, 10x), so carry is
  implementable at scaled size, contrary to point 2 of the prior; (b) the crypto 100 000 CZK
  limit is separate from the securities limit, so at test size a low-turnover crypto rule may be
  tax-free if the user has no other crypto sales. The planned weekend-effect and Han-Kang-Ryu
  sources could not be used (in-sample only, not accessible).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #4 carry compressed, Sharpe negative 2025 | [1] arXiv PDF, sec. 3.6 (pdftotext re-run) | Matches word for word | None |
| #5 He et al. cost tier and yearly BTC returns | [2] Table 3 caption, Table 7 | Matches; "high" tier = USD 1 mn spot / 15 mn perpetuals | None |
| #6 Kraken Pro tier-1 fees | [4] raw HTML table | 0.40 % / 0.80 % / 0.02 % / 0.05 % confirmed; conflicting 0.25 % / 0.40 % on [5] | Kraken spot capped at medium |
| Confidence caps | PROTOCOL 4.3 | #1 working-paper alone → low; #3 two papers by overlapping authors → medium not high; #10 own → low; #11 own → low | None; all rows set at or below the cap |

Extra counter-evidence searches (search log #23, #24): carry "still profitable in 2026" found only
blogs and a vendor (rejected), consistent with compression; "BTC time-series momentum profitable
out of sample" found Cheah et al. (EJF 2022), the strongest counter-evidence, not accessible, so
it is a lead and lowers nothing but keeps the "no edge" verdict at low-to-medium rather than high.

## Implications for EvilTrade

- **D1 (active part):** crypto adds no documented, net-of-cost edge. Strengthens "no reachable
  active edge" (medium stays medium). A BTC trend rule is the only cheap crypto design; it is a
  risk-asset allocation with a drawdown filter, not an edge.
- **D2:** spot crypto at a MiCA CASP stays an optional second market; for an API bot Kraken Pro
  (Payward Europe, MiCA, with EU perpetuals) is the cheapest found, Coinmate (CNB) the domestic
  option with similar tier-1 fees. Perpetual carry is legally reachable but not worth it.
- **D3:** confirms no intraday or weekly-frequency crypto strategy; at most monthly/weekly-checked
  trend with 1 to 4 round trips a year.
- **D7:** crypto has its own 100 000 CZK limit and 3-year test; swaps are probably taxable.
  The perpetual leg is a derivative (18:00 run).
- **Benchmark:** at 2 round trips a crypto rule needs about 10 % to 11 % gross a year to match a
  7 % ETF; nothing in the evidence supports expecting that from a signal rather than from BTC's
  own price.

**Questions for the user:**
1. Do you sell crypto anywhere else (exchanges, apps)? The crypto 100 000 CZK yearly limit is
   separate from securities; if you have no other crypto sales, a small low-turnover crypto rule
   could stay tax-free at test size.
2. If you want crypto at all: would you accept a small fixed BTC share (for example 5 % to 10 %
   of the project money), possibly with a slow trend filter, knowing that research found no edge,
   only higher risk (falls of about -75 % happened after 2020), instead of expecting the bot to
   "beat" the ETF with crypto?

## Open questions

- Whole-portfolio test: does a small BTC satellite (5 % to 10 %) with a 20 to 50 week trend
  filter beside VWCE raise the after-tax return of the user's project money enough to justify its
  drawdown, measured on the whole portfolio with an honest trial count (D6 A1)? Decision D1, D2;
  priority P2.
- Kraken Pro for an autonomous EU API bot: API terms for Payward Europe clients, minimum order
  sizes for BTC/EUR, withdrawal fees to a CZK bank account, and custody/insolvency protection
  under MiCA. Decision D4; priority P2 (fold into Q-090 follow-up).
- Re-try access to out-of-sample BTC time-series momentum studies (Cheah, Luo, Zhang, Sung,
  European Journal of Finance 2022; Han, Kang, Ryu) to test whether low-turnover trend on BTC has
  peer-reviewed post-2018 evidence net of costs. Decision D1, D5; priority P3.

## Sources

1. Borri, N., Liu, Y., Tsyvinski, A., Wu, X., "Cryptocurrency as an Investable Asset Class:
   Coming of Age", arXiv:2510.14435v4, 21 Mar 2026 (prepared for Annual Review of Financial
   Economics 18, 2026), https://arxiv.org/pdf/2510.14435v4, accessed 2026-12-15, full text.
2. He, S., Manela, A., Ross, O., von Wachter, V., "Fundamentals of Perpetual Futures",
   arXiv:2212.06888v5, June 2024, https://arxiv.org/pdf/2212.06888v5, accessed 2026-12-15,
   full text.
3. Schmeling, M., Schrimpf, A., Todorov, K., "Crypto carry", BIS Working Paper 1087,
   https://econpapers.repec.org/RePEc:bis:biswps:1087, accessed 2026-12-15, abstract only.
4. Kraken, "Kraken Pro fees", https://www.kraken.com/pro/fees, accessed 2026-12-15, official page.
5. Kraken, "MiCA-Licensed Binance Alternative (EU)", https://www.kraken.com/europe-switch,
   accessed 2026-12-15, official page.
6. Kraken Support, "Kraken Derivatives eligibility requirements for clients in the EEA" (updated
   11 Dec 2026), https://support.kraken.com/articles/derivatives-eligibility-requirements-eea,
   accessed 2026-12-15, official page.
7. Kraken Support, "Derivatives margin schedule & maximum leverage for EEA clients" (updated
   30 Oct 2026), https://support.kraken.com/articles/derivatives-margin-schedule-and-maximum-leverage-eea,
   accessed 2026-12-15, official page.
8. Coinmate, "Fees", https://coinmate.io/fees, accessed 2026-12-15, official page.
9. ESMA, Interim MiCA register, CASPS.csv,
   https://www.esma.europa.eu/sites/default/files/2024-12/CASPS.csv, accessed 2026-12-15,
   official page.
10. Act No. 586/1992 Coll., Income Tax Act, consolidated version 157 (1 Aug to 31 Dec 2026),
    https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-15, official page (law text).
11. Grobys, K., Sandretto, D., Äijö, J., "On survivor cryptocurrency momentum", Finance Research
    Letters 92 (2026) 109602, publisher PDF (CC BY) hosted at
    https://iris.unito.it/retrieve/f41aebe6-ee86-4e5e-b065-e85c3e38cb3b/1-s2.0-S1544612326001339-main%20(1).pdf
    (original: https://doi.org/10.1016/j.frl.2026.109602), accessed 2026-12-15, full text
    (author institution repository copy of the publisher version).
12. Grobys, K., Kolari, J. W., Sandretto, D., Shahzad, S. J. H., Äijö, J., "Cryptocurrency
    momentum has (not) its moments", Financial Markets and Portfolio Management 39 (2025) 443-476,
    https://link.springer.com/content/pdf/10.1007/s11408-025-00474-9.pdf, accessed 2026-12-15,
    full text.
13. Shen, D., Urquhart, A., Wang, P., "Bitcoin intraday time-series momentum", Financial Review
    57(2), 2022, accepted manuscript,
    https://centaur.reading.ac.uk/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf,
    accessed 2026-12-15, full text.
14. Liu, Y., Tsyvinski, A., "Risks and Returns of Cryptocurrency", Review of Financial Studies
    34(6), 2021, 2689-2727,
    https://econpapers.repec.org/RePEc:oup:rfinst:v:34:y:2021:i:6:p:2689-2727., accessed
    2026-12-15, abstract only.
15. Kraken, "Kraken fees" and "Futures", https://www.kraken.com/features/fee-schedule and
    https://www.kraken.com/features/futures, accessed 2026-12-15, official page.
16. Own calculation on Kraken public OHLC data (XBTEUR, weekly),
    `data/btc_trend_backtest.py`, `data/btc_trend_backtest_output.md`,
    `data/btc_eur_weekly_kraken.csv`, `data/benchmark_runs.md`.

Leads not accessed: BIS WP 1087 full PDF (bot challenge); NBER w24877 (403); Han, Kang, Ryu,
"Time-Series and Cross-Sectional Momentum in the Cryptocurrency Market" (AUT conference PDF
returned HTML); Cheah, Luo, Zhang, Sung, "Predictability of bitcoin returns", European Journal of
Finance 2022 (Southampton eprint 444582, 403); Bitstamp, Bitvavo and Coinbase fee pages (403 or
redirect).

## Review note (2026-12-15, review 20261215T2100)
- Implications, D2: "Kraken Pro is the cheapest found for an API bot" is superseded by run 20261215T1200 (same day): Kraken's EEA terms (2 Dec 2026) contain a literal clause against "bots ... scripts ... or any other forms of automation" on its content, which the terms define to include its APIs, while its support page allows trading bots, so a bot there needs Kraken's written confirmation first; and IBKR Ireland's spot crypto (zerohash, 0.18 % a side) is cheaper than Kraken Pro tier 1 for orders above about 22 000 CZK. Coinmate remains the domestic option.
- Return over time (point 10) uses the separate 100 000 CZK crypto exemption. That holds only if the user has no other crypto sales in the year; asked as U-17 in DECISIONS.md. Without the exemption the projected results are lower.
