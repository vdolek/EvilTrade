# Crisis-rebalancing sleeve: does "buy when others must sell" beat buy and hold?

- Run: 20261220T0900_Crisis-Rebalancing-Sleeve
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-157   Decisions: D1 (passive part), D6, U-11
- Research question: Does a pre-registered "buy when others must sell" rule (a cash or bond sleeve deployed into the index after drawdowns of 20 % / 30 %, rebuilt afterwards) beat 100 % buy and hold in return after costs and Czech tax over long samples, net of the sleeve's lower return?
- Devil's advocate: no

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
