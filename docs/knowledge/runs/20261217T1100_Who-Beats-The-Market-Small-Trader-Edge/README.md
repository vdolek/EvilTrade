# Who beats the market persistently, and does a small private trader have an edge?

- Run: 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: ad-hoc user question (project chat, 2026-12-17 10:59 Prague): "Why can't we beat buy and hold when some people beat it long-term? What do they know that we don't?"   Decisions: D1, D3
- Research question: Who beats a buy-and-hold equity index persistently after costs, through which mechanism (speed and infrastructure, order flow and market making, capacity-limited skill, private information, leverage and patience, luck and survivorship), and does a Czech private trader with 250 000 to 1 000 000 CZK (constraints in DECISIONS.md) have any of these advantages, or a small-trader-specific one (small and illiquid markets, no capacity limit, no career or benchmark risk, long horizon), that is practically exploitable?
- Devil's advocate: yes (target: the project's emerging view that "no active approach beats buy and hold for this user"; steelman the small-trader edge)
- Length: about 3 300 words of text plus tables (soft limit 3 000); not split because "who wins and why" and "which of those advantages a small trader has" must be read together.
- Slot: ad-hoc run requested by the user outside the schedule (not a planned slot; 11:00 chosen so as not to collide with the 12:00 slot).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** Persistent outperformance exists but is concentrated in
  (a) liquidity provision and latency (market makers, HFT), paid for by infrastructure,
  order flow and scale; (b) capacity-limited skill (Renaissance Medallion, some hedge funds)
  whose excess returns are not available to outsiders and decay with size (Berk-Green);
  (c) private or costly information (insiders, large fundamental teams, activists);
  (d) a few famous investors whose results are largely explained by known factor exposures plus
  cheap leverage (Buffett). Most apparent winners among funds and retail traders are
  explained by luck once multiple testing is accounted for (Fama-French 2010; base rates
  already in run 20261210T0300). A small private trader has none of (a) to (c). The genuine
  small-trader advantages are: no capacity limit (can trade microcaps and small markets),
  no benchmark or career risk (can hold unpopular positions for years), no forced redemptions,
  and Czech tax time test favouring patience. Expected: the capacity advantage is mostly eaten
  by trading costs of microcaps (anomalies concentrate where costs are highest), and the
  patience advantage pays mainly as a risk premium or better risk-adjusted return, not as a
  reliable return edge over an equity index at 1x. Expected verdict: there is no free edge;
  the realistic "small player advantages" are (1) low costs and tax efficiency of buy and hold
  itself, (2) a possible small, uncertain tilt (small-cap value or momentum, illiquid
  niches) held patiently, and (3) skill-based discretionary niches that require time and
  domain knowledge and do not scale to a bot.
- **Why this prior:** runs 20261210T0300, 20261215T0600 and 20261216T0300 (reviewed) found
  base rates of about 1 % persistent retail winners and no family with post-publication
  return edge; McLean-Pontiff publication decay; Grossman-Stiglitz equilibrium logic.
- **What would refute or change it:** (1) peer-reviewed evidence that a published,
  mechanical, retail-implementable strategy in small or illiquid markets earns net-of-cost
  returns above the index after publication; (2) evidence that individual investors who
  beat the market do so persistently with a rule-based (copyable) method, not luck;
  (3) evidence that small capacity (microcaps, small exchanges such as the Prague Stock
  Exchange, small crypto venues) leaves net edges that institutions cannot take and costs do
  not eat.
- **Search plan:** SPIVA scorecards and persistence reports (S&P), Fama-French 2010 luck vs
  skill, Barras-Scaillet-Wermers false discoveries, Berk-Green / Berk-van Binsbergen skill and
  capacity, Grossman-Stiglitz, studies of HFT profits (Baron-Brogaard-Hagströmer-Kirilenko,
  Aquilina-Budish-O'Neill latency arbitrage), market-maker filings (Virtu S-1), Medallion
  (Cornell 2020), Buffett's Alpha (Frazzini-Kabiller-Pedersen), insider-trading returns
  (Cohen-Malloy-Pomorski), individual investor skill (Coval-Hirshleifer-Shumway,
  Ivković-Sialm-Weisbenner), anomalies and trading costs (Novy-Marx-Velikov,
  Hou-Xue-Zhang, Chen-Velikov), limits to arbitrage and benchmarking (Shleifer-Vishny,
  Baker-Bradley-Wurgler), index effect decay. Searches for the opposite answer:
  "individual investors persistent outperformance", "microcap anomaly net of costs
  profitable", "small investor advantage capacity", "illiquid stocks premium after costs".

## TL;DR

People and firms that beat the market persistently do exist, but they rarely "know" more about
where prices go. They win through things a private bot cannot buy: being **faster** than the
next firm (HFT profits go to the fastest few, races are decided in microseconds) [#6, #7],
**standing on the other side** of everyone's trades and earning the bid/ask spread (Virtu: one
losing day in 1 238) [#8], **scarce skill that is capacity-limited** and is paid to the manager,
not to outside investors (Medallion capped at about USD 10 billion; mutual-fund skill shows up
as fund size and fees, net alpha about zero) [#5, #9], and **cheap leverage plus patience**
(Buffett: about 1.6x leverage financed by insurance float below the T-bill rate; alpha vanishes
after quality and low-beta factors) [#10]. Most other "winners" are luck: fund outperformance
persists no better than chance [#1, #2, #3]. Published edges shrink by about 58 % after
publication, and what is left lives in illiquid, costly stocks where trading costs eat it
[#11, #12]. A small trader does have real advantages (no benchmark or career risk, no forced
selling, no capacity limit, low fees, the Czech 3-year time test), but they favour **patient,
low-turnover** investing and buying in crises, not a fast bot. The devil's-advocate target
("no active approach beats buy and hold for this user") **survives for intraday and short-term
bots**, and is **weakened slightly** for slow, cost-aware tilts in less liquid stocks, which
remain untested for this user.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Before costs active investing is a zero-sum game (any winner's alpha is another active investor's loss); after costs it is negative-sum. Bootstrap tests on US funds 1984 to 2006: few funds earn enough to cover their costs; true skill appears only in the extreme tails before fees. | [1] | Abstract; introduction p. 1915 | peer-reviewed | high (with #2, #3) |
| 2 | Controlling for false discoveries, 75 % of US equity funds have zero alpha net of expenses; a significant share of skilled funds existed before 1996, "almost none by 2006". | [2] | Abstract | peer-reviewed | high (with #1, #3) |
| 3 | Persistence: only 4.5 % of above-median US large-cap funds of 2021 stayed above median every year to 2025, below the 6.25 % expected by chance; apart from small-cap funds, none of the 2021 top-quartile funds stayed top-quartile through 2025. Funds in the worst quartile are merged or closed most often (23 % vs 10 % for the top quartile within five years), which inflates the visible winners' share. | [3] | Summary, Report highlights (YE 2025) | primary (index provider statistics) | medium (review 2026-12-17: source not accessible for re-check) |
| 4 | Europe 2025: 71 % of euro-denominated active global equity funds underperformed the S&P World; 97 % of UK small-cap funds underperformed their benchmark; majority underperformance in 18 of 21 equity categories. | [4] | 2025 Highlights | primary | medium (one year only) |
| 5 | Mutual-fund managers do have skill (average fund extracts about USD 3.2 million a year from markets; differences persist up to 10 years), but investors move money to skilled funds until net alpha is about zero (3 bps a month equal-weighted, −1 bps value-weighted, neither significant). Skill is paid out as fund size and fees. | [5] | Abstract; introduction pp. 2-4 | working-paper (accepted JFE 2015 version not opened) | medium (with #2) |
| 6 | Among HFT firms, relative latency drives performance: the five fastest and especially the single fastest firm earn far higher revenues; the 90th-percentile HFT has a Sharpe ratio of 11.1 vs 1.61 at the median; revenue concentration did not fall over five years despite entry. Fast firms are not more accurate per trade, they catch more opportunities. | [6] | Abstract; pp. 6, 9, 18 | working-paper (JFQA 2019 version not opened) | medium (with #7) |
| 7 | Latency-arbitrage races (LSE, FCA message data): about 22 % of FTSE 100 volume is in races, the top 3 firms win about 55 % of races and the top 6 82 %; a race is worth about GBP 2; the fastest reaction is 29 microseconds; the prize is about USD 5 billion a year in global equities. | [7] | Summary of results pp. 8-9; section 4 | working-paper (FCA Occasional Paper) | medium (with #6) |
| 8 | Virtu (market maker) earns "small amounts of money" on bid/ask spreads over very large volumes, co-locates at exchanges, and had one losing trading day in 1 238 (2009 to 2013). | [8] | Prospectus summary, "Overview" | primary-old (SEC S-1, 2014) | medium |
| 9 | Medallion's reported annual returns above 60 % cannot be compounded literally; a size-and-profit estimate gives about 31.8 % a year before fees, "probably under 35 %". The fund has been capped at about USD 10 billion since 2010, consistent with a capacity limit. | [9] | Abstract; pp. 2, 6 | working-paper (arXiv) | low |
| 10 | Berkshire Hathaway 1976-2011: Sharpe ratio 0.76, 19.0 % a year above T-bills; its alpha becomes insignificant after controlling for low-beta (BAB) and quality (QMJ) factors; leverage about 1.6 to 1, insurance float cost 2.2 % a year, more than 3 points below the T-bill rate. | [10] | Abstract; pp. 6-7, 15 | working-paper (2013 draft; FAJ 2018 version not opened) | low |
| 11 | 97 published predictors: returns are 26 % lower out of sample and 58 % lower after publication; post-publication returns stay higher in portfolios concentrated in stocks with high idiosyncratic risk and low liquidity (costly to arbitrage). | [11] | Abstract | copy (of peer-reviewed JF 2016) | medium (with #12) |
| 12 | Net of effective spreads, post-publication decay and the modern trading era, the average anomaly earns about 8 bps a month, the strongest 10 to 20 bps. Predictability is much stronger in illiquid stocks, but there the spread "effectively wipes out the in-sample gross return"; information-diffusion anomalies need neglected, illiquid stocks and frequent trading. | [12] | Abstract; section 3.1 p. 17; appendix | working-paper (FEDS; JFQA 2023 version not opened) | medium (with #11, #13) |
| 13 | With a buy/hold spread most anomalies with turnover below 50 % a month keep significant net spreads; few higher-turnover ones do. Capacity falls with turnover: size and profitability absorb over USD 100 billion of new capital, momentum about USD 5 billion, the few profitable high-frequency anomalies "a few hundred million dollars". | [13] | Abstract; introduction pp. 3-4 | working-paper (author draft of RFS 2016) | medium (with #12) |
| 14 | Counter-evidence: some individual investors are persistently good. In a US discount broker 1990-1996, top-decile investors (first half) beat bottom-decile ones by about 8 % a year later; a long-short strategy on their buys earns 5 bps a day with one-week holding, zero with one-month holding. Not confined to small stocks or inside information. | [14] | Abstract; pp. 9-10 | working-paper (2005 draft; RAPS 2021 version not opened) | low |
| 15 | Benchmark-tied institutions are discouraged from holding low-beta, low-volatility stocks, a limit to arbitrage: 1968-2008, USD 1 in the lowest-volatility US quintile grew to USD 59.55, in the highest to USD 0.58, before transaction costs. | [15] | Abstract; pp. 1-3 | copy (of peer-reviewed FAJ 2011) | medium |
| 16 | Professional arbitrage is done by a few specialists with other people's capital; it can become ineffective in extreme circumstances when prices are far from fundamentals (investors withdraw money after losses). | [16] | Abstract | copy (of peer-reviewed JF 1997) | medium |
| 17 | A widely known, mechanical event edge disappeared: the abnormal return of an S&P 500 addition fell from 7.4 % in the 1990s to under 1 % in the last decade; deletions to 0.1 % in 2010-2020. | [17] | Abstract | working-paper (HBS 2024 draft of JF 2025) | low |
| 18 | Prague Stock Exchange 2025: shares traded on average CZK 671.84 million a day; 19 share issues on Prime and Standard, 12 on Start, 31 on the Free Market. PX-START (small companies) fell from 1 447.02 (2023) to 1 180.23 (2025) while PX rose from 1 414.02 to 2 685.65. | [18] | Výroční zpráva 2025, p. 5 (Klíčové údaje), p. 9 | primary | high (facts); the index comparison is two years only |

Every row has its excerpt in `data/sources.md`.

## Analysis

### Who beats the market, and what they have that the user does not

The arithmetic comes first [#1]: before costs, the average active euro is the market, so every
euro of outperformance is someone else's underperformance. The question "who beats the market"
is therefore "who wins from whom, and with what weapon". The evidence sorts the persistent
winners into five groups.

1. **Speed (HFT and latency arbitrage).** Profits go to whoever is *faster than the next
   firm*, not to whoever predicts better [#6]. Races last tens of microseconds and the top six
   firms win most of them [#7]. A retail bot at a broker 10 to 100 milliseconds away from the
   exchange is a thousand times too slow and is, statistically, the counterparty that pays the
   latency tax. **Not available to the user** (high confidence that it is out of reach; the cost
   of co-location and direct exchange membership is not in scope).
2. **Market making and order flow.** Virtu's record (one losing day in five years) [#8] is
   not forecasting; it is earning the spread on huge volume with strict risk limits. EU payment
   for order flow is banned since July 2026 (INDEX, run 20261211T1500), but market makers still
   earn the spread that the user pays. **Not available to the user** in any meaningful size;
   the user is on the paying side of the spread.
3. **Scarce skill with a capacity limit.** Skill exists [#5] and some quant funds are
   extraordinary [#9], but skill is limited in how much capital it can use. Medallion stays
   capped and returns outside money; mutual funds with skill grow until the investor's net alpha
   is zero [#5]. The skilled manager keeps the rent. Thousands of researchers, proprietary data
   and decades of infrastructure are behind these numbers. **Not reproducible** by one person
   with public data; a published method would decay [#11].
4. **Cheap leverage, patience and factor tilts.** Buffett's record is explained by holding
   cheap, safe, quality stocks at about 1.6x leverage financed below the risk-free rate [#10].
   The ingredients are now known factors; the part the user cannot copy is leverage costing
   3 points below T-bills and permanent capital that never has to sell. The user's limit of 1x
   leverage (DECISIONS) removes the main return engine; the factor tilt part is available through
   ETFs but earns no reliable *return* premium over equities at 1x (run 20261215T0600, reviewed).
5. **Private or costly information.** Insiders, activists and large fundamental teams. This
   run did not open a source on insider-trading returns (lead listed below); trading on inside
   information is illegal for the user anyway.

Everyone else who appears to win is mostly **luck seen through survivorship**: fund winners
repeat less often than coin flips would [#3], losers are merged away [#3], and false-discovery
methods find almost no skilled funds after 2006 [#2]. With millions of traders, thousands will
show ten-year records by chance; the earlier base-rate run found under 1 % of day traders
persistently profitable (run 20261210T0300, reviewed).

So the honest answer to "what do they know that we don't" is: **mostly nothing that can be
written down; they own speed, order flow, capacity-limited teams, cheap leverage, or
information, or they are lucky.** What can be written down (published anomalies) loses more
than half of its return after publication [#11], and the net expected return of the average
documented anomaly is about 8 bps a month [#12].

### Does a small private trader have an edge of its own? (devil's advocate)

The steelman for the small trader rests on four real structural advantages:

- **No capacity limit.** A fund must deploy hundreds of millions; the user deploys about
  USD 46 000 at most (1 000 000 CZK at an assumed 21.7 CZK/USD, own figure, `data/calc.md`).
  But the capacity of even the smallest profitable anomaly families is "a few hundred million
  dollars" [#13], so funds already harvest them. A niche too small for any fund needs a capacity
  well below about USD 1 to 10 million, which in practice means microcaps, the Prague Start and
  Free markets, or small crypto tokens. Exactly there, predictability is strongest *and* the
  spread wipes out the gross return [#12]; the Prague Start index fell 18 % in 2023-2025 while
  PX nearly doubled [#18], a reminder that "small and neglected" is not the same as "mispriced in
  your favour". **Verdict: real advantage, but no evidence it pays net of costs; untested.**
- **No benchmark or career risk.** Institutions benchmarked to cap-weighted indices avoid
  low-volatility stocks [#15] and cannot hold losing contrarian positions for long [#16]. A
  private investor can. This is the most credible small-player advantage, but the evidence
  shows better *risk-adjusted* returns (and, at 1x, similar or lower raw returns), so it fits
  the "complement" category, not "beat buy and hold in return" (consistent with run
  20261215T0600). The figures in #15 exclude costs.
- **No forced selling.** Arbitrage fails in crises because professionals' investors pull money
  [#16]. A private investor with stable income can buy when others must sell; the user said he
  would buy more in a crash (U-11). The return from this is the equity premium itself plus
  rebalancing, i.e. it strengthens buy and hold, not a separate bot.
- **Low turnover and Czech tax.** Low-turnover anomalies are the ones that survive costs
  [#13], and holdings kept over 3 years are tax-exempt for a Czech natural person (DECISIONS D7).
  Both favour slow strategies. A bot that trades daily pays costs and 15 % tax every year.

Strongest counter-evidence to the target: Coval, Hirshleifer and Shumway [#14] show a minority
of individual investors with persistent, non-insider skill. But their edge lasts about a week,
needs both long and short legs, comes from 1990-1996 data before decimalisation and before HFT,
and the long-short strategy used to measure it is not a retail-implementable rule. It shows that
discretionary skill can exist, not that a mechanical bot can copy it.

**Does the target survive?** For intraday and short-horizon bots: **yes**, more firmly than
before, because the winners there are identified (speed, spread, order flow) and the user has
none of their weapons. For slow, low-turnover, cost-aware tilts (value, profitability, low
volatility, possibly momentum) in less liquid European stocks: the target is **weakened
slightly**: this is the only area where theory (limits to arbitrage, benchmarking) and some
evidence (net spreads of low-turnover anomalies [#13]) point to a possible small-player edge,
but the net average is tiny [#12], the evidence is mostly long-short US data, and no source
shows a long-only, 1x version beating the index in return after costs and Czech tax.

### Strategy evidence checklist (PROTOCOL 4.4)

Not applicable: this run assesses who wins and why, not a specific strategy, so no `--project`
or scenario grid was run. The candidate the run points to (a slow cost-aware tilt) is proposed
as a new question below and must pass 4.4 in its own run.

### Counter-arguments and limitations

- Most fund evidence is US; Europe confirms only for one year [#4].
- Several key papers were read in working-paper or third-party-copy form (#5, #6, #10, #11,
  #12, #13, #14, #15, #16, #17); confidence is capped accordingly.
- Hedge funds and proprietary traders (outside SPIVA) were covered only through Medallion,
  HFT and Buffett; a broad hedge-fund persistence study was not opened.
- "Information" winners (insiders, activists) were not covered by an opened source.
- The capacity threshold of about USD 1 to 10 million for a "fund-free" niche is my inference,
  not a measured figure.

### Deviations from the pre-registration

None material. The prior was confirmed. One refinement: capacity is less of a small-player
advantage than expected, because even high-turnover anomaly capacity (hundreds of millions)
is far above fund minimums; the real gap is only in micro niches where costs dominate.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #7 race concentration and size | [7] raw PDF text, summary of results | Matches: "top 3 firms win about 55% of races", "about 22% of daily trading volume", "about 2GBP" | None |
| #12 average anomaly 8 bps; illiquid spreads wipe gross return | [12] raw PDF text, abstract and p. 17 | Matches the FEDS 2020 wording; the JFQA 2023 version (4 bps, per search snippet only) was not opened, so the table keeps 8 bps | Noted the version in the evidence type |
| #3 persistence below chance | [3] official page re-read in browser | Matches: 4.5 % vs 6.25 % expected, 23 % vs 10 % merged or liquidated | None |

Extra search for evidence against the conclusion: individual-investor skill (found [14],
included as counter-evidence) and anomaly profitability net of costs (found [13], included as the
steelman). Neither shows a long-only, retail, mechanical edge over the index after costs.
Confidence caps checked against PROTOCOL 4.3: rows resting on working papers alone are low,
those with independent agreement medium; #1 to #3 high together.

## Implications for EvilTrade

- **D1 (active vs passive):** strengthens "no intraday or short-horizon bot beats buy and hold
  in return" by naming *why*: those profits go to speed, spread and order flow. Medium / high.
- **D3 (strategy direction):** the only small-player-specific edges are patience, no benchmark,
  no forced selling, low turnover and the tax time test. If a bot is still wanted, the research
  should look at **slow, cost-aware tilts and crisis rebalancing**, not faster trading. This is
  a proposal for the review, not a decision.
- Benchmark comparison: not run (no strategy assessed).
- Questions for the user: None from this run (the direction question is for the review and the
  conversation already under way).


## Review note (2026-12-17, daily review 20261217T2100)

Row 3 (SPIVA U.S. Persistence Scorecard YE 2025) could not be re-opened by the review: spglobal.com answered every request with "Security Controls Triggered" (curl and headless Chromium). The quote archive excerpt is kept, but under PROTOCOL 7 step 3 the row is lowered from high to medium. Rows 1 and 2 were re-opened and confirmed; the conclusion (fund outperformance persists no better than chance) does not depend on row 3 alone.

## Open questions

- 2026-12-17 | 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge | Strategies | D1, D3 | P2 | Pre-registered test of a slow, cost-aware long-only tilt (value + profitability, optionally momentum, buy/hold spread per Novy-Marx-Velikov) in European small and mid caps, single stocks held mostly over 3 years (tax-exempt) vs buy and hold VWCE, at 250 000 to 1 000 000 CZK after costs and Czech tax: does it beat in return, or only in risk-adjusted terms?
- 2026-12-17 | 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge | Strategies | D1, D6 | P2 | "Buy when others must sell": does a pre-registered crisis-rebalancing rule (cash or bond sleeve deployed after index drawdowns of 20 % / 30 %) beat 100 % buy and hold in return over long samples (US from 1926, MSCI World from 1970), net of the sleeve's lower return? Relates to U-11 and to run 20261214T1800.
- 2026-12-17 | 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge | Strategies | D1 | P3 | Public insider signal: does following EU MAR Art. 19 managers' purchases in European small caps earn net excess returns after publication and costs (peer-reviewed or regulator evidence after 2016)?
- 2026-12-17 | 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge | Strategies | D1 | P3 | Prague Stock Exchange and small CEE markets: is there peer-reviewed evidence of exploitable mispricing (momentum, post-earnings drift, dividend effects) net of actual spreads for orders of 50 000 to 1 000 000 CZK, and is the data available free?

## Sources

1. Fama, E. F., French, K. R. (2010). Luck versus Skill in the Cross-Section of Mutual Fund Returns. Journal of Finance 65(5). Copy on a Dartmouth Tuck course site: https://mba.tuck.dartmouth.edu/bespeneckbo/default/AFA611-Eckbo%20web%20site/AFA611-S8C-FamaFrench-LuckvSkill-JF10.pdf (original DOI 10.1111/j.1540-6261.2010.01598.x). Accessed 2026-12-17. Third-party copy (published version, journal header visible); full text.
2. Barras, L., Scaillet, O., Wermers, R. (2010). False Discoveries in Mutual Fund Performance. Journal of Finance 65(1). Author's page: https://terpconnect.umd.edu/~wermers/FDR_published.pdf. Accessed 2026-12-17. Full text.
3. S&P Dow Jones Indices (7 May 2026). U.S. Persistence Scorecard Year-End 2025. https://www.spglobal.com/spdji/en/spiva/article/us-persistence-scorecard/. Accessed 2026-12-17. Official page (summary; full PDF not extracted).
4. S&P Dow Jones Indices (19 Mar 2026). SPIVA Europe Year-End 2025. https://www.spglobal.com/spdji/en/spiva/article/spiva-europe-year-end-2025/. Accessed 2026-12-17. Official page (summary; long-horizon tables in the PDF not extracted).
5. Berk, J. B., van Binsbergen, J. H. Measuring Skill in the Mutual Fund Industry (working paper, Rodney L. White Center 17-14; published JFE 118(1), 2015). https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/17.14.VanBinsbergen.pdf. Accessed 2026-12-17. Full text.
6. Baron, M., Brogaard, J., Hagströmer, B., Kirilenko, A. (2017). Risk and Return in High-Frequency Trading. CityU GRU WP 2017-018 (published JFQA 54(3), 2019). https://www.cb.cityu.edu.hk/ef/doc/GRU/WPS/GRU%232017-018%20Baron%20et%20al.pdf. Accessed 2026-12-17. Full text.
7. Aquilina, M., Budish, E., O'Neill, P. (Jan 2020). Quantifying the High-Frequency Trading "Arms Race". FCA Occasional Paper 50. https://www.fca.org.uk/publication/occasional-papers/occasional-paper-50.pdf. Accessed 2026-12-17. Full text.
8. Virtu Financial, Inc. (2014). Form S-1 Registration Statement. https://www.sec.gov/Archives/edgar/data/1592386/000104746914002070/a2218589zs-1.htm. Accessed 2026-12-17 (built-in browser, raw page text). Official page.
9. Guo, S., Liu, Q. Is the annualized compounded return of Medallion over 35%? arXiv 2405.10917v2. https://arxiv.org/pdf/2405.10917v2. Accessed 2026-12-17. Full text.
10. Frazzini, A., Kabiller, D., Pedersen, L. H. Buffett's Alpha (draft 21 Nov 2013; published FAJ 2018). Author's page: https://pages.stern.nyu.edu/~lpederse/papers/BuffettsAlpha.pdf. Accessed 2026-12-17. Full text.
11. McLean, R. D., Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance 71(1). Copy: https://www.gwern.net/doc/economics/2016-mclean.pdf (original DOI 10.1111/jofi.12365); 2013 working paper also opened at https://ivey.uwo.ca/media/3775549/pontiff.pdf. Accessed 2026-12-17. Third-party copy (journal header visible); full text.
12. Chen, A. Y., Velikov, M. (2020). Zeroing in on the Expected Returns of Anomalies. FEDS 2020-039, Federal Reserve Board. https://www.federalreserve.gov/econres/feds/files/2020039pap.pdf. Accessed 2026-12-17. Full text.
13. Novy-Marx, R., Velikov, M. A Taxonomy of Anomalies and their Trading Costs (author draft Aug 2015; published RFS 29(1), 2016). https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf. Accessed 2026-12-17. Full text.
14. Coval, J. D., Hirshleifer, D. A., Shumway, T. Can Individual Investors Beat the Market? (Sept 2005 working paper; published RAPS 11(3), 2021). Author's page: https://sites.uci.edu/dhirshle/files/2019/06/Can-individual-investor-beat-the-market_0718_CHS.pdf. Accessed 2026-12-17. Full text.
15. Baker, M., Bradley, B., Wurgler, J. (2011). Benchmarks as Limits to Arbitrage: Understanding the Low-Volatility Anomaly. Financial Analysts Journal 67(1). Copy at UCLA Anderson: https://anderson.ucla.edu/document/77984 (original https://rpc.cfainstitute.org/research/financial-analysts-journal/2011/benchmarks-as-limits-to-arbitrage-understanding-the-low-volatility-anomaly). Accessed 2026-12-17. Third-party copy (FAJ ahead-of-print header); full text.
16. Shleifer, A., Vishny, R. W. (1997). The Limits of Arbitrage. Journal of Finance 52(1). Copy: https://ms.mcmaster.ca/%7Egrasselli/ShleiferVishny97.pdf (JSTOR scan). Accessed 2026-12-17. Third-party copy; full text.
17. Greenwood, R., Sammon, M. The Disappearing Index Effect (March 2024 draft; published JF 80(2), 2025). Harvard DASH: https://dash.harvard.edu/server/api/core/bitstreams/a6521969-9113-4987-a523-c66fa908d420/content. Accessed 2026-12-17. Full text.
18. Burza cenných papírů Praha, a.s. Výroční zpráva 2025. https://www.pse.cz/userfiles/annual_reports/2025-BCPP-Annual-Report-CZ.pdf. Accessed 2026-12-17. Full text.

Leads not accessed: SPIVA Europe Year-End 2025 full PDF (long-horizon tables; blocked for
scripted download); Grossman and Stiglitz (1980), On the Impossibility of Informationally
Efficient Markets (JSTOR); Ivković, Sialm, Weisbenner (2008), Portfolio Concentration and the
Performance of Individual Investors (Ivey copy returned an error page); Cornell (2020), Medallion
Fund: the Ultimate Counterexample? (SSRN); Cohen, Malloy, Pomorski (2012), Decoding Inside
Information; Chen and Velikov JFQA 2023 published version.
