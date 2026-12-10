# Broker costs and API access for a Czech natural person

- Run: 20261210T0900_Broker-Costs-API
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-002, Q-010 (only "API yes / no, terms allow automation")   Decisions: D4
- Research question: Which brokers and exchanges open to a Czech natural person have the lowest all-in cost for small, frequent orders, and which of them offer an official trading API?
- Devil's advocate: no
- Length note: about 3 800 words including tables and the source list. The topic was not split because cost and API availability have to be judged together for D4.

All fees were read from official price lists, help-centre pages and client terms on
2026-12-10. Exchange rates: ČNB fixing of 9 Dec 2026 (EUR 24.450 CZK, USD 22.460 CZK) [23].
The calculation is in [`data/broker_costs.py`](data/broker_costs.py), output in
[`data/broker_costs.txt`](data/broker_costs.txt). Spreads and market impact are out of scope
(Q-015) except where stated. This is research, not investment advice.

## TL;DR

At 2 000 to 5 000 CZK only brokers with no fixed minimum per order are usable. These are
Trading 212 (0 % commission, 0.15 % FX fee) and XTB (0 % commission up to EUR 100 000 a
month, 0.5 % FX fee). At Interactive Brokers, Degiro, Lynx and Fio a single 2 000 CZK ETF order
costs 1.2 % to 7.8 % because of minimum fees. Of the cheap brokers, only Trading 212 has an
official API, and that API is still beta. XTB switched its API off on 14 March 2025, and
Degiro's client agreement forbids algorithmic trading and automated tools. Interactive
Brokers has the most complete official API and becomes competitive at about 50 000 CZK. Fio
adds about 3 % FX markup per conversion. Small crypto venues charge 0.4 % to 0.8 % per side. A
zero commission does not make trading free: spread, FX and tax still need about 12 % gross a
year at 50 round trips, against roughly 7 % for the benchmark.

## Key findings

| # | Claim | Source | Location in source | Confidence |
|---|-------|--------|--------------------|------------|
| 1 | IBKR Ireland, German stocks and ETFs: Fixed (SmartRouting) "0.05% of Trade Value", minimum "EUR 3.00"; Tiered "0.05% of Trade Value", minimum "EUR 1.25", maximum "EUR 29.00", plus exchange, clearing and regulatory fees. Fractional shares minimum "EUR 1.25". | [1] | Commissions, Europe, "Germany" table | high |
| 2 | IBKR Ireland, US stocks: Fixed "USD 0.005" per share, minimum "USD 1.00", maximum "1% of Trade Value"; Tiered from "USD 0.0035", minimum "USD 0.35", plus third-party fees. | [1] | Commissions, Americas, "United States" table | high |
| 3 | IBKR spot FX: "0.20 basis point * Trade Value", "Minimum per order Tier I - USD 2.00"; for auto conversion "IB will typically add or subtract (at its discretion) 0.03% to the exchange rate". | [2] | Spot currencies table and notes | high |
| 4 | IBKR offers an official Web API (REST and WebSocket), the TWS API (C++, C#, Java, Python and others) and FIX, explicitly to "Automate algorithmic trading strategies", and a paper-trading account. | [3] | "Our API Offerings"; "Paper Trading" | high (official page) |
| 5 | Lynx (CZ) is an introducing broker: opening an account with Lynx opens an account at IBIE (Interactive Brokers Ireland). European shares on Tradegate "1,00 EUR + 0,15 %", "Maximum: 99,00 EUR"; US shares "0,01 USD" per share, "Minimum: 5,00 USD". No minimum deposit. | [4] | "Akcie" price box; FAQ on deposit insurance and minimum deposit | high |
| 6 | XTB (fee table dated 20 Oct 2026): commission on shares and ETFs (OMI) "0%, minimálně 0 EUR" below EUR 100 000 monthly turnover, "0.2%, minimálně 10 EUR" above it; FX conversion "0,5%" (0.8 % on weekends and holidays); EUR 10 a month inactivity fee only after 365 days without a trade and 90 days without a deposit. | [5] | Sections 1 and 2 and footnotes 1 and 5 | high |
| 7 | XTB: "API access is no longer available. The service was discontinued on March 14, 2025." XTB also does not offer Expert Advisors or copy trading. | [6] | "API" and "Automated strategies" paragraphs | high (official help page of the XTB group; the Czech page was not found) |
| 8 | Trading 212 Invest: "The only fee Trading 212 can charge your Invest, ISAs, and SIPP is the FX Fee. FX fee: 0.15%. Trading commission: Free. Custody Fee: Free". There is no inactivity fee. Card deposits are free up to 2,000 GBP/EUR in total, then 0.7 %. Bank transfers are free. | [7], [9], [10] | Fee articles in the help centre | high |
| 9 | Trading 212 Invest is multi-currency and supports CZK. Trading in the asset's own currency avoids the FX fee. Pies always convert at 0.15 %. | [8], [24] | "What is the FX fee?"; "Multi-currency" article | high |
| 10 | Trading 212 Public API: "currently in beta", "enabled and usable only for Invest and Stocks ISA account types". It has a paper (demo) and a live environment, endpoints for market, limit, stop and stop-limit orders, per-account rate limits, and "a maximum of 50 pending orders allowed per ticker, per account". | [11] | Introduction, "API Limitations", "Rate Limiting", equity orders reference | high for existence; medium for live order types (the reference does not say whether live and demo differ) |
| 11 | Degiro (CZ, rates from 29 Oct 2026): ETFs on Tradegate in the "ETF Selection" "€0.00" commission, other ETFs "€2.00"; shares on NASDAQ and NYSE "€ 1.00", XETRA shares "€ 3.90"; a "manipulační poplatek" (handling fee) of 1.00 EUR applies to all products except Tradegate shares and derivatives; AutoFX "0.25%"; "€ 2.50 za kalendářní rok" per foreign exchange used. | [12], [13] | Fee PDF pp. 3, 4, 7, 8, 10 | high |
| 12 | Degiro client agreement: "5.5 Klient nesmí využívat služeb DEGIRO pro algoritmické obchodování" (the client may not use Degiro's services for algorithmic trading); "5.6 Klient nesmí na obchodní platformě DEGIRO používat automatizované nástroje", where automated tools include any application programming interface. Accounts that use them may be blocked. | [14] | Articles 1 (definitions), 5.5, 5.6, 7.5; document code 20220830 | medium (primary source, but the version is older than 12 months) |
| 13 | Fio e-Broker (price list effective 9 Nov 2026, for existing clients 9 Dec 2026): Xetra "do 1400 EUR včetně € 3,95", up to EUR 3 000 "€ 4,95", above "0,15 % z objemu, min. € 6,95"; USA "Obchod do 100 kusů včetně $ 7,95"; Prague Stock Exchange "0,35 % z objemu obchodu, min. 40 Kč". | [15] | Part I (A), (C), (E) | high |
| 14 | Fio FX for e-Broker: EUR bought from the client at "23,73745" and sold at "25,18055" against the ČNB rate "24,45000", i.e. "-2.92617%" / "+2.97536%" against the ECB reference. Better rates apply only above 10 000 USD equivalent. | [16] | Rate table "platný od 09:00", EUR row; text above the table | high (dated snapshot; rates change daily) |
| 15 | Saxo (CZ): custody fee for shares and ETFs "0.15 %" a year for Classic accounts, plus 25 % Danish VAT for EU-resident individuals. Saxo has an official OpenAPI. Its commission tables did not load in this run. | [17], [18] | "Poplatky za úschovu"; "DPH"; developer portal | high for custody, commissions not accessible |
| 16 | Kraken Pro spot, Tier 1 (USD 0+ in 30-day volume): maker "0.40%", taker "0.80%". Tier 2 (USD 2.5K+): "0.30%" / "0.60%". Instant buy/sell carries a "1% trading fee" plus spread. | [19] | Fee tiers table; "Kraken Fees" | high |
| 17 | Coinmate (Czech crypto exchange), 30-day volume under EUR 10 000: taker "0.60%", maker "0.40%"; CZK bank withdrawal "75 CZK"; an API is offered. | [20] | Fee table | medium (read through a fetch tool that summarises the page, not from the raw page) |
| 18 | EU ban on payment for order flow: investment firms acting for retail clients "shall not receive any fee, commission or non-monetary benefit from any third party" for routing orders to a venue. Member States could exempt firms only "until 30 June 2026". | [21] | MiFIR Art. 39a(1), (2) | high |
| 19 | The Dutch AFM (2022) found that "the examined PFOF venues consistently produce worse execution prices for retail clients" used by "low-cost neobrokers". | [22] | News release, "Initial analysis..." | medium (regulator, initial study with 2 PFOF venues; full paper not opened) |

## Analysis

### 1. The binding constraint is fixed minimums, not percentages

For a 2 000 CZK order (about EUR 82), any fixed minimum dominates. The one-way explicit cost of
a UCITS ETF order, with no spread and with currency converted once on deposit (regime B in
`data/`):

| Broker | 2 000 CZK | 5 000 CZK | 50 000 CZK | 100 000 CZK | Official API | Automation allowed |
|--------|-----------|-----------|------------|-------------|--------------|--------------------|
| Trading 212 | 0.00 % | 0.00 % | 0.00 % | 0.00 % | yes, beta [11] | yes (official API) |
| XTB | 0.00 % | 0.00 % | 0.00 % | 0.00 % | no, off since 2025-03-14 [6] | no tools offered |
| Degiro, ETF Selection | 1.22 % | 0.49 % | 0.05 % | 0.02 % | no | prohibited [14] |
| IBKR Tiered (lower bound) | 1.53 % | 0.61 % | 0.06 % | 0.05 % | yes [3] | yes |
| Lynx (via IBKR) | 1.37 % | 0.64 % | 0.20 % | 0.17 % | not checked | not checked |
| IBKR Fixed | 3.67 % | 1.47 % | 0.15 % | 0.07 % | yes [3] | yes |
| Fio e-Broker | 4.83 % | 1.93 % | 0.24 % | 0.17 % | none found | none found |

If the account stays in CZK and every trade converts (regime A), add the FX charge per side:
Trading 212 0.15 %, XTB 0.50 %, Degiro 0.25 %, IBKR about 0.03 %, Fio about 3 %. Under
regime A, XTB stops being cheap for active trading (12 % a year at 12 round trips). Fio
becomes prohibitive at every size (about 3.2 % per side even at 100 000 CZK). Full tables for
US shares and both regimes are in `data/broker_costs.txt`.

The order of brokers flips with account size. At 50 000 to 100 000 CZK, IBKR Tiered and
Degiro cost 0.02 % to 0.06 % per order. Those figures are explicit fees only. Their spreads
are those of the exchange, while zero-commission brokers can recover their costs through
execution prices (see 4).

### 2. API availability narrows the field sharply

A bot needs an official API and terms that allow automation. Only two of the low-cost
candidates have both:

- **Interactive Brokers** (and, indirectly, Lynx, whose accounts sit at IBIE [4]). It has a
  mature Web API, TWS API and FIX, plus paper trading [3]. Its weakness at test size is the
  EUR 1.25 or EUR 3 minimum per order [1], and USD 2 minimum on manual FX conversion [2].
  Market-data subscriptions, which an API strategy needs, were not checked (Q-010).
- **Trading 212**. Its official REST API has a demo environment [11] and zero commission [7],
  but it is beta, Invest and ISA accounts only, rate-limited, and capped at 50 pending orders per
  ticker. A beta API can change or disappear. XTB is a precedent: it ran a public API for
  years and switched it off in March 2025 [6].

Ruled out for an automated strategy: **XTB** (no API [6]) and **Degiro** (articles 5.5, 5.6 and
7.5 of the client agreement forbid algorithmic trading and automated tools, under threat of
blocking [14]). Unofficial Degiro libraries exist, but using them would breach the contract.
**Fio** publishes no trading API that this run could find, and its costs rule it out anyway.
**Saxo** has an OpenAPI [18], but its 0.15 % custody fee plus 25 % VAT (about 0.19 % a year
[17]) costs a buy-and-hold account almost as much as an ETF's TER. Its commissions could not
be read and need a later run.

### 3. Crypto venues are not cheaper

Exchanges with an API charge 0.40 % to 0.80 % per side at retail volume: Kraken Pro Tier 1
[19], and Coinmate under EUR 10 000 a month [20]. One round trip therefore costs 0.8 % to 1.6 %
before spread. That is 5 to 10 times more than a Trading 212 trade with FX. Instant "buy/sell"
products cost more again (Kraken 1 % plus spread [19]). Crypto remains a question of market
choice (Q-019), not of cost advantage.

### 4. Counter-arguments and limitations

- **"Zero commission" is not zero cost.** A broker that charges nothing earns its income from
  FX fees, interest on cash, securities lending and the execution price. The AFM found
  consistently worse execution on payment-for-order-flow venues used by EU neobrokers [22].
  From 2024 (and from 30 June 2026 at the latest in exempted Member States) EU brokers may no
  longer take PFOF for retail orders [21]. That removes one channel, not the spread. This run
  did not verify where Trading 212 and XTB execute orders or how their prices compare with
  Xetra quotes. Until Q-015 measures it, the zero-commission rows understate their real cost.
  The break-even below therefore keeps the BENCHMARK.md placeholder of 0.05 % half-spread.
- **Fixed minimums matter less at scale.** At 50 000 to 100 000 CZK, IBKR Tiered with its
  mature API and exchange execution may be cheaper all-in than a zero-commission broker. That
  holds if the zero-commission broker's spread or execution markup exceeds about 0.05 %. This
  is plausible but not measured here.
- **XTB's free tier has limits.** Above EUR 100 000 of monthly turnover the fee becomes 0.2 %,
  minimum EUR 10 [5]. A 100 000 CZK account traded 250 round trips a year turns over about
  EUR 85 000 a month, close to the cap. XTB has no API in any case.
- **Point-in-time data.** Every fee was checked on one day, and brokers change them often. The
  XTB table was dated 20 Oct 2026, Degiro 29 Oct 2026, Fio 9 Nov 2026. Degiro's web page
  still shows a 10 CZK handling fee for Prague shares, while its newer PDF says 20 CZK. The PDF
  is used.
- **Lynx FX cost and API access** were not found. IBKR **Tiered** third-party fees for Xetra
  are in a table that did not load, so the Tiered figures are a lower bound.
- **Counterparty differences** were not assessed: investor compensation, client-money
  segregation, and Trading 212's split between entities in Bulgaria and Cyprus (Q-022).

### 5. Comparison with the benchmark

Calculated with `tools/benchmark.py` for 1 year. Parameters: all BENCHMARK.md placeholders
(gross 7 %, TER 0.2 %, half-spread 0.05 %, tax 15 %, 3-year time test, 100 000 CZK
exemption). `fee_fixed = 0` and `fee_pct` = this broker's effective one-way cost at that
account size (regime B). FX on deposit and withdrawal comes from the broker's conversion
charge. The benchmark is held at the same broker. Gross return per year needed to match the
benchmark:

| Broker | Round trips | 2 000 CZK | 5 000 CZK | 50 000 CZK | 100 000 CZK |
|--------|-------------|-----------|-----------|------------|-------------|
| Trading 212 | 12 | 7.9 % | 7.9 % | 9.1 % | 7.9 % |
| Trading 212 | 50 | 11.7 % | 12.9 % | 12.9 % | 11.7 % |
| Trading 212 | 250 | 32.9 % | 32.9 % | 32.9 % | 31.7 % |
| IBKR Tiered | 50 | 161.3 % | 72.5 % | 18.8 % | 16.6 % |
| IBKR Fixed | 50 | 370.7 % | 155.9 % | 27.2 % | 18.9 % |
| Degiro ETF Selection | 50 | 131.3 % | 60.5 % | 17.6 % | 14.1 % |

The irregular Trading 212 row at 12 trips reflects the tax rules in the model, not costs.
Twelve round trips at 50 000 CZK exceed the 100 000 CZK proceeds exemption, so gains are
taxed (see the 06:00 tax run). The benchmark at 100 000 CZK is also taxed after 1 year.
At 250 round trips (about one a day), even the cheapest venue needs about 33 % gross a year.
Almost all of that is the assumed spread: 0.1 % per round trip × 250 = 25 % of the account.

## Implications for EvilTrade

- **D4 (platform), tentative.** Test account (2 000 to 5 000 CZK) with a bot: **Trading 212
  Invest** is the only option that combines no minimum fee with an official API. Fund it by
  bank transfer in CZK, convert once to EUR, and trade EUR-listed instruments in EUR so that
  the FX fee is paid once, not per trade. Its API is beta, which is a real platform risk. Scaled
  account (50 000 to 100 000 CZK): **Interactive Brokers** (directly, not via Lynx) becomes
  competitive and has the strongest API. Re-test when the account passes about 30 000 to
  50 000 CZK, where IBKR Tiered falls below 0.1 % per order. Not suitable for a bot: XTB, Degiro,
  Fio. Saxo and crypto venues are not competitive on cost.
- **D1, D3.** Even at the cheapest broker, about 50 round trips a year need about 12 % gross
  just to match a 7 % benchmark. Daily trading needs about 33 %. At IBKR the test account
  cannot trade actively at all (a break-even above 70 % at 50 trips). Platform costs alone
  push the test account toward low frequency or passive investing, which matches the
  03:00 base-rate run.
- **D2.** For EUR-listed UCITS ETFs and EU shares, trading in EUR avoids per-trade FX. US
  shares at Trading 212 also cost only FX if the account holds USD.
- **Benchmark (Q-006, 15:00 run).** Candidates for holding the benchmark ETF cheaply: Trading
  212 (0.15 % FX in and out, no custody fee), Degiro ETF Selection (EUR 1 per order + 0.25 %
  AutoFX), IBKR Tiered (EUR 1.25 minimum). Suggested BENCHMARK.md values for review, all
  regime B: `fee_fixed` 0 and `fee_pct` 0 for Trading 212, `fx_pct` 0.0015. Do not adopt
  without the 15:00 run's ETF choice.

Questions for the user: None. (A later decision: whether a beta API at Trading 212 is
acceptable for the test phase, given the XTB precedent. This run cannot settle it, so it is
recorded as an open question, not yet a user question.)

## Open questions

- Where do Trading 212 and XTB execute retail orders in EU ETFs and US shares, and what is the effective spread of a 2 000 to 50 000 CZK order compared with the Xetra or primary-market quote (execution-quality reports, RTS 28 successors, regulator studies)?
- Trading 212 Public API: does live trading support limit and stop orders (not only market orders), what are the rate limits per order endpoint, do the terms explicitly permit automated strategies, and what happens to the API if the beta ends?
- Interactive Brokers for a small API account: required market-data subscriptions and their monthly cost, IBKR Tiered third-party fees on Xetra, whether a CZK base currency is supported, and the cost of converting a 2 000 CZK deposit.
- Saxo (CZ): stock and ETF commissions for Xetra and US shares at Classic tier, and whether a retail client may use OpenAPI for automated trading.
- Which MiCA-authorised crypto venues serve Czech residents with an official API, at what fees for under EUR 10 000 a month in volume, and is Coinmate authorised under MiCA?

## Review flags (quote archive backfill, 2026-12-10)

The quote archive `data/sources.md` was backfilled on 2026-12-10 after the run, from sources
re-opened that afternoon. Findings above were not changed. Flags for the 21:00 review:

- Rows 9 and 10: the Trading 212 API docs say "Orders can be executed only in the main account
  currency", so a bot may not be able to use the multi-currency route to avoid the 0.15 % FX fee.
- Row 10: the cited URL /api/equity-orders now returns 404; orders are documented at /api/orders.
- Row 13: the Fio 0.35 % rate for the Prague Stock Exchange is promotional; the standard rate
  is 0.40 %, min. 40 CZK.
- Rows 11 (PDF part) and 12 have no archived excerpt: the Degiro PDFs [13], [14] returned a
  "Location warning" page instead of the document during the backfill.
- Row 17: the backfill read the Coinmate page as raw text and the figures match.

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Verified (seed = folder name): #7, #8, #10, #12 (D4) and random #5, #2. #2, #5, #7, #8,
  #10 confirmed. #12 (Degiro client agreement) source not accessible tonight (site under
  maintenance; the PDF also failed during the backfill), so it stays medium and rests only on
  this run. It does not change D4: Degiro is ruled out for a small bot by cost as well.
- **Correction to "Implications", D4:** the advice to "convert once to EUR and trade
  EUR-listed instruments in EUR so that the FX fee is paid once" does not hold for a bot.
  The Trading 212 Public API "Orders can be executed only in the primary account currency"
  and does not support multi-currency accounts (confirmed live tonight; run
  20261210T1800_Horizon-Viability-Small-Account, #2). A bot on a CZK account pays 0.15 % FX on
  every buy and sell, i.e. 0.30 % per round trip (set A of the 18:00 run). The Trading 212
  break-evens in Analysis 5 hold only for an account whose primary currency equals the
  instrument currency (open question Q-039).
- #13: the Fio 0.35 % Prague rate is promotional (standard 0.40 %); no effect on conclusions.

## Sources

1. Interactive Brokers Ireland, "Commissions: Stocks, ETFs, Warrants" (Americas and Europe tables). https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, accessed 2026-12-10, official page.
2. Interactive Brokers Ireland, "Commissions Spot Currencies". https://www.interactivebrokers.ie/en/pricing/commissions-spot-currencies.php, accessed 2026-12-10, official page.
3. Interactive Brokers, "IBKR API" (Web API, TWS API, FIX, paper trading). https://www.interactivebrokers.com/en/trading/ib-api.php, accessed 2026-12-10, official page.
4. LYNX (Czech Republic), "Poplatky" (fees, deposit protection, FAQ). https://www.lynxbroker.cz/poplatky/, accessed 2026-12-10, official page.
5. XTB, "Tabulka poplatků a provizí XTB ze dne 20. října 2026" (PDF, 12 pages). https://www.xtb.com/cz/soubory/tabulkapoplatkuaprovizi20102026.pdf, linked from https://www.xtb.com/cz/obchodni-podminky, accessed 2026-12-10, full text.
6. XTB (Cyprus help centre), "Does XTB offer investment automation tools?". https://www.xtb.com/cy/help-center/our-platforms-6-3/does-xtb-offer-investment-automation-tools, accessed 2026-12-10, official page.
7. Trading 212 Help Centre, "What are the fees in the Invest, ISAs, and SIPP?". https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs, accessed 2026-12-10, official page.
8. Trading 212 Help Centre, "What is the FX fee? (Invest & Stocks ISA)". https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA, accessed 2026-12-10, official page.
9. Trading 212 Help Centre, "What are the fees for funding my account?". https://helpcentre.trading212.com/hc/en-us/articles/360007139838, accessed 2026-12-10, official page.
10. Trading 212 Help Centre, "Is there an inactivity fee?". https://helpcentre.trading212.com/hc/en-us/articles/360007303418-Is-there-an-inactivity-fee, accessed 2026-12-10, official page.
11. Trading 212, "Public API" documentation and "Equity orders" reference. https://docs.trading212.com/api and https://docs.trading212.com/api/equity-orders, accessed 2026-12-10, official page.
12. DEGIRO (CZ), "Poplatky". https://www.degiro.cz/poplatky, accessed 2026-12-10, official page.
13. DEGIRO, "Přehled poplatků" (PDF, rates from 29-10-2026, updated 29 Oct 2026). https://www.degiro.cz/data/pdf/cs/Prehled_poplatku.pdf, accessed 2026-12-10, full text.
14. DEGIRO, "Klientská smlouva" (PDF, document code 20220830). https://www.degiro.cz/data/pdf/cs/Client_Agreement.pdf, accessed 2026-12-10, full text.
15. Fio banka, "Ceník základních služeb" (PDF, announced 6 Nov 2026, effective 9 Nov 2026 / 9 Dec 2026 for existing clients). https://www.fio.cz/docs/cz/C_zaklad_261209.pdf, accessed 2026-12-10, full text.
16. Fio banka, "Devizové konverze" (e-Broker FX rates, list valid from 09:00 on the access date). https://www.fio.cz/akcie-investice/dalsi-sluzby-fio/devizove-konverze, accessed 2026-12-10, official page.
17. Saxo (CZ), "Ceník akcií" (custody fee, VAT). https://www.home.saxo/cs-cz/rates-and-conditions/stocks/commissions, accessed 2026-12-10, official page (commission tables did not load).
18. Saxo, Developer portal (OpenAPI). https://www.developer.saxo/, accessed 2026-12-10, official page.
19. Kraken, "Fee Schedule" and "Kraken Pro fees". https://www.kraken.com/features/fee-schedule and https://www.kraken.com/pro/fees, accessed 2026-12-10, official page.
20. Coinmate, "Fees". https://coinmate.io/fees, accessed 2026-12-10, official page (read through a summarising fetch tool, not the raw page).
21. ESMA Interactive Single Rulebook, MiFIR Article 39a "Prohibition of receiving payment for order flow". https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifir/article-39a-prohibition-receiving-payment, accessed 2026-12-10, full text (of the article).
22. AFM (Netherlands), "AFM examines quality of order execution on PFOF trading venues", Feb 2022 (updated March 2022). https://www.afm.nl/en/sector/actueel/2022/februari/kwaliteit-orderuitvoering-pfof, accessed 2026-12-10, official page.
23. ČNB, "Kurzy devizového trhu", fixing of 09.12.2026 No. 236. https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-10, official page.
24. Trading 212 Help Centre, multi-currency article (supported currencies including CZK). https://helpcentre.trading212.com/hc/en-us/articles/11669719976093, accessed 2026-12-10, official page.

Leads not accessed:
- https://www.trading212.com/pricing and https://www.trading212.com/terms (403); Trading 212 terms on API use were therefore not read.
- XTB Czech help-centre page on API (404); the Cyprus help-centre page was used instead.
- Saxo CZ commission tables (loaded by script, not in the HTML).
- IBKR Tiered third-party fee tables for Xetra (loaded by script).
- Coinbase Advanced Trade fees, Bitvavo fees, Anycoin fees (all 403).
- AFM PFOF study full paper (only the news release was opened).
- Fio e-Broker: no API documentation found. A web search returned only old press articles, which were not used.
