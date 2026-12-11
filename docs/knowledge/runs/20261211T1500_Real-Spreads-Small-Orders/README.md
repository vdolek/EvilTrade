# Real spreads and execution cost of small ETF orders at Trading 212, XTB and IBKR

- Run: 20261211T1500_Real-Spreads-Small-Orders
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-015, Q-030   Decisions: D4, D2, D1
- Research question: What is the realistic effective spread and slippage of a 2 000 to 50 000 CZK order in a liquid UCITS ETF such as VWCE at Trading 212, XTB and IBKR, against the Xetra quote, and how does EU order routing and the payment-for-order-flow ban affect it?
- Devil's advocate: no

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
