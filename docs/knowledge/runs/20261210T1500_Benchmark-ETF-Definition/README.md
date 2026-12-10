# Benchmark ETF definition: fund, broker and verified cost and tax parameters

- Run: 20261210T1500_Benchmark-ETF-Definition
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-006 (also touches Q-030, Q-031 and the DIP Inbox line)   Decisions: D1
- Research question: Which specific accumulating global equity UCITS ETF and which broker should `BENCHMARK.md` use for a Czech investor, and what are the verified values of its cost and tax parameters?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** The benchmark should be a physically replicating,
  accumulating, Ireland-domiciled UCITS ETF on a broad developed-world or all-world index,
  for example iShares Core MSCI World (IE00B4L5Y983, TER about 0.20 %) or Vanguard FTSE
  All-World Acc (IE00BK5BQT80, TER about 0.19-0.22 %), or a cheaper S&P 500 tracker (TER about
  0.07 %). Expected verified parameters: TER 0.07 % to 0.22 %, tracking difference close to or
  slightly better than the TER for Irish funds (US dividend withholding tax 15 % under the
  Ireland-US treaty is already inside the index return net of WHT), traded on Xetra in EUR.
  Broker: Trading 212 (0 % commission, 0.15 % FX on deposit/withdrawal) for the test account,
  as the 09:00 run suggested (unreviewed, run 20261210T0900_Broker-Costs-API). Tax: an
  accumulating fund pays no distributions, so no Czech tax arises before sale; gains are exempt
  after the 3-year time test or under the 100 000 CZK yearly gross proceeds limit (unreviewed,
  run 20261210T0600_CZ-Tax-Trading-Gains). The DIP is expected to improve the benchmark only
  through a deduction that needs taxable income and a long lock-in, so it should be an optional
  variant, not the default.
- **Why this prior:** general knowledge of the European ETF market and of the two earlier runs
  today. All-world (including emerging markets) is the most neutral "market" benchmark; MSCI
  World is the most traded. The S&P 500 is cheaper but concentrated in one country.
- **What would refute or change it:** (a) factsheets/KIDs showing TERs or tracking differences
  outside 0.07 % to 0.25 %; (b) the chosen fund not available at Trading 212 or not available
  fractionally / in EUR; (c) evidence that tracking difference is materially worse than TER
  (would make TER the wrong parameter); (d) a Czech rule that taxes accumulating funds yearly
  (deemed distribution) or treats foreign funds differently; (e) a broker with lower all-in
  holding cost for a buy-and-hold position at 2 000 to 100 000 CZK (for example a Czech
  provider with CZK-denominated ETF and no FX cost); (f) evidence that a single fund name is
  a poor benchmark (e.g. index choice changes the 10-year result by several percent a year),
  which would argue for stating the index rather than a fund.
- **Search plan:** fund providers' product pages, factsheets and KIDs (iShares, Vanguard, SPDR,
  Xtrackers, Amundi, Invesco) for TER, domicile, replication, listing, fund size; index
  providers' (MSCI, FTSE Russell) factsheets for index composition and history; Trading 212
  instrument availability and fee pages; Czech law (zakonyprolidi.cz, Act 586/1992, s. 4, s. 8,
  s. 10, s. 15 on DIP) and financnisprava.gov.cz for accumulating-fund taxation and DIP rules;
  ESMA/academic material on tracking difference versus TER. Key terms: "IE00B4L5Y983 factsheet",
  "IE00BK5BQT80 KID", "tracking difference ETF TER study", "dlouhodobý investiční produkt
  odpočet", "akumulační ETF zdanění fyzická osoba". **Opposite-answer searches:** "tracking
  difference worse than TER ETF" and "synthetic swap ETF outperforms physical S&P 500" (could
  argue for a different fund type), "accumulating fund taxation deemed income" for any Czech
  yearly taxation, and evidence that a cheaper/all-in Czech product (DIP with a Czech broker)
  beats the default.
