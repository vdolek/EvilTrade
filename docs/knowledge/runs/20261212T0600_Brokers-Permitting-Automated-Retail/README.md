# Brokers that permit fully automated retail trading, and their cost per order size

- Run: 20261212T0600_Brokers-Permitting-Automated-Retail
- Status: complete
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-049, Q-039   Decisions: D4, D1
- Research question: Which brokers open to a Czech resident explicitly permit fully automated retail trading through an API, and what is their all-in cost per order and per year for UCITS ETF orders of 2 000, 5 000, 50 000 and 100 000 CZK?
- Devil's advocate: no
- Length: about 3 000 words of text plus the Key findings table, a cost table and the source list (about 4 200 words in total); not split because the terms filter and the per-size cost have to be judged together for D4.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: Only a handful of brokers serving Czech residents both offer an
  official order API to retail clients and permit automated trading in their terms. Expected
  list: Interactive Brokers Ireland (TWS API, Web API; explicitly marketed for automated
  strategies), and by extension Lynx (an introducing broker whose accounts sit at IBKR Ireland,
  so the IBKR API should work, but Lynx's own terms may restrict it); Saxo (OpenAPI, but live
  retail access may need an application and the 0.15 % custody fee plus VAT hurts a
  buy-and-hold core); possibly Freedom24 (Tradernet API) and eToro (public API since 2025) with
  unclear terms or high costs. Brokers expected to be ruled out: Trading 212 (prohibits
  "Algorithmic Trading", run 20261211T1200), Degiro (prohibits automated tools, run
  20261210T0900), XTB (API off since March 2025), Fio, Revolut, Trade Republic, Scalable,
  Portu (no order API for retail). Cost: below about 50 000 CZK every API-permitting broker
  costs much more per ETF order than Trading 212 because of fixed minimums (IBKR Tiered
  EUR 1.25 plus Xetra exchange and clearing fees, i.e. about 1.5 % to 2 % of a 2 000 CZK order
  one way); at 50 000 to 100 000 CZK IBKR Tiered falls to about 0.05 % to 0.07 % one way, below
  Trading 212's 0.15 % FX per side on a CZK account. Market data: a month-end rule can use free
  end-of-day data, so the IBKR data subscription and the USD 500 data threshold need not bind.
  Expected conclusion: a fully automated bot is cost-feasible only at IBKR (or Lynx) and only
  from roughly 20 000 to 50 000 CZK; the test account must be passive or human-informed at
  Trading 212.
- Why this prior: runs 20261210T0900 and 20261210T1800 (reviewed) read IBKR, Lynx, Degiro,
  Fio, XTB and Saxo price lists and found the minimums; run 20261211T1200 (reviewed) found the
  Trading 212 prohibition; my background knowledge says IBKR openly markets its API for
  automated trading and that Saxo, eToro and Freedom24 have public APIs, but their terms for
  retail automation are unverified.
- What would refute or change it: (1) IBKR's client agreement or API terms restricting
  automated retail trading (for example requiring notification or professional status);
  (2) a broker serving Czech residents with an order API, explicit permission for automation
  and no fixed minimum per order (that would reopen full automation at test size);
  (3) IBKR Xetra exchange and clearing fees or a minimum-activity/inactivity fee materially
  larger than assumed; (4) Lynx terms forbidding API use, or Saxo minimums that rule it out.
- Search plan: official price lists, client agreements, API terms and developer pages of
  IBKR Ireland (commissions Europe incl. third-party fees, market data, customer agreement,
  API terms), Lynx (price list, API page, terms), Saxo (OpenAPI developer portal, live access
  for retail, commissions, custody), Freedom24 (fees, API), eToro (API portal and terms),
  Alpaca (EU availability), Revolut, Trade Republic, Scalable Capital, Fio e-Broker (API).
  Key terms: "algorithmic trading", "automated trading", "API", "personal use", "third-party
  application". Opposite-answer searches: "Interactive Brokers prohibits automated trading
  retail", "IBKR API account restriction small account", "zero commission broker API Europe
  automated trading allowed" (looking for a no-minimum broker that permits automation).
  Calculations with `data/` script and `tools/benchmark.py --grid`.

## TL;DR

Four brokers that a Czech resident can use state on their own pages that a retail client may
run automated trading through their API: Interactive Brokers Ireland (and Lynx, whose accounts
are IBKR Ireland accounts), Saxo, Freedom24 and eToro. Trading 212 and Degiro forbid it, and XTB
has no API. All four charge either a fixed minimum per order (IBKR Tiered about EUR 1.78 to 2.18
on Xetra, IBKR Fixed and Saxo EUR 3, Freedom24 EUR 2, Lynx EUR 1 + 0.15 %) or, at eToro, 1 % to
convert a CZK deposit, plus an ETF-as-CFD risk. A fully automated bot at a 2 000 to 5 000 CZK
account therefore costs 0.6 % to 3.7 % per order one way (eToro aside). IBKR Tiered becomes cheaper per order
than human-confirmed orders on the user's CZK Trading 212 account from about 29 000 to 36 000 CZK
per order, so full automation is a scaled-account option (about 50 000 CZK and up), as
pre-registered. The new finding is that eToro may be the only zero-minimum broker that permits
automation, which a later run should check.

## Key findings

All fees and terms read on 2026-12-12. EUR/CZK 24.470 (CNB fixing of 10 Dec 2026, from reviewed
run 20261210T1800; the CNB site could not be reached today). Calculations in
[`data/broker_order_costs.py`](data/broker_order_costs.py) and
[`data/benchmark_grid.txt`](data/benchmark_grid.txt).

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR Ireland, Germany: Tiered "0.05% of Trade Value", minimum "EUR 1.25" (also for fractional shares), maximum "EUR 29.00", plus third-party fees. Fixed "0.05% of Trade Value", minimum "EUR 3.00", third-party fees "None". | [1] | Commissions Europe, "Germany" table | primary | high |
| 2 | IBKR Xetra (IBIS) third-party fees for an ETF standard order: exchange fee "0.0072% of trade value", minimum "EUR 0.90" (rows "ETFs – Retail": "0.0040%", minimum "EUR 0.50"); clearing "EUR 0.02 + Variable Fee" with variable "0.0008%"; regulatory "EUR 0.01 per trade". Retail orders on Xetra under best execution have transaction fees "waived". So a small Tiered order costs about EUR 1.78 to 2.18 all-in (own sum). | [2] | Exchange Fee, Clearing Fee, Regulatory Fee tables; Notes | primary (sum: own) | high for the fees; medium for which row applies to this user |
| 3 | IBKR markets its APIs to individuals for automated trading ("Automate algorithmic trading strategies, advanced programmatic investing or trading systems"; use case "Retail, Day or Algorithmic Traders"). The IBIE Customer Agreement (2 November 2026) has no clause that forbids automated or API trading; it only licenses IBKR software and warns about IBKR's own algorithmic order types. | [4], [3] | API page, "Unlock the Power..." and "API Use Cases"; Agreement s. 7.1 and Appendix "j. Special risks of algorithmic orders" | primary | high (with #8, #10, #13 showing the same practice elsewhere) |
| 4 | IBKR gives free delayed data; "Trading accounts with less than USD 500 (or non-USD equivalent) in equity will have their market data turned off"; real-time Xetra L1 costs "EUR 16.25" a month. | [5] | "Market Data Included With Your Account"; footnote; Germany table | primary | high |
| 5 | IBKR's commission-free ETF programme (iShares list open to Czech residents, Vanguard list not) applies only to buys placed "through IBIE's Recurring Investment Feature" by direct IBIE retail clients; Lynx clients ("iBrokers") are excluded; IBKR receives "10bps" of the purchase from the fund manager and charges commission on closing. | [6], [7] | "Important Fund Disclosures"; commission-free ETFs page, disclosures | primary | high |
| 6 | IBKR FX: "0.20 basis point * Trade Value", minimum "USD 2.00" per order; auto conversion adds about "0.03%". Account minimum "USD 0.00", inactivity fee "USD 0.00". | [8], [9] | Spot currencies table and note; Required Minimums | primary | high |
| 7 | An unattended IBKR API session still needs a manual login once a week: "The weekly authentication cycle starts on every Monday ... you need to manually login again". | [10] | TWS API docs, "Weekly Reauthentication" | primary | high |
| 8 | Lynx (CZ) advertises its API for automation ("Automatizujte vaše obchodní strategie ... s rozhraním API"); opening a Lynx account opens an IBIE account. | [11], [12] | "API rozhraní" section; poplatky page, deposit-protection answer | primary | high |
| 9 | Lynx price list (valid from 1. 10. 2026): no Xetra row; FWB "0,15%" minimum "10,00 EUR"; Tradegate and Gettex "1,00 EUR + 0,15%", maximum "99,00 EUR"; FX "0,005%", minimum "125,00 CZK"; personal-account inactivity fee "0,00 EUR"; live data needs "200,00 USD" of equity. | [12] | Part I (Germany rows), Spot-Forex table, part IV, market data | primary | high |
| 10 | Saxo: "Direct retail clients of Saxo Bank may use the OpenAPI for personal use ... Run automated trading on your own account"; OpenAPI is free; live apps need a funded account, are created after SIM testing and "are extensively monitored". | [13], [14] | Support article (updated 9 Nov 2026); developer portal, live credentials page | primary | high |
| 11 | Saxo (CZ): Xetra Classic "0,08% (min. 3 EUR)"; custody for shares and ETFs "0.15 %" a year (Classic) plus 25 % Danish VAT, waived with securities lending; currency conversion "0,25 %"; no inactivity fee. | [15], [16] | Ceník akcií, Europe table and "Poplatky za úschovu"; Souhrnné poplatky | primary | high |
| 12 | Freedom24 (CySEC) offers an API and FIX "to create your own trading applications and automated systems"; Smart plan in EUR: "0.02$/€" per share plus "2$/€" per order for US and European stocks and ETFs; withdrawal "€7". | [18], [17] | API / FIX page; Service Plans, "Smart in EUR", "Other fees" | primary | high for the fees; medium for automation permission (marketing page, terms not read) |
| 13 | eToro's API is self-service for any eToro account and eToro publishes a guide to an "algorithmic trading bot"; its Builders' Economy terms (17 Feb 2026, beta) permit API use on the user's own account and require autonomous trading tools to self-limit order frequency (cl. 2.5). | [19], [20] | Getting started; bot guide, overview; Terms header, definition "Permitted Use", cl. 1.5, 2.5 | primary | high (with #3, #10) |
| 14 | eToro: zero commission on ETF trades; but "some non-leveraged BUY positions in ETFs are also executed as CFDs"; CZK has no local account and a CZK bank-transfer deposit to the USD account costs "1%". | [21], [22] | Fees page, ETFs section; Conversion fees table, CZK row | primary | high |
| 15 | One-way explicit cost of a UCITS ETF order, account already in EUR: IBKR Tiered 2.18 % to 2.67 % at 2 000 CZK, 0.87 % to 1.07 % at 5 000, 0.09 % to 0.11 % at 50 000, 0.06 % to 0.07 % at 100 000; IBKR Fixed and Saxo 3.67 %, 1.47 %, 0.15 %, 0.07 to 0.08 %; Lynx 1.37 %, 0.64 %, 0.20 %, 0.17 %; Freedom24 at least 2.45 %, 0.98 %, 0.10 %, 0.05 %. IBKR Tiered undercuts 0.15 % FX per side (the user's CZK Trading 212 account) from an order of about 29 000 to 36 000 CZK. | own calc from #1, #2, #9, #11, #12 | `data/broker_order_costs.txt` | own (recomputes primary inputs) | high for the arithmetic, medium overall (#2 row uncertainty) |
| 16 | Break-even gross return against the 7 % benchmark, 1 year, 12 round trips: IBKR Tiered 59.67 % (2 000 CZK), 28.25 % (5 000), 10.61 % (50 000), 8.38 % (100 000); Trading 212 with per-trade FX on the CZK account 10.91 %, 10.91 %, 12.11 %, 10.94 %. At 1 round trip a year IBKR Tiered needs 11.23 %, 8.61 %, 7.04 %, 5.95 % against 7.17 %, 7.17 %, 7.17 %, 6.17 %. | own calc, `tools/benchmark.py --grid` | `data/benchmark_grid.txt`, 7 % blocks | own | low (model) |

Every row has its excerpt in [`data/sources.md`](data/sources.md).

## Analysis

### 1. Which brokers permit automation (the terms filter)

Brokers that a Czech natural person can use fall into three groups.

- **Permitted, stated by the broker itself.** IBKR Ireland [4] (the IBIE Customer Agreement,
  version of 2 November 2026, contains no prohibition [3]), Lynx as an IBKR introducing broker
  [11], [12], Saxo [13], Freedom24 [18] and eToro [19], [20]. Saxo and eToro say it most
  directly: "Run automated trading on your own account" (Saxo) and an official bot-building
  guide plus terms that regulate "autonomous trading functionality" (eToro). IBKR does not
  write "you may" in the agreement but sells its API for exactly that purpose and its
  agreement does not forbid it. Freedom24's permission rests on its API marketing page; its
  general terms were not read in this run (medium).
- **Forbidden.** Trading 212 (API Terms and Invest Terms prohibit "Algorithmic Trading";
  reviewed run 20261211T1200, refined by run 20261212T0300, unreviewed) and Degiro (client
  agreement art. 5.5 and 5.6; reviewed run 20261210T0900).
- **No order API.** XTB (API switched off on 14 March 2025; reviewed run 20261210T0900). For
  Trade Republic, Scalable Capital, Lightyear, Revolut, Portu and Fio no official retail order
  API was found (search log #30); this is absence of evidence and is low confidence.

The pre-registered expectation held. One addition: eToro, which was a "possibly" in the
pre-registration, permits automation explicitly and charges no ETF commission.

### 2. What it costs per order and per year

Full table in `data/broker_order_costs.txt`. The fixed minimums decide everything below about
30 000 CZK per order:

| Order size (CZK) | IBKR Tiered | IBKR Fixed | Lynx (Gettex) | Saxo Classic | Freedom24 Smart | eToro | Trading 212, CZK account (reference) |
|------|------|------|------|------|------|------|------|
| 2 000 | 2.18 to 2.67 % | 3.67 % | 1.37 % | 3.67 % | ≥ 2.45 % | 0 % + FX | 0.15 % FX |
| 5 000 | 0.87 to 1.07 % | 1.47 % | 0.64 % | 1.47 % | ≥ 0.98 % | 0 % + FX | 0.15 % FX |
| 50 000 | 0.09 to 0.11 % | 0.15 % | 0.20 % | 0.15 % | ≥ 0.10 % | 0 % + FX | 0.15 % FX |
| 100 000 | 0.06 to 0.07 % | 0.07 % | 0.17 % | 0.08 % | ≥ 0.05 % | 0 % + FX | 0.15 % FX |

Costs that come on top:

- **Currency.** IBKR converts at about 0.03 % (auto) or 0.20 bp with a USD 2 minimum [8];
  converting a deposit once and holding EUR avoids per-trade FX. Lynx charges a minimum of
  125 CZK per conversion [12], which is 6.25 % of a 2 000 CZK deposit. Saxo charges 0.25 % [16].
  eToro charges 1 % on a CZK bank deposit into the USD account [22]; whether an EUR ETF bought
  from the USD balance converts again was not verified.
- **Holding costs.** Saxo's 0.15 % custody plus 25 % VAT (0.19 % a year) [15] alone exceeds the
  benchmark fund's 0.14 % OCF, unless securities lending is switched on (which run
  20261211T1800 advised against). IBKR and Lynx charge no inactivity fee [9], [12].
- **Data.** A month-end rule needs only end-of-day data. IBKR gives free delayed data but
  turns market data off below USD 500 of equity [5]; Lynx needs USD 200 for live data [12]. A
  monthly bot can take its prices elsewhere (the 18:00 run, Q-017), so the EUR 16.25 Xetra
  subscription is not a required cost.
- **Operation.** An IBKR API session needs a manual login every week [7]. That is harmless for a
  monthly rule but means a fully automated IBKR bot is not unattended in practice.

In the benchmark grid (key finding 16) the automated IBKR Tiered set-up needs a gross return
of 28 % to 60 % a year at the test sizes with 12 round trips, and 8.6 % to 11.2 % even with a
single round trip. At 50 000 CZK and 100 000 CZK it is cheaper than human-confirmed trading on
the user's CZK Trading 212 account (break-even 10.61 % against 12.11 % and 8.38 % against
10.94 % at 12 round trips), because the fixed EUR 1.78 is below 0.15 % FX per side from about
29 000 CZK per order (36 000 CZK if the standard exchange-fee row applies). At 1 to 2 round
trips the difference is under 1 point either way. The full grid (0, 4, 7, 10 %, 1 and 3 years,
volatile check) is in `data/benchmark_grid.txt`. Parameters: `--fee-fixed 43.57` (IBKR Tiered,
EUR 1.78) or `73.41` (IBKR Fixed, EUR 3.00) for the strategy, all other values default
(BENCHMARK.md: benchmark at Trading 212, strategy half spread 0.02 %, deposit FX 0.15 % for both
sides, which overstates IBKR's 0.03 %). A fixed CZK fee per order understates IBKR's cost at
100 000 CZK slightly (EUR 2.6 rather than 1.78), which changes no conclusion. Derivatives are
not involved, so `--active-small-sales-exemption` stays at the default.

### 3. The eToro exception

eToro is the only broker found that combines explicit permission for automation with no
commission and no minimum per ETF order. It does not fix the test-account problem yet, for
three reasons from its own pages: (a) a CZK deposit costs 1 % [22], more than six Trading 212
FX sides; (b) "some non-leveraged BUY positions in ETFs are also executed as CFDs" [21], and a
CFD is a derivative under Czech tax law, outside the 100 000 CZK and 3-year exemptions (run
20261210T0600) and outside the D2 lean "no CFDs"; (c) the API terms are a beta product [20].
Whether VWCE-class UCITS ETFs are available to Czech residents as real assets, whether a
Czech resident can hold the EUR local account, and the FX on each trade were not verified.
This is a new Inbox question; if all three come out well, eToro could host a fully automated
bot even at 2 000 to 5 000 CZK.

### 4. The passive path at IBKR

IBKR's commission-free programme for iShares ETFs (open to Czech residents) works only through
its Recurring Investment feature [6], [7], not through API orders, and is paid for by a 10 bps
payment from the fund manager. It is relevant to the 09:00 devil's-advocate run (an
alternative passive home), not to an automated bot.

### 5. Counter-arguments and limitations

- **Terms can be read too generously.** IBKR's agreement neither permits nor forbids
  automation in so many words; the permission is inferred from its API marketing and the
  absence of a prohibition. A narrower internal policy (for example the order efficiency
  ratio, search log #31 to #33) could exist, but at about 12 orders a year it cannot bind.
- **Exchange-fee row.** Whether IBKR charges the "ETFs – Retail" rate, waives it, or charges
  the standard EUR 0.90 minimum for a retail client's smart-routed order is not clear from the
  page [2]. The range EUR 1.78 to 2.18 covers both; a first paper or live fill would settle it.
- **Unverified items.** VWCE's unit price (brokers without fractions, Saxo and Freedom24, may
  not be able to buy one unit with 2 000 CZK), Freedom24's FX cost and general terms, eToro's
  per-trade FX and instrument list.
- **Point-in-time fees.** All fees were read on one day; the Lynx price list is dated 1. 10. 2026.

### 6. Deviations from the pre-registration

Confirmed: the list of brokers (with eToro added), the IBKR cost range, the conclusion that
full automation fits from roughly 30 000 to 50 000 CZK, and that data need not cost anything
for a monthly rule. Different: Lynx's own price list has no Xetra row and a 125 CZK FX minimum,
so Lynx is worse than IBKR direct at every size; the IBKR weekly re-login was not anticipated;
eToro turned out to permit automation explicitly. The strategy checklist (PROTOCOL 4.4) and
the `--project` output do not apply: this run assesses venues, not a strategy.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1/#2 IBKR Tiered minimum and Xetra fees (drive the cost table and the 29 000 CZK crossover) | [1], [2] raw text re-read | figures match the archive word for word | added "medium for which row applies" to #2 |
| #3 IBKR permits automation | [3] re-searched for "prohibit", "not permitted", "shall not", "may not use" (search log #36); [4] re-read | no prohibition; the only "shall not" on software concerns resale and reverse engineering | none |
| #14 eToro 1 % CZK deposit and ETF-as-CFD | [21], [22] re-rendered | match | none |
| Confidence caps | all rows | facts of record from official pages dated 2026 → high; #12 automation permission lowered to medium (marketing page only); #15 own calc → medium overall; #16 model → low | #12 split, #15 lowered |

Extra counter-evidence search: a search for a zero-commission EU broker with an order API
(search log #30) and for IBKR restrictions on automated retail accounts (#31 to #33). The
first found no new broker beyond eToro; the second found only the order-efficiency rule,
whose page could not be opened. The conclusion stands.

## Implications for EvilTrade

- **D4 (platform).** Confirms the current lean: the fully automated path exists only at a broker
  that permits it, and at the test sizes it costs 0.6 % to 3.7 % per order. IBKR Ireland
  direct (not via Lynx) is the realistic home for a fully automated bot once a single order is
  about 30 000 CZK or more, i.e. from the scaled account of about 50 000 CZK. Below that,
  human-confirmed or informed orders at Trading 212 (or passive AutoInvest) remain cheaper.
  Saxo (custody fee), Lynx (FX minimum, no Xetra) and Freedom24 (EUR 2 minimum) are dominated
  by IBKR. eToro is the one open lead for automation at test size (Inbox).
- **D1.** No change: nothing here creates an edge; at the test sizes automation itself costs
  more than the documented benefit of any monthly rule.
- **D6 (validation).** A fully automated micro live test at IBKR would pay about EUR 1.8 to 2.2
  per order (about 2 % of 2 000 CZK); the paper stage is free at IBKR as well. The weekly IBKR
  re-login fits a kill-switch and monitoring design (12:00 run).
- **Benchmark comparison.** At 50 000 to 100 000 CZK and 12 round trips the IBKR set-up needs
  8.4 % to 10.6 % gross against a 7 % benchmark, about 1.5 to 2.5 points less than
  human-confirmed orders on the user's CZK Trading 212 account; at 1 to 2 round trips the
  brokers are within 1 point of each other.
- Questions for the user: none.

## Open questions

Appended to the Inbox of `open-questions.md`:

- 2026-12-12 | 20261212T0600_Brokers-Permitting-Automated-Retail | Platforms and fees | D4, D2, D6 | P1 | eToro permits automated API trading and charges no ETF commission: for a Czech resident, are VWCE-class UCITS ETFs available as real (non-CFD) holdings via the API, can the user hold the EUR local account (or what FX applies per trade from the USD account), and what does a 2 000 to 5 000 CZK automated set-up cost all-in? If acceptable, full automation becomes possible at test size.
- 2026-12-12 | 20261212T0600_Brokers-Permitting-Automated-Retail | Platforms and fees | D4, D6 | P3 | Which Xetra exchange-fee row (ETF standard EUR 0.90 minimum, "ETFs – Retail" EUR 0.50, or waived) does IBKR Ireland charge on a smart-routed retail ETF order? Check on the first paper or live fill; decides EUR 1.78 versus 2.18 per order.

## Sources

Accessed 2026-12-12. Run references (reviewed unless noted): 20261210T0900 (Degiro, XTB,
earlier IBKR and Saxo fees), 20261210T1800 (EUR/CZK rate, IBKR data), 20261211T1200
(Trading 212 prohibition), 20261211T1800 (securities lending), 20261212T0300 (unreviewed).

1. Interactive Brokers Ireland, "Commissions: Stocks, ETFs, Warrants – Europe", https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, official page.
2. Interactive Brokers Ireland, "Xetra (IBIS) Fees", https://www.interactivebrokers.ie/en/accounts/fees/IBIS-StkFees.php?nhf=T, official page.
3. Interactive Brokers Ireland Limited, "Customer Agreement", form 4750, 2 November 2026, https://www.interactivebrokers.ie/Universal/servlet/Registration_v2.formSampleView?formdb=4750, full text.
4. Interactive Brokers Ireland, "IB API", https://www.interactivebrokers.ie/en/trading/ib-api.php, official page.
5. Interactive Brokers Ireland, "Market Data Pricing", https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php, official page.
6. Interactive Brokers Ireland, "Vanguard" commission-free ETFs, https://www.interactivebrokers.ie/en/etf/no-fees/vanguard.php, official page.
7. Interactive Brokers Ireland, "BlackRock iShares" commission-free ETFs, https://www.interactivebrokers.ie/en/etf/no-fees/blackrock-ishares.php, and "Commission-Free ETFs", https://www.interactivebrokers.ie/en/trading/commission-free-etfs-mkt.php, official pages.
8. Interactive Brokers Ireland, "Commissions: Spot Currencies", https://www.interactivebrokers.ie/en/pricing/commissions-spot-currencies.php, official page.
9. Interactive Brokers Ireland, "Required Minimums", https://www.interactivebrokers.ie/en/accounts/required-minimums.php, official page.
10. Interactive Brokers, TWS API docs, "Daily & Weekly Reauthentication", https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/daily-weekly-reauthentication, official page.
11. LYNX, "Obchodní platformy", https://www.lynxbroker.cz/obchodni-platformy/, and "Trading software", https://www.lynxbroker.com/trading-software/, official pages.
12. LYNX B.V., "Seznam Poplatků a Služeb pro Zákazníky LYNX B.V.", valid from 1. 10. 2026, https://documents.lynxbroker.com/documents/IE/CZ_List_of_Prices_and_Services_CZ.pdf, full text; and "Poplatky", https://www.lynxbroker.cz/poplatky/, official page.
13. Saxo Bank Support, "Can I use OpenAPI for personal use?", updated 9 Nov 2026, https://saxobank.zendesk.com/hc/en-us/articles/4416505486481-Can-I-use-OpenAPI-for-personal-use, official page.
14. Saxo Developer Portal, "Direct clients: request for OpenAPI application credentials for the live environment", https://www.developer.saxo/openapi/learn/direct-clients-request-for-openapi-application-credentials-for-the-live-environ, official page.
15. Saxo, "Ceník akcií" (cs-CZ), https://www.home.saxo/cs-cz/rates-and-conditions/stocks/commissions, official page (table rendered in a browser).
16. Saxo, "Souhrnné poplatky a sazby" (cs-CZ), https://www.home.saxo/cs-cz/rates-and-conditions/commissions-charges-and-margin-schedule, official page.
17. Freedom24, "Service Plans", https://freedom24.com/tariffs, official page.
18. Freedom24, "API / FIX connection", https://freedom24.com/api-fix-connection?site_lang=en, official page.
19. eToro, "Getting Started with the eToro API (v1)", https://builders.etoro.com/learn/getting-started-with-etoro-api.md, and "Building an Algo Trading Bot", https://builders.etoro.com/learn/building-an-algo-trading-bot.md, official pages.
20. eToro, "Builders' Economy" terms, 17 Feb 2026, https://www.etoro.com/wp-content/uploads/2026/03/Master_eToro_Builders_Economy_Terms_17-Feb-2026-clean_R.pdf, full text.
21. eToro, "Fees", https://www.etoro.com/trading/fees/, official page.
22. eToro, "Conversion fees", https://www.etoro.com/trading/fees/conversion/, official page.

Leads not accessed: IBKR Order Efficiency Ratio pages (https://www.interactivebrokers.com/docs/general/order-types/notes-limitations/order-efficiency-ratio, 404; https://ibkb.interactivebrokers.com/es/node/1343, no article text); Freedom24 fee schedule PDFs (login required, e.g. https://freedom24.com/download/documents/900/Appendix_6_Fee_Schedule_15122025); CNB daily fixing (connection closed); Börse Frankfurt VWCE quote page (empty render); Saxo ETF commissions and FX pages (404).
