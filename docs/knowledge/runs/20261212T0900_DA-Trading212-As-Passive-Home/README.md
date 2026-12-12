# Devil's advocate: is Trading 212 the right home for the passive default and for human-confirmed orders?

- Run: 20261212T0900_DA-Trading212-As-Passive-Home
- Status: complete
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-047, Q-059, Q-060, Q-030   Decisions: D4, D1
- Research question: Is Trading 212 really the cheapest and safest home for the passive default and for human-confirmed orders of this user over 1 to 10 years, or does another set-up (EUR-denominated account, IBKR, a Czech bank's or broker's ETF savings plan) win after FX, fees, tax and operational risk?
- Devil's advocate: yes (positive direction; target: D4 lean "Trading 212 for the passive default and human-confirmed orders")

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The lean survives for the **passive default** but only
  narrowly on cost and with caveats on risk; it is **weakened for human-confirmed orders**.
  (1) Passive: at 2 000 to 100 000 CZK and 1 to 10 years, Trading 212 (no commission, 0.15 %
  FX per conversion, no custody fee, AutoInvest) is the cheapest or tied-cheapest set-up for
  a monthly or one-off VWCE plan. The FX on a CZK account costs about 0.15 % per buy and
  0.15 % at the final sale, about 0.03 % a year over 10 years, so an EUR account saves almost
  nothing for a passive plan. Alternatives I expect to lose on cost: IBKR (EUR 1.25 minimum,
  or commission-free iShares only through the recurring-investment feature), XTB (0.5 % FX on
  a CZK account), Fio e-Broker (commission minimum and about 3 % FX spread), Czech bank
  savings plans and robo-advisers (Portu, bank funds: about 0.5 % to 1.5 % a year), Revolut
  (commission above a free allowance, FX limits), and Trade Republic / Scalable / Lightyear if
  they serve Czech residents at all (EUR 1 per order or FX on deposit, but free savings plans
  could tie or beat Trading 212 for an EUR-funded user). I expect a free EUR savings plan at
  Trade Republic or Scalable, if available to Czech residents, to be the strongest cost
  challenger; the gap is small (a few tenths of a percent once, not per year).
  (2) Operational risk: Trading 212 terms allow closing an account at its discretion and
  liquidating fractions on closure or transfer; this creates a forced, possibly taxable sale
  (Q-060). I expect that a forced sale is a normal disposal under ITA s. 10 (taxable unless
  the lot was held more than 3 years or the year's gross proceeds stay at or below
  100 000 CZK), and that a transfer of whole units in kind is not a disposal. I expect no
  public regulator enforcement record that makes Trading 212 markedly riskier than IBKR.
  (3) Human-confirmed orders: today's 03:00 run (unreviewed) reads ESMA's briefing as treating
  a program-built, user-approved order as algorithmic trading, so the "human-confirmed orders
  at Trading 212" half of the lean is weaker than D4 states; the cost advantage there is also
  undercut by 0.15 % FX per side on the CZK account (3.6 % a year at 12 round trips), which an
  EUR primary account would remove if a Czech resident can have one (Q-047, uncertain).
- Why this prior: reviewed runs 20261210T0900 (fees), 20261210T1500 (benchmark at Trading
  212), 20261211T1200 (terms, one account per client, primary currency fixed),
  20261211T1800 (counterparty, fraction liquidation); unreviewed runs 20261212T0300 and
  20261212T0600 (brokers permitting automation and per-size costs). My background knowledge
  says Trade Republic and Scalable serve a limited list of EU countries, possibly not the
  Czech Republic.
- What would refute or change it: (a) an alternative available to a Czech resident with free
  or near-free EUR ETF savings plans and cheaper or no FX (would knock out "cheapest");
  (b) evidence that a Czech resident can open an EUR primary account at Trading 212 only by
  closing the CZK one, or cannot at all (changes the human-confirmed cost picture);
  (c) regulator enforcement, fines, documented account freezes or outages at Trading 212
  materially worse than at alternatives (knocks out "safest"); (d) a tax rule that makes a
  forced fractional liquidation worse than a normal sale; (e) a hidden Trading 212 cost
  (inactivity, custody, minimum order, deposit fee for bank transfer in CZK).
- Search plan: Trading 212 help centre and terms (currencies per country, account closure,
  deposit fees, AutoInvest minimums, fraction liquidation); price lists and country
  availability of Trade Republic, Scalable Capital, Lightyear, Revolut, XTB (investment plans),
  Fio e-Broker, IBKR (recurring investments), Portu and a Czech bank's ETF or fund savings
  plan; regulator registers and enforcement pages (CySEC board decisions, FCA final notices,
  ČNB list of notified firms); ITA (zakonyprolidi.cz) s. 4(1)(w) and s. 10 for forced sales
  and transfers in kind. Key terms: "Trading 212 primary currency Czech Republic EUR",
  "Trade Republic countries", "Scalable Capital available countries", "Lightyear Czech",
  "CySEC Trading 212 fine", "FCA Trading 212", "Trading 212 account closed without notice".
  Opposite-answer searches (against the lean): "cheaper than Trading 212 ETF savings plan
  Czech", "Trading 212 CySEC settlement", "Trading 212 outage", "Trading 212 account
  restricted". Calculations with `tools/benchmark.py --grid` and a small script in `data/`.

## TL;DR

The lean **survives for the test account and survives in substance for the scaled account,
but its wording has to change.** Trading 212 is the cheapest home for a passive VWCE plan at
2 000 to 5 000 CZK (about 0.34 % explicit cost on a lump sum held one year, 0.6 % over ten),
and its account is safe enough for these sizes. It is no longer the cheapest from about
7 600 CZK (a Revolut ETF Investment Plan, if the user's ETF is eligible) or about 44 000 CZK
(IBKR's commission-free iShares plan), but the saving is 0.25 to 0.55 points once, about
0.03 to 0.05 points a year over ten years, so not a reason to move. The bigger finding is that
the user's existing CZK account is **multi-currency**: orders entered in the app can be paid
from an EUR balance with no per-trade FX, so the 0.15 % per side that made human-led orders
expensive applies only to the API, Pies and AutoInvest. An EUR primary account (Q-047) is
therefore unnecessary. The "human-confirmed orders" half of the lean is weakened by today's
03:00 run (unreviewed) and should read "human-entered orders".

## Key findings

All sources accessed 2026-12-12. Excerpts in [`data/sources.md`](data/sources.md),
calculations in [`data/passive_home_costs.txt`](data/passive_home_costs.txt) and
[`data/benchmark_grid.txt`](data/benchmark_grid.txt).

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | A Trading 212 Invest account is multi-currency: the primary currency "can't be changed", but the client "can hold funds and trade in any of the supported currencies" (CZK and EUR among them), deposit in any of them, and "Pay no FX fees on your trades by selecting the asset's currency". One account per client. | [1], [2], [4], [5] | [1] sections "What is a primary currency?", "Can I select the deposit currency?", "Can I select the currency when placing orders?"; [5] | primary | high |
| 2 | Pies and AutoInvest use only the primary currency; contributions, withdrawals and dividend reinvestment in a Pie pay "our standard FX fee of 0.15%". | [1], [2], [3] | [1] "Do Pies support multi-currency balances?"; [2] "Are there any limitations?"; [3] pie question | primary | high |
| 3 | Trading 212: no commission on Invest; bank transfers and instant bank transfers free, card and similar deposits free only up to "2,000 GBP/EUR in total", then "0,7%"; no inactivity fee. | [6] | both articles, full text | primary | high |
| 4 | Fractions at Trading 212 "are not transferable" and are liquidated if the account is closed or transferred (Invest Terms 11.12.2026 cl. 13.3); the help centre adds that in an outgoing transfer of an Invest account the fractions "remain in your Trading 212 account" to be sold by the client; transfers of whole shares are free. | [7], [8] | [7] cl. 13.3; [8] fractional question, "Invest accounts" line | primary | high |
| 5 | Trading 212 may terminate the agreement with "at least 30 days' notice" and is "not obliged to provide any grounds", immediately for breach, force majeure, suspected fraud or failed KYC, and without notice after 180 days of inactivity with a zero balance. | [7] | cl. 38.1, 38.2, 38.6, 38.7 | primary | high |
| 6 | Revolut (RSEUAB): recurring buys in ETF Investment Plans pay no commission and do not use the allowance; other trades cost "EUR 1.00 per transaction" outside the allowance (Standard plan allowance 0); no custody fee; Standard plan FX limit "€1,000.00" a month, "1% above the basic FX fee" beyond it. | [10], [11] | [10] cost tables (4), (5), Table 1; [11] (4) | primary ([10], 2026) and primary-old ([11], May 2025) | high for the fee rules ([10]); medium for the plan mechanics ([11] older than 12 months) |
| 7 | Revolut's investor protection is up to EUR 22 000 (Lithuanian scheme); foreign securities sit in an omnibus account at a foreign custodian. | [12] | Section I end; Section II first paragraph | primary-old (applies from 25 Jan 2024) | medium |
| 8 | IBKR Ireland's commission-free iShares programme (buys only via the Recurring Investment Feature) is open to residents of the Czech Republic and lists iShares MSCI ACWI UCITS ETF USD (Acc). | [13] | "Important Fund Disclosures"; ETF list | primary | high |
| 9 | XTB (CZ): no commission on shares and ETFs up to EUR 100 000 a month, currency conversion 0.5 %; investment plans are free, but an ETF in another currency than the account pays the 0.5 % conversion; EUR and USD accounts exist. | [14], [15] | [14] "Investiční podmínky", deposit FAQ; [15] full text | primary | high |
| 10 | Portu "Portfolia" cost 1,00 % a year below 0.5 mil. CZK (Bronze level), price list effective 1. 9. 2026. | [16] | Úrovně účtu; part I table | primary | high |
| 11 | Lightyear does not serve Czech residents (Czech Republic absent from its list of countries). Trade Republic and Scalable Capital could not be checked on official pages. | [17] | "Where personal accounts are available" | primary | high (Lightyear); not verified (others) |
| 12 | Explicit platform cost of a lump sum in VWCE-class ETF (7 % gross, own model): one year: Trading 212 0.34 % at every size; Revolut ETF plan 1.24 / 0.51 / 0.07 / 0.05 % at 2 000 / 5 000 / 50 000 / 100 000 CZK; IBKR 7.03 / 2.83 / 0.30 / 0.16 %; XTB on CZK account 1.09 %; Portu 1.07 %; Fio 15.89 to 6.53 %. Ten years: Trading 212 0.62 %, Revolut 1.26 / 0.53 / 0.09 / 0.06 %, IBKR 8.88 / 3.57 / 0.39 / 0.22 %, XTB 1.97 %, Portu 18.55 %. Revolut matches Trading 212 at about 7 600 CZK, IBKR at about 44 000 CZK. | own calc from #3, #6, #8 to #10 | `data/passive_home_costs.txt` | own (recomputes primary inputs, plus two assumptions) | low |
| 13 | Orders entered in the app and paid from an EUR balance (no per-trade FX) need 7.31 % gross to match the 7 % benchmark at 12 round trips a year (2 000 CZK, 1 year), against 10.91 % when each order converts from CZK at 0.15 % (API, or app orders from the CZK balance); at 1 round trip 6.87 % against 7.17 %. | own calc, `tools/benchmark.py --grid` | `data/benchmark_grid.txt`, 7 % blocks | own | low (model), high (inputs) |
| 14 | ESMA: "derivatives on fractions of shares are not corporate shares", and firms should not call them fractional shares. | [18] | press release, para. 1 | primary-old (2023) | medium |
| 15 | The Czech exemptions apply to "úplatný převod cenného papíru" (100 000 CZK gross proceeds a year, § 4(1)(t); more than 3 years, § 4(1)(u)); the law has no special rule for a forced sale, so a liquidation of fractions is treated like any sale. Whether a fractional entitlement held on trust counts as a "cenný papír" was not answered by any official source found. | [19] | § 4 odst. 1 písm. t), u), version 157 | primary (law) for the wording; own inference for fractions | high for the wording, low for fractions |
| 16 | Platform outages happen: Trading 212 could not trade for clients for "around five hours" on 27 January 2021, and GME was restricted to sell-only on 28 January because of its broker's capital requirements; the UK ombudsman did not uphold the complaint. No regulator enforcement against Trading 212 was found. | [20] | decision text, investigator's findings | primary-old (2021 event) | medium |

## Analysis

### 1. Is Trading 212 the cheapest passive home?

The comparison uses the explicit platform costs a passive VWCE-class holder actually pays:
currency conversion, commission, custody or management fee, and a half spread of 0.01 % per
side for exchange-traded set-ups. Tax is left out because it is the same for all homes as long
as the holding is a security (but see section 4).

- **At 2 000 to 5 000 CZK Trading 212 wins clearly** (#12). Its only costs are 0.15 % on the
  way in and 0.15 % on the way out (#2, #3). Revolut's EUR 1 sale commission is 1.24 % of a
  2 000 CZK holding; IBKR's FX minimum and sale minimum are 7 %; XTB pays 0.5 % each way on a
  CZK account; Portu charges 1 % every year; Fio's FX spread alone is about 3 % each way
  (reviewed run 20261210T0900).
- **From about 7 600 CZK a Revolut ETF Investment Plan is cheaper**, and from about 44 000 CZK
  IBKR's free iShares plan too (#12). At 50 000 CZK the gain over Trading 212 is about
  0.27 points once (0.07 % against 0.34 %), at 100 000 CZK about 0.29 points; over ten years
  about 0.5 points in total, about 0.05 points a year. That is below the uncertainty of the
  inputs: Revolut's "basic FX fee" inside the EUR 1 000 monthly limit is not quantified in its
  documents (assumed 0), and a lump sum above that limit pays 1 % on the excess unless it is
  converted in monthly steps (#6; the unstaged row in `data/` shows 1.2 % to 1.7 %). The
  eligibility of VWCE or an equivalent in Revolut's plan for a Czech resident was not
  verified (revolut.com returned 403). IBKR's free buys cover iShares only (#8), so the
  benchmark fund would change to iShares MSCI ACWI, whose TER was not checked in this run.
- **Monthly plans** favour Trading 212 and Revolut; IBKR is ruled out below about 50 000 CZK
  a year because each monthly CZK conversion costs at least USD 2 (#12, monthly table;
  own assumption USD 2 ≈ 42 CZK).

So "cheapest" is true for the test account and false, but immaterial, for the scaled account.

### 2. EUR account (Q-047) and the cost of human-led orders

The help centre answers Q-047 differently than the earlier runs assumed (#1, #2). The user does
not need an EUR primary account: the existing CZK account can hold EUR, and an order placed in
the app in the asset's currency pays no FX. The 0.15 % per side remains for (a) API orders,
because the API trades only in the primary currency (reviewed run 20261211T1200, row 6), and
(b) Pies and AutoInvest (#2). For a passive plan this changes nothing: every koruna has to be
converted once either way, so AutoInvest's 0.15 % per contribution equals converting manually.
For a low-frequency rule whose orders the user types into the app, it removes most of the
cost: at 12 round trips the break-even falls from 10.91 % to 7.31 % gross against the 7 %
benchmark (#13); at 1 to 2 round trips from about 7.2 to 7.5 % to about 6.9 %. A second account
in EUR is also not allowed (#5).

### 3. Is Trading 212 the right home for "human-confirmed" orders?

Not as D4 words it. Today's 03:00 run (unreviewed, run 20261212T0300) found that ESMA reads a
program-built order approved by a click as still algorithmic, and that only an order whose
parameters the user sets is clearly outside the prohibition. Combined with section 2, the
compliant and cheap path at Trading 212 is: the program **informs**, the user **enters** the
order in the app from the EUR balance. That is acceptable for 1 to 12 orders a year (user
answer U-4). A one-click approval flow through the API is both the contested design and the
expensive one (per-trade FX). A design that needs the API must go to a broker that permits
automation (run 20261212T0600, unreviewed: IBKR and others, minimum fees).

### 4. Operational and tax risk

- **Termination and freezes.** Trading 212 can end the relationship on 30 days' notice without
  reasons (#5); restrictions on single instruments and short outages have happened (#16). For
  a passive holder the damage is a forced exit at a random time: whole shares can be moved free
  of charge (#4) and, by own inference, stay untaxed (a transfer between one's own accounts
  is no "úplatný převod" under § 4(1)(t)/(u), #15; low confidence), while fractions must be sold (#4). No CySEC or FCA enforcement against
  Trading 212 was found (search log #4, #22); this is absence of evidence. IBKR and Revolut have
  comparable termination rights in practice (not read in this run).
- **Forced sale of fractions (Q-060).** The law knows only "úplatný převod" (#15), so a forced
  liquidation is taxed like a voluntary sale: exempt if that year's gross proceeds stay at or
  below 100 000 CZK or the lot was held more than 3 years, otherwise taxable at 15 %. At the
  test and scaled sizes the 100 000 CZK rule usually covers it. **New risk found:** a Trading 212
  fraction is a beneficial interest held on trust (reviewed run 20261211T1800), and a search
  result pointed to a legal commentary (epravo.cz) on whether the time test applies to
  fractions; the article was not accessible, so it is a lead, not evidence. ESMA treats derivative fractions as "not corporate shares" (#14); Trading
  212's trust structure is not a derivative, but no Czech official guidance on its tax status
  was found. At 2 000 CZK the whole holding may be a fraction of one VWCE unit, so this matters
  for the 3-year exemption (not for the 100 000 CZK rule if proceeds stay small). Inbox Q.
- **Counterparty.** Trading 212 (Cyprus ICF, EUR 20 000, 90 %; reviewed run 20261211T1800) and
  Revolut (EUR 22 000, #7) are similar; the scaled maximum (about EUR 4 100) is far below
  both.

### Counter-arguments and limitations

- The strongest case against the lean: at 50 000 to 100 000 CZK, Revolut's plan is cheaper and
  holds VWCE-class funds with free buys. If the user later keeps the account for decades and
  adds to it monthly, the 0.15 % on every contribution at Trading 212 adds up to about 0.15 % of
  all money ever invested, against EUR 1 per sale at Revolut. This is a real but small edge
  (well under 0.1 point a year).
- Inputs not verified here: the per-country currency list of Trading 212 (website behind a
  Cloudflare check; the help centre names CZK and EUR as supported currencies and the user
  already holds a CZK account), Revolut's weekday FX markup and plan eligibility for Czech
  residents, iShares ACWI TER, Trade Republic and Scalable availability.
- Own assumption USD/CZK about 21 for IBKR's FX minimum; EUR/CZK 24.47 from reviewed run
  20261210T1800.

### Deviations from the pre-registration

- Confirmed: Trading 212 cheapest at test sizes; tiny FX saving for passive; forced sale is an
  ordinary sale; no enforcement record; human-confirmed half weakened.
- Not expected: the multi-currency feature makes an EUR account unnecessary for app orders
  (the pre-registration assumed every non-API order on a CZK account pays per-trade FX).
- Not expected: the strongest cost challenger is Revolut, not Trade Republic or Scalable (the
  latter two could not be confirmed as available at all; Lightyear is not).
- Not expected: the tax status of fractions as a possible weak point of the 3-year exemption.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 multi-currency, no FX in asset currency | [1], [2] re-fetched via JSON API | Byte-identical to first fetch; quotes match word for word | none |
| #2 Pies only in primary currency, 0.15 % | [1] re-fetched | Match | none |
| #6 Revolut EUR 1 per trade, FX limit EUR 1 000, 1 % above | [10] re-downloaded | PDF byte-identical; quotes match | Lowered plan mechanics to medium because [11] is older than 12 months |

Extra counter-evidence search: Revolut's investor protection and custody (search log #26),
to test whether the cheaper challenger is also as safe; it is similar (EUR 22 000 scheme,
omnibus custody). Confidence caps checked against PROTOCOL 4.3: own calculations low;
[11], [12], [14], [18], [20] older than 12 months capped at medium; no row relies on a
third-party copy.

## Implications for EvilTrade

- **D4**: keep Trading 212 as the home of the passive default for the test account and for
  the scaled account (cost difference to Revolut or IBKR at 50 000 to 100 000 CZK is about
  0.05 point a year, below input uncertainty). Rephrase the lean from "human-confirmed orders"
  to "human-entered orders in the app, paid from an EUR balance"; drop the need for an EUR
  primary account (Q-047 answered). An API-driven or one-click design belongs at a broker that
  permits automation. Revolut ETF plan is a cheaper fallback from about 7 600 CZK if its
  eligibility is confirmed.
- **D1**: the once-a-month overlay (U-6) gets cheaper: break-even at 1 to 2 round trips about
  6.9 % against the 7 % benchmark when orders are entered from the EUR balance, so the overlay's
  cost is now dominated by tax and timing, not FX.
- **D7**: prefer whole ETF units once the account allows (already a risk rule from run
  20261211T1800); now also a tax reason, pending Q below.
- **Benchmark**: unchanged (VWCE at Trading 212, one conversion in and out); `BENCHMARK.md`
  already models it that way.
- Questions for the user: None new. (When convenient: the user can check in the app that the
  CZK account shows an EUR balance option; that confirms #1 for a Czech resident.)

## Open questions

Appended to the Inbox of `open-questions.md`:

- Czech tax status of fractional ETF holdings (Trading 212 beneficial interest on trust,
  Revolut and IBKR fractions): do § 4(1)(t) and (u) exemptions apply; any GFŘ or KV KDP
  guidance? Decision D7, D4. Suggested P2.
- Revolut ETF Investment Plans for a Czech resident: is VWCE or another FTSE All-World / MSCI
  ACWI accumulating ETF eligible, what is the weekday "basic FX fee" inside the EUR 1 000
  limit, how are fractions held and can positions be transferred out? Decision D4 (scaled
  passive home). Suggested P3.

## Sources

1. Trading 212 Help Centre, "What is a multi-currency account?", updated 2026-12-03, https://helpcentre.trading212.com/hc/en-us/articles/11669719976093, accessed 2026-12-12, official page.
2. Trading 212 Help Centre, "Can I choose the currency in which to buy/sell assets for Invest accounts?", updated 2026-12-03, https://helpcentre.trading212.com/hc/en-us/articles/34159237080861, accessed 2026-12-12, official page.
3. Trading 212 Help Centre, "What is the FX fee? (Invest & Stocks ISA)", updated 2026-10-06, https://helpcentre.trading212.com/hc/en-us/articles/360018909758, accessed 2026-12-12, official page.
4. Trading 212 Help Centre, "Can I change my account's primary currency?" (360007308078, updated 2026-12-02) and "How do I select my Trading 212 account currency?" (11700242769565, updated 2026-12-05), https://helpcentre.trading212.com/hc/en-us/articles/360007308078, accessed 2026-12-12, official page.
5. Trading 212 Help Centre, "Can I have two accounts on the platform?", updated 2026-12-07, https://helpcentre.trading212.com/hc/en-us/articles/360008603397, accessed 2026-12-12, official page.
6. Trading 212 Help Centre, "What are the fees for funding my account?" (360007139838, updated 2026-12-01) and "Is there an inactivity fee?" (360007303418, updated 2026-11-26), accessed 2026-12-12, official page.
7. Trading 212 Markets Ltd, "Invest Terms", 11.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-12, full text.
8. Trading 212 Help Centre, "What is a portfolio transfer?" (16105401083805, updated 2026-12-10) and "What happens when I have an outgoing transfer request?" (39018291970205, updated 2026-12-01), accessed 2026-12-12, official page.
9. Trading 212 Help Centre, "Pies & AutoInvest - Introduction", updated 2026-12-10, https://helpcentre.trading212.com/hc/en-us/articles/30661163244317, accessed 2026-12-12, official page.
10. Revolut Securities Europe UAB, "Ex-Ante Costs & Charges Disclosure, ETFs listed in EEA", v6.0 (PDF modified 2026-04-30), https://cdn.revolut.com/legal/terms/RSEUAB/ex-ante-costs-report-ETFs-v6.0-EN.pdf, accessed 2026-12-12, full text.
11. Revolut Securities Europe UAB, "Ex-Ante Costs & Charges Disclosure, ETF Investment Plans", v2.0 NL-EN (May 2025), https://cdn.revolut.com/legal/terms/RSEUAB-ex-ante-costs-report-ETFs-Investment-Plan-v2.0-NL-EN.pdf, accessed 2026-12-12, full text.
12. Revolut Securities UAB, "Description of Services, Financial Instruments and Risks", v2.1.0 (from 25 January 2024), https://cdn.revolut.com/terms_and_conditions/pdf/description_of_services_financial_instruments_and_risks_372e2757_2.1.0_1708351261_en.pdf, accessed 2026-12-12, full text.
13. Interactive Brokers Ireland, "BlackRock iShares" commission-free ETFs, https://www.interactivebrokers.ie/en/etf/no-fees/blackrock-ishares.php, accessed 2026-12-12, official page.
14. XTB, "Účet a poplatky" (CZ), https://www.xtb.com/cz/ucet-a-poplatky, accessed 2026-12-12, official page.
15. XTB Help Centre, "Investment Plans – Fees and Commissions", updated 2026-08-11, https://www.xtb.com/en/help-center/investment-plans/investment-plans-fees-and-commissions, accessed 2026-12-12, official page.
16. WOOD Retail Investments a.s. (Portu), "Ceník", effective 1. 9. 2026, https://portu.cz/documents/download/generaldocument/CZ/PriceList, accessed 2026-12-12, full text.
17. Lightyear Help Centre, "What services do you offer and where?", https://lightyear.com/en/help/getting-verified/what-services-do-you-offer-and-who-is-eligible, accessed 2026-12-12, official page.
18. ESMA, "ESMA publishes guidance on fractional shares", 28 March 2023, https://www.esma.europa.eu/press-news/esma-news/esma-publishes-guidance-fractional-shares, accessed 2026-12-12, official page.
19. Act No. 586/1992 Coll., Income Tax Act, version 157 (01.08.2026 to 31.12.2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-12, full text.
20. Financial Ombudsman Service (UK), decision DRN-3369373, https://www.financial-ombudsman.org.uk/decision/DRN-3369373.pdf, accessed 2026-12-12, full text.

Also relied on (earlier runs, not re-opened unless stated): reviewed runs 20261210T0900 (Fio
fees and FX), 20261210T1800 (EUR/CZK 24.47), 20261211T1200 (API trades only in the primary
currency), 20261211T1800 (trust structure of fractions, ICF cover); unreviewed runs
20261212T0300 (algorithmic-trading definition) and 20261212T0600 (IBKR sale and FX
minimums; the iShares page was re-opened as [13]).

Leads not accessed: Trade Republic support article on countries
(https://support.traderepublic.com/en-de/701-Why-do-I-have-to-be-a-permanent-resident-to-open-an-account,
JS page / redirect); Scalable Capital factsheet PDF (download returned HTML); revolut.com and
help.revolut.com Czech pages (403); epravo.cz "Nástin problematiky tzv. frakčních akcií"
(403); Trading 212 website currency list per country (Cloudflare).
