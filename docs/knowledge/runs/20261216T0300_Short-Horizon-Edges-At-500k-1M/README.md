# Short-horizon edges at 250 000 to 1 000 000 CZK

- Run: 20261216T0300_Short-Horizon-Edges-At-500k-1M
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Inbox P1 (direction change 2, "which strategies of any horizon"), Q-106, Q-107   Decisions: D1, D3
- Research question: At 250 000 to 1 000 000 CZK with IBKR micro and mini futures costs (about 2 to 3 bps per round trip, several markets in parallel, leverage at most 1x), does any intraday or swing strategy have independent, post-publication, net-of-cost evidence of beating buy and hold in return after Czech tax, and does the larger account change the "edge below cost" verdict of run 20261215T0300?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** No. No intraday or swing (2 to 250 round trips a year) rule
  on liquid futures has independent, post-publication, net-of-cost evidence that it beats a
  buy-and-hold equity index **in return** at leverage of at most 1x. The larger account changes
  three things only: (a) a 1x position can be built from several micro contracts without the
  lumpiness of one contract, (b) several markets can run in parallel (more independent bets,
  higher Sharpe ratio of a diversified book), (c) fixed costs (market data, minimums) become
  negligible. It does **not** lower the cost per round trip in bps, and it does not create an
  edge. The "edge below cost" verdict of run 20261215T0300 stands. A second structural reason
  is expected: at 1x, a rule that is in the market only part of the day (or long and short)
  gives up most of the equity premium that buy and hold collects, so it must earn more per hour
  in the market than the index earns per hour held; diversification across markets raises the
  Sharpe ratio but not the return at 1x notional, unless volatility is targeted above the
  index (not allowed at 1x for low-volatility markets like bonds).
- **Why this prior:** run 20261215T0300 (reviewed) found last-half-hour momentum's in-sample
  edge equal to its 2 to 3 bps cost and its out-of-sample predictability gone; run
  20261215T0600 (reviewed) found no family with a post-publication return edge over equities;
  McLean and Pontiff show 58 % post-publication decay; costs per round trip do not fall with
  account size at IBKR (per-contract commissions).
- **What would refute or change it:** (1) a peer-reviewed or several consistent working papers
  showing an intraday or swing rule on index, rate, commodity or FX futures with net-of-cost
  out-of-sample returns after 2015 above about 2 to 4 bps per round trip and an annual net
  return at 1x above the equity index; Q-106 (Aleti, Bollerslev and Siggaard 2025) or Q-107
  (Rosa 2022 thresholded signal) holding after 2020 would be the most likely candidates;
  (2) evidence of a calendar or event effect (overnight drift, FOMC pre-announcement drift,
  turn of the month) that persists after publication and can be traded with micro futures at
  1x while also keeping most of the equity premium; (3) evidence that capacity or cost really
  improves between 100 000 and 1 000 000 CZK (for example tiered commissions or exchange fee
  rebates at retail volume). Base-rate evidence (futures day-trader statistics) could only
  strengthen the prior.
- **Search plan:**
  - Kinds of sources: peer-reviewed journals (JFE, RFS, JF, JFQA, Management Science, J. Futures
    Markets, JBF), NBER/SSRN/arXiv working papers on author or institution pages, regulator
    statistics (CFTC, ESMA, AMF, Brazilian CVM) on retail futures traders, IBKR and CME/Eurex
    fee pages and contract specifications.
  - Key terms: "intraday momentum" futures out-of-sample transaction costs; "factor zoo"
    intraday predictability Aleti Bollerslev Siggaard; Rosa intraday momentum thresholds;
    "overnight drift" Boyarchenko Larsen Whelan; FOMC pre-announcement drift post-publication;
    short-term reversal futures; "time series momentum" short horizon / weekly; intraday
    momentum international markets (Li Sakkas Urquhart, Elaut Frömmel Lampaert); day traders
    futures Brazil (Chague De-Losso Giovannetti), Taiwan futures day traders; IBKR tiered
    futures volume tiers; CME micro contract fees.
  - Searches for the opposite answer: "profitable intraday strategy futures after transaction
    costs out of sample 2024", "intraday momentum persists after publication", "overnight drift
    still exists 2024", "machine learning intraday futures net returns positive".
  - Calculations: `tools/benchmark.py --grid` and `--project` at 250 000, 500 000 and
    1 000 000 CZK with derivatives tax (`--active-small-sales-exemption 0`) for any candidate
    that remains, and a break-even in bps per round trip. No own backtest is planned in this
    run (no intraday data in the repository yet; the 06:00 and 12:00 runs build data and
    harness); if one is done after all it will be logged in `trials.md` and reported as a
    deviation.
