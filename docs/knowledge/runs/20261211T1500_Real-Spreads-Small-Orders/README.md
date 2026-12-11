# Real spreads and execution cost of small ETF orders at Trading 212, XTB and IBKR

- Run: 20261211T1500_Real-Spreads-Small-Orders
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-015, Q-030   Decisions: D4, D2, D1
- Research question: What is the realistic effective spread and slippage of a 2 000 to 50 000 CZK order in a liquid UCITS ETF such as VWCE at Trading 212, XTB and IBKR, against the Xetra quote, and how does EU order routing and the payment-for-order-flow ban affect it?
- Devil's advocate: no
- Length note: about 3 200 words from TL;DR to Open questions, mostly tables. Not split: routing, reference spread and the benchmark effect answer one parameter question together.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Routing: Trading 212 executes client orders mainly as principal through its own
     systematic internaliser (SI), pricing against a reference exchange (run 1200 found this for
     API orders; expected to hold for all Invest orders). XTB also acts as principal / SI for
     its "stocks and ETFs" (OMI) orders or routes to a liquidity provider. IBKR routes as agent
     to exchanges (Xetra, gettex, Tradegate, etc.) via its SmartRouting. Expected confidence
     high for the policy wording, medium for what it means in practice.
  2. Quoted spread of VWCE on Xetra in continuous trading is of the order of 2 to 10 bps
     (half spread 1 to 5 bps) for small orders; small orders (EUR 80 to 2 000) are well inside
     the displayed depth, so price impact is about 0 and the effective cost is close to half
     the quoted spread, plus any markup by the internaliser. Outside Xetra hours (e.g. 07:00
     to 09:00 or after 17:30 CET at 24-hour venues) spreads are several times wider.
  3. Realistic half spread per side for VWCE-size orders: Xetra/IBKR 0.02 % to 0.05 %;
     Trading 212 and XTB 0.03 % to 0.10 % (internaliser, possible markup, unmeasured);
     therefore the BENCHMARK.md placeholder of 0.05 % is plausible as a base value, and
     0.10 % is a reasonable pessimistic value for the strategy side. Confidence low to medium,
     because no broker publishes its own fill statistics per instrument (RTS 28 reports were
     abolished).
  4. PFOF ban: MiFIR Art. 39a applies EU-wide from 2026 (Member State exemptions end
     30 June 2026). It removes a rebate channel, but SI execution by the broker itself is not
     PFOF, so it does not by itself narrow Trading 212's or XTB's spread.
  5. Academic evidence: studies of German neobroker / PFOF venue execution find small but
     positive extra costs versus the best exchange (a few bps for liquid instruments), not
     tens of bps.
- Why this prior: run 1200 (unreviewed) found that Trading 212 API orders go through its SI
  and its API Terms warn of "wider spreads"; run 1500 (reviewed) found the Xetra liquidity
  measure of 3.9 bps round trip for EUR 100k orders in the 20 most liquid ETFs; run 0900
  (reviewed) found the PFOF ban and the AFM 2022 finding of worse prices on PFOF venues;
  run 1800 cited a JF 2025 study with 7 to 46 bps round-trip execution cost differences across
  US brokers. General knowledge of European ETF market structure (on-exchange spreads are
  narrow; most volume is OTC/RFQ).
- What would refute or change it: an official broker document or regulator study showing
  a systematic markup above 10 bps per side for liquid ETFs at Trading 212 or XTB (would make
  0.05 % optimistic and widen every break-even); evidence that VWCE's Xetra quoted spread
  for small orders is above 10 bps per side; evidence that Trading 212 routes to exchanges as
  agent (would make Xetra spread the right parameter); evidence that the PFOF ban changed
  Trading 212's or XTB's execution model or fees; or an independent measurement of
  neobroker fills that shows a much smaller or much larger gap.
- Search plan:
  - Broker primary documents: Trading 212 Order Execution Policy (CY and other entities),
    best-execution / top-5-venue disclosures, Terms; XTB Order Execution Policy and
    "Best execution" / client categorisation documents, XTB price list (OMI); IBKR Ireland
    Order Execution Policy and SmartRouting / Best Execution disclosures, IBKR venue
    statistics.
  - Exchange data: Deutsche Börse / Xetra liquidity measure (XLM) and ETF statistics for
    VWCE (IE00BK5BQT80), Xetra spread statistics, Börse Frankfurt or gettex ETF spread data,
    Vanguard or iShares "how to trade ETFs" spread data.
  - Regulators and law: MiFIR Art. 39a and its application date (EUR-Lex, Regulation (EU)
    2024/791), ESMA statements on PFOF and on SIs, BaFin and AFM studies of retail execution
    quality and PFOF, ESMA's report on RTS 28 abolition, ESMA cost-and-charges data.
  - Academic: peer-reviewed or working papers on execution quality of German / EU neobrokers
    and PFOF (e.g. studies of Trade Republic / Scalable / Lang & Schwarz / gettex), on ETF
    liquidity and spreads in Europe, and on retail execution costs (Schwarz et al. JF 2025).
  - Counter-evidence searches: (a) "neobroker execution quality worse than exchange" and
    "PFOF price improvement Germany" (for the opposite answer: neobroker fills may be equal
    to or better than Xetra); (b) "Trading 212 spread markup" in regulator material; (c)
    evidence that Xetra spreads for small retail ETF orders are much wider than 5 bps.

## TL;DR
For a liquid UCITS ETF such as VWCE the bid-ask spread is no longer a meaningful cost for this
user: the Xetra liquidity measure for VWCE was 2.14 to 3.58 bps per round trip in 2026 (2.18 bps
in October), i.e. about 0.01 % to 0.02 % per side, and Trading 212's own execution policy says
its internaliser fills at a price "no worse than" the best bid/ask of the reference exchange and
applies no additional spread (#1, #2, #12). Regulator and academic studies of EU retail
execution find extra costs of about 1 to 12 bps per trade relative to reference markets, the
upper end on payment-for-order-flow venues, which are banned EU-wide since 1 July 2026
(#10, #11, #14, #17). The real cost driver is currency conversion: on a CZK account the
0.15 % FX fee per side is 5 to 15 times the measured spread, so the break-even at 12 round trips
falls only from 8.0 % to 7.3 % when the 0.05 % placeholder spread is replaced by 0.02 %, but sits
at 10.9 % with per-trade FX (#18). Recommended parameters: strategy half-spread 0.02 % base,
0.05 % pessimistic; benchmark 0.01 % (#19).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Trading 212 Markets Ltd (CySEC entity): orders executed through its systematic internaliser (SI) come "from its own inventory" and are matched on the reference exchange's best bid and ask; "any client order executed through Trading 212's SI will be filled at a price no worse than these levels". Policy last updated 08.10.2026. | [1] | cl. 10.3, p. 7; closing note | primary | high |
| 2 | Trading 212: "We do not charge commission or apply an additional spread when executing Share Dealing Orders"; FX conversion costs apply when the instrument's currency differs from the deposit currency. | [1] | cl. 17.3, p. 13 | primary | high |
| 3 | Trading 212 "always executes Fractional Share Orders either through Trading 212 IE or its own Systematic Internaliser"; whole-share orders may be routed as agent (indicative venues: its two SIs, Interactive Brokers Ireland, J.P. Morgan SE). | [1] | cl. 14.1, 10.1, 11.2 | primary | high |
| 4 | Trading 212 states it "does not engage in Payment for Order Flow (PFOF)". | [1] | cl. 13.2 | primary | high |
| 5 | XTB S.A. (policy dated 05/01/2026, French-language version): XTB acts as counterparty, as an SI, for OMI (exchange-traded shares and ETFs); as SI it executes only market orders; outside continuous trading it does not act as SI and routes to a regulated market; otherwise orders go to KBC Bank N.V. as executing broker. | [2] | Gen. provisions G; Part II cl. 2.1, 4.3 to 4.7 | primary (applies to the Czech branch by inference, [4]) | medium |
| 6 | The Czech-language XTB execution policy on xtb.com/cz is dated 5 June 2018 and says OMI orders are executed on organised markets via KBC Securities NV, with ETFs only on NYSE, NASDAQ and NYSE ARCA. The Czech page is outdated relative to [2]. | [3] | heading; Part II cl. 2.1, 4.1 to 4.3 | primary-old | medium |
| 7 | Interactive Brokers Ireland (IBIE) routes as agent: SmartRouting directs orders "to the venue offering the best total consideration or the best price"; for retail clients best execution is judged by total consideration. | [5] | "Approach to Smart Routing" | primary (page undated) | medium |
| 8 | IBKR spot currency conversion: 0.20 basis point of trade value (tier up to USD 1 bn a month), minimum USD 2.00 per order. | [6] | "Spot Currencies" table | primary | high |
| 9 | MiFIR Art. 39a: firms acting for retail clients "shall not receive any fee, commission or non-monetary benefit from any third party" for routing orders to a venue; Member States could exempt their firms "until 30 June 2026". | [7] | Art. 39a(1), (2) | primary | high |
| 10 | BaFin (22/07/2026): the PFOF ban applies in Germany since 1 July 2026 (Germany used the exemption until 30 June 2026); execution on own account as SI or market maker stays permitted but must meet price-quality and MiFID II best-execution requirements. | [8], [9] | [8] news text; [9] section 3.1.1, p. 5 | primary | high |
| 11 | Xetra Liquidity Measure (implicit cost incl. spread and impact, EUR 100 000 round trip) for VWCE: 2.18 bps in October 2026; between 2.14 and 3.58 bps in every month January to October 2026 (EUNL 1.68 to 3.19). VWCE had EUR 1 121.7 m Xetra order-book turnover in October 2026 (rank 2 of 3 192 ETFs). | [10] | "Exchange Traded Funds" sheet, VWCE and EUNL rows, XLM column; monthly files Jan to Oct 2026 | primary | high |
| 12 | VWCE intraday XLM in October 2026 ranged 2.01 to 2.38 bps per half-hour slot between 09:00 and 17:30, highest at the open (2.37) and around the US open (2.38). | [10] | "iXLM ETF" sheet, VWCE row | primary | high |
| 13 | Small orders have no market impact at the top of the book, so their half-spread is at most about XLM / 2: 0.011 % to 0.018 % per side for VWCE in 2026. | own, from #11 | `data/xetra_xlm_2026.txt` | own (recomputes primary inputs) | low |
| 14 | AFM (Dutch shares, 2022): on two PFOF venues retail trades were worse than the reference range in 68-72 % and 81-83 % of cases, by 4.80 and 11.5 bps per transaction; on a non-PFOF venue 0.8 bps; for one low-cost investment firm 1.38 bps. | [11] | Summary p. 3; section 3, pp. 8-12 | primary-old | medium |
| 15 | US, 85 000 simultaneous market orders: "the mean account-level round-trip cost ranges from 0.07% to 0.46%, excluding any commissions", driven by wholesalers' different prices to different brokers, not by PFOF. | [12] | Abstract | abstract (peer-reviewed, JF 2025) | medium |
| 16 | Trade Republic (German PFOF neobroker, 2021 data, study commissioned by the broker): 21.1 % of trades better than Xetra, 0.8 % worse; average price advantage 0.52 EUR per 1 000 EUR traded (0.052 %). | [13], [14] | [13] abstract and Table 2; [14] abstract | working-paper (commissioned; journal version abstract only) | low |
| 17 | LS Exchange (single market maker, Xetra as reference): "overall execution quality is high", but ETF savings-plan orders pay "a size-independent premium of approximately one basis point". | [15] | Seminar abstract | working-paper (abstract only) | low |
| 18 | Break-even gross return, 7 % scenario, 1 year, 12 round trips, 2 000 CZK: 8.03 % with the 0.05 % placeholder half-spread, 7.31 % with 0.02 %, 7.07 % with 0.01 % (EUR account); with 0.15 % FX per side (CZK account): 11.63 %, 10.91 %, 10.67 %. Cost drag per year at 12 round trips: spread 0.24 % to 0.48 %, FX 3.60 %. | own, `tools/benchmark.py` | `data/breakeven_summary.txt`, `data/benchmark_grid.txt` | own (recomputes primary inputs) | low |
| 19 | Recommended `BENCHMARK.md` values: benchmark half-spread 0.01 % (VWCE, Xetra hours); strategy half-spread 0.02 % base for VWCE / EUNL-class ETFs during Xetra hours, 0.05 % pessimistic (smaller ETFs, open or close, API orders, unmeasured SI fills), 0.01 % optimistic. | own, from #1, #11, #14, #17 | Analysis 3 | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Where the orders go

All three brokers can internalise or route, but for this user's case the mechanics differ:

- **Trading 212.** A small VWCE order is almost always fractional (one VWCE unit costs over
  EUR 100), and fractional orders are always filled by Trading 212's own SI or its Irish sister
  (#3). The price promise is the reference exchange's best bid/ask, "no worse than" (#1), with no
  added spread or commission (#2) and no PFOF (#4). So the effective half-spread should be at
  most the reference market's quoted half-spread. The policy does not name the reference
  exchange for each instrument; for a Xetra-listed EUR line the natural reference is Xetra,
  but this is an assumption. Run 1200 (unreviewed, run 20261211T1200_Trading212-API-In-Practice)
  found that the API Terms route every API order through the SI and warn of "wider spreads".
  That warning sits in a list of generic risks; it does not contradict #1 and #2 but means API
  fills should be measured, not assumed.
- **XTB.** The current XTB S.A. policy (#5) says XTB internalises OMI market orders as
  counterparty and only during continuous trading; limit orders and larger orders go to KBC Bank
  as agent. Czech clients contract with X-Trade Brokers DM S.A. through its Prague branch (source [4]),
  which appears to be the company now named XTB S.A. (the name change was not verified in this
  run); the Czech-language page still serves a 2018 version (#6). The policy has no
  "no worse than the reference quote" sentence like Trading 212's; it only says XTB monitors
  "the consistency of execution prices with the best prices available" (own translation of
  cl. 2.3). XTB has no API (run
  20261210T0900, reviewed), so it matters only for a manual passive account.
- **IBKR.** Agent model with SmartRouting to the best total consideration (#7). The fill is the
  exchange (or other venue) price; the costs are the explicit commission (EUR 1.25 minimum,
  run 20261210T0900, reviewed) and FX.

### 2. How wide the reference spread is

Deutsche Börse publishes a per-ETF liquidity measure every month (#11). For VWCE it was
2.14 to 3.58 bps per EUR 100 000 round trip throughout 2026, and the intraday profile is flat
(#12). Because XLM includes market impact for a EUR 100 000 order, a EUR 80 to 2 000 order at
the top of the book costs at most about the same, i.e. about 1.1 to 1.8 bps per side (#13).
This is lower than the 3.9 bps average of the 20 most liquid ETFs used by run 1500 (reviewed),
because VWCE is among the very most liquid. My pre-registered range of 2 to 10 bps quoted
spread was too wide on the top end.

### 3. What a retail fill adds

No source measures Trading 212's or XTB's actual fills against Xetra. The closest evidence:

- On PFOF venues, the AFM found 4.8 to 11.5 bps extra per trade in Dutch shares (#14), but a
  non-PFOF venue and a low-cost investment firm were at 0.8 and 1.4 bps.
- A broker-commissioned study of Trade Republic found fills on average 5.2 bps better than the
  Xetra quote (#16). A seminar paper on LS Exchange finds about 1 bp premium for ETF
  savings-plan orders (#17). Both are low-confidence.
- US evidence (#15) shows large dispersion (7 to 46 bps round trip) between brokers that use
  wholesalers; the dispersion comes from internalisers pricing different brokers differently.
  This is the mechanism to watch at Trading 212 and XTB, which are their own internalisers.

PFOF is now banned in all EU states (#9, #10), and Trading 212 never used it (#4), so the
worst AFM numbers no longer describe the market, but SI and market-maker models remain
legal (#10) and their prices are not published per broker. Taking the evidence together, a
realistic add-on above the Xetra half-spread is 0 to about 1 bp for a liquid ETF during Xetra
hours, which gives the proposed base of 0.02 % per side, and 0.05 % as a pessimistic value
that also covers less liquid ETFs and the open/close (#19).

### 4. What it changes in the benchmark comparison

With the measured spread the active strategy's spread cost at 12 round trips falls to 0.24 %
to 0.48 % a year (#18). The FX fee of a CZK primary account costs 0.15 % per side, i.e. 3.60 %
a year at 12 round trips: FX, not spread, is the cost that decides. Selected grid results
(strategy half-spread 0.02 %, benchmark 0.01 %, full grid in `data/benchmark_grid.txt`):

| Benchmark scenario | Horizon | EUR account, 2 000 CZK | EUR account, 50 000 CZK | CZK account (0.15 % FX per side), 2 000 CZK | CZK account, 50 000 CZK |
|---|---|---|---|---|---|
| 0 % | 1 y | 0.32 % (2.7 bps/rt) | 0.32 % | 3.92 % (32.7 bps/rt) | 3.92 % |
| 4 % | 1 y | 4.31 % (35.9) | 4.99 % (41.6) | 7.91 % (65.9) | 8.59 % (71.6) |
| 7 % | 1 y | 7.31 % (60.9) | 8.51 % (70.9) | 10.91 % (90.9) | 12.11 % (100.9) |
| 7 % | 3 y | 7.32 % (61.0) | 8.53 % (71.1) | 10.92 % (91.0) | 12.13 % (101.1) |
| 10 % | 1 y | 10.30 % (85.9) | 12.04 % (100.3) | 13.90 % (115.9) | 15.64 % (130.3) |
| 7 %, vol 20 % | 1 y | 7.57 % | 9.56 % | 11.17 % | 13.16 % |

(12 round trips a year, position fraction 1, break-even gross return with bps per round trip in
brackets.) At 50 000 CZK the break-even is higher because 12 round trips exceed the
100 000 CZK yearly proceeds exemption and the strategy is taxed while the benchmark is not.
At 2 round trips the spread is irrelevant (7.0 % to 7.5 % break-even in all cases). The
volatile column adds the cost of no loss carry-forward. These conclusions hold in all four
benchmark scenarios.

Parameters: tool defaults from `BENCHMARK.md` (TER 0.14 %, deposit/withdrawal FX 0.15 %, tax
15 %, 3-year time test, 100 000 CZK exemption for both sides as these are securities, fixed
yearly cost 0 because the user runs the bot on own infrastructure with end-of-day data),
overridden: `--half-spread-pct` 0.0001 / 0.0002 / 0.0005 / 0.001, `--bench-half-spread-pct`
0.0001 (#11), `--trade-fx-pct` 0 or 0.0015 (Trading 212 FX fee, BENCHMARK.md). No strategy is
assessed in this run, so the 4.4 checklist and `--project` do not apply.

### 5. FX across brokers (Q-030, partial)

Trading 212 charges 0.15 % per conversion (BENCHMARK.md, verified). IBKR charges 0.2 bps with a
USD 2.00 minimum per conversion (#8); at roughly 20 to 25 CZK per USD (own approximation, not
verified today) that minimum is about 2 % to 2.5 % of a 2 000 CZK conversion and about 0.1 % of
a 50 000 CZK conversion. At IBKR it therefore pays to convert once in large amounts and hold
EUR, which IBKR allows; at Trading 212 an API account trades only in its primary currency (run
20261210T1800, reviewed). For the scaled account at IBKR, FX is negligible; for a CZK Trading
212 API account it is the dominant cost.

### Counter-arguments and limitations

- No broker publishes instrument-level fill statistics any more, and no independent study
  measures Trading 212 or XTB fills. The "no worse than" promise (#1) is a policy, not a
  measurement. If the SI's reference is not Xetra, or quotes are stale, real fills could be
  worse. The user can measure this cheaply: log the fill price and timestamp of each test
  order and compare with the Xetra quote at that second.
- The US result (#15) shows that internalisers can price different brokers differently by
  tens of bps; the EU evidence is older (#14) or low-confidence (#16, #17).
- XLM is an average; on volatile days spreads widen (March 2026 had the highest XLM, 3.58 bps).
  For a strategy that trades on signals, trades may cluster on volatile days.
- Orders outside Xetra hours, at the open auction or in small ETFs are not covered by #11.
- Deviations from the pre-registration: hypothesis 2 (VWCE quoted spread 2 to 10 bps) was
  too pessimistic; hypothesis 3 (0.03 % to 0.10 % at Trading 212 and XTB) was too pessimistic
  for VWCE during Xetra hours; hypotheses 1, 4 and 5 were confirmed (XTB also uses an SI;
  the PFOF ban removes the rebate channel but leaves SIs legal). I did not find a peer-reviewed
  study of EU ETF retail execution; the counter-evidence searches (opposite answer: fills
  better than the exchange) found #16 and #17.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1, #2 Trading 212 SI price promise and no added spread | [1], PDF downloaded again, text compared | Confirmed word for word ("filled at a price no worse than these levels"; "We do not charge commission or apply an additional spread when executing Share Dealing Orders."; "last updated and published on 08.10.2026") | None |
| #11 VWCE XLM October 2026 | [10], October file downloaded again | Confirmed (2.17809…) | None |
| #14 AFM bps per transaction | [11], PDF downloaded again | Confirmed (4.80, 11.5, 0.8 bps) | None |

Extra counter-evidence search (search log #20): "retail ETF orders Europe execution cost small
orders wider than exchange spread study systematic internaliser markup evidence". It found the
LS Exchange paper (#17, about 1 bp premium, so it supports rather than refutes the conclusion)
and no study showing a markup of tens of bps on liquid ETFs in the EU. A search for CySEC or
FCA best-execution sanctions against Trading 212 (log #18) found none (only forum and
news-site material about other brokers, rejected).

Confidence caps: #13, #18, #19 own → low; #14 primary-old → medium; #15 abstract of a
peer-reviewed article → medium; #16, #17 working-paper → low; #5 primary but applicability by
inference → medium; #7 undated page → medium. All within PROTOCOL 4.3.

## Implications for EvilTrade

- **D4 (platform):** execution quality does not separate Trading 212 from IBKR for a liquid ETF;
  the difference is FX and the fixed minimum commission. Trading 212 remains cheapest at
  2 000 to 5 000 CZK; the CZK primary currency of the user's existing account (user answer,
  2026-12-11) makes FX the deciding cost for any API strategy there.
- **D2 (product):** stick to the most liquid EUR-traded UCITS ETFs (VWCE, EUNL class) during
  Xetra hours; spread cost is then about 1 bp per side.
- **D1 / D3:** the spread was a placeholder in every break-even; replacing it removes 0.5 to
  1 point of hurdle at 12 round trips, which does not change the leaning of D1 or D3: a
  position strategy still needs about 7.3 % (EUR account) or 10.9 % (CZK account) gross in the
  7 % scenario.
- **BENCHMARK.md (for the review):** `--bench-half-spread-pct` 0.0001 (VWCE XLM 2.14 to
  3.58 bps per round trip, 2026); `--half-spread-pct` 0.0002 base, 0.0005 pessimistic.
- **Bot design:** log fill price and time and the Xetra quote for every order (cheap execution
  audit); trade between about 09:30 and 17:00 CET; avoid the first minutes.
- Questions for the user: None.

## Open questions
- 2026-12-11 | 20261211T1500_Real-Spreads-Small-Orders | Platforms and fees | D4, D1 | P2 | Can the user open a Trading 212 account with EUR as primary currency (or switch the existing CZK account), given the one-account rule, and what would that save for an API strategy at 12 round trips (FX 3.6 % a year on a CZK account)?
- 2026-12-11 | 20261211T1500_Real-Spreads-Small-Orders | Backtesting and data | D6, D4 | P3 | Design a fill-quality log for the test phase: which free source gives the Xetra best bid/ask at the second of a Trading 212 or IBKR fill, and how many fills are needed to estimate the effective spread to within 1 bp?

## Sources
1. Trading 212 Markets Ltd, "Order Execution Policy", last updated 08.10.2026. https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf, accessed 2026-12-11, official page (full text, PDF).
2. XTB S.A., "Politique d'exécution des ordres", 05/01/2026. https://xas-new-cdn.xtb.com/file/0103/07/9990995e-8f17-4b7f-9691-d8db712ddb27/politique-d-execution-des-ordres-092025.pdf, accessed 2026-12-11, official page (full text, PDF, French).
3. X-Trade Brokers DM S.A., "Pravidla provádění pokynů ze dne 5. 6. 2018". https://www.xtb.com/cz/dulezite-dokumenty/pravidla-provadeni-pokynu.pdf, accessed 2026-12-11, official page (full text, PDF, outdated version).
4. XTB, "Základní a předsmluvní informace o X-Trade Brokers DM S.A., organizační složka". https://www.xtb.com/cz/dulezite-dokumenty/zakladni-informace-o-xtb.pdf, accessed 2026-12-11, official page (full text).
5. Interactive Brokers Ireland Limited, "Order Execution Policy". https://interactivebrokers.ie/en/accounts/legalDocuments/mifidExecPolicy.php, accessed 2026-12-11, official page (no date shown).
6. Interactive Brokers Ireland, "Commissions Spot Currencies". https://www.interactivebrokers.ie/en/pricing/commissions-spot-currencies.php, accessed 2026-12-11, official page.
7. ESMA Interactive Single Rulebook, MiFIR Article 39a. https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifir/article-39a-prohibition-receiving-payment, accessed 2026-12-11, full text of the article.
8. BaFin, "PFOF: Bafin specifies rules for neobrokers", 22/07/2026. https://www.bafin.de/SharedDocs/Veroeffentlichungen/EN/Meldung/2026/meldung_2026_07_22_aufsichtsmitteilung_pfof_dos_and_donts_neobroker_en.html, accessed 2026-12-11, official page.
9. BaFin, "Aufsichtsmitteilung 05/2026 (WA): Inkrafttreten des PFOF-Verbots in Deutschland", Stand 22.07.2026. https://www.bafin.de/SharedDocs/Downloads/DE/Anlage/Aufsichtsmitteilung/dl_2026_07_22_Aufsichtsmitteilung_PFOF.pdf, accessed 2026-12-11, official page (full text, German).
10. Deutsche Börse, "ETF & ETP Segment, Monthly Report" xlsx files January to October 2026 (e.g. 20261031-ETF-ETP-Statistic.xlsx), via https://www.cashmarket.deutsche-boerse.com/cash-en/Data-Tech/statistics/etf-etp-statistics, accessed 2026-12-11, official page (full data files).
11. AFM, "Assessing the quality of executions on trading venues: The Comparative Pricing Model", March 2022 (version 2). https://www.afm.nl/~/profmedia/files/nieuws/2022/afm-paper-assessment-execution-quality-pfof-venues.pdf, accessed 2026-12-11, official page (full text).
12. Schwarz, Barber, Huang, Jorion, Odean, "The 'Actual Retail Price' of Equity Trades", Journal of Finance 80(5), 2025, 2507-2541. Abstract via https://econpapers.repec.org/RePEc:bla:jfinan:v:80:y:2025:i:5:p:2507-2541, accessed 2026-12-11, abstract only.
13. Meyer, Uhr, Johanning, "Private investors and the emergence of neo-brokers: Does payment for order flow harm private investors?", report prepared on behalf of Trade Republic, October 2021. https://whu.edu/fileadmin/CONTENT/whu.edu/2_Faculty___Research/2.6_Finance___Accounting_Group/2.6.4_Chair_of_Empirical_Capital_Market_Research/Execution_Quality_Study.pdf, accessed 2026-12-11, full text (hosted by the authors' institution).
14. Meyer, Uhr, Johanning, Finance Research Letters 80, 2025, 107417. https://ideas.repec.org/a/eee/finlet/v80y2025ics1544612325006774.html, accessed 2026-12-11, abstract only (truncated on the page).
15. Schmidt, "Who Saves with a Savings Plan – Investors or Market Makers? An Execution Quality Analysis of Savings Plan Orders", efl jour fixe, 1 December 2025. https://www.eflab.de/events/detail/who-saves-with-a-savings-plan-investors-or-market-makers-an-execution-quality-analysis-of-savings-plan-orders, accessed 2026-12-11, abstract only.

Leads not accessed: EUR-Lex text of Regulation (EU) 2024/791 (HTTP 202 with empty body;
the ESMA rulebook copy [7] was used); BaFin 2022 PFOF study (old URL 404); CNMV PFOF analysis
2022 (cited by [11], not opened); Elsas, Theissen, Johanning field experiment on PFOF and market
quality (not found in full text); Trading 212 help-centre pages on market hours and reference
exchanges (not opened, help centre returned 403 in earlier runs); full text of [12] and [14];
CNB daily FX fixing (no response today).

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #1, #2, #11 (October 2026 xlsx re-downloaded: VWCE 2.178 bps, EUNL 2.065 bps) and, at random, #8 and #17: all confirmed. #18 reproduced exactly with `tools/benchmark.py` (7.31 %, 10.91 %). The recommended parameters (#19) were adopted in BENCHMARK.md and as tool defaults: strategy half-spread 0.02 % (pessimistic 0.05 %), benchmark 0.01 %.
