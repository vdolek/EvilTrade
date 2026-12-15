# Crypto edges after retail fees at MiCA venues and full Czech tax

- Run: 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax
- Status: in progress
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
