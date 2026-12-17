# Money-market ETF as the cash of an IBKR futures account

- Run: 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-129, Q-108 (collateral part)   Decisions: D4, D7, D1
- Research question: Can the idle cash of an IBKR Ireland futures account sit in an EUR overnight-rate money-market UCITS ETF that still counts towards futures margin (haircut, margin treatment, forced-liquidation risk), what does it yield after TER and spreads against IBKR's cash interest rule, and how is its gain taxed next to futures for a Czech natural person?
- Devil's advocate: no
- Length: about 2 700 words of text plus tables and source list (soft limit 3 000).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Margin mechanics.* At IBKR futures sit in the commodities segment and stocks/ETFs in the
     securities segment of the same account. Futures margin and daily variation are settled in
     **cash** in the commodities segment; an ETF does not count there directly. In a margin
     account IBKR sweeps excess funds between segments, and the loan value of ETFs in the
     securities segment can cover a cash shortfall, but only by **borrowing** (a debit balance
     charged at IBKR's debit rate, about benchmark + 1.5 %). Expected: "the ETF counts towards
     futures margin" is true only indirectly, through a margin loan; the workable design is
     to keep cash of about initial margin plus a buffer (for example 2 to 3 times the
     maintenance margin, roughly 10 % to 20 % of the futures notional) and put the rest
     (80 % to 90 % of the account) into the money-market ETF, rebalanced by the bot.
  2. *Haircut.* Under IBKR's Reg T-style rules for EU clients a long ETF position has a loan
     value of about 75 % (25 % maintenance), maybe more for leveraged/volatile ETFs; a
     money-market ETF gets no special treatment. Forced liquidation happens only if the
     account as a whole falls below maintenance, which at ≤1x is far away.
  3. *Yield.* EUR overnight-rate ETFs (Xtrackers II EUR Overnight Rate Swap 1C, Amundi EUR
     Overnight Return) track €STR minus about 0.10 % TER, plus a small spread of about
     1 to 3 bps per round trip on Xetra. Against IBKR's rule (0 % on the first EUR 10 000,
     NAV-proportional below USD 100 000, BM − 0.5 % above), the ETF adds about 1.5 to 2 points
     a year on the invested cash at 250 000 to 500 000 CZK, roughly as run 20261216T1800
     assumed (unreviewed numbers).
  4. *Tax.* The ETF is a security (§ 10(1)(b) point 2); futures are a different kind (point 3),
     so a futures loss cannot offset the ETF gain and vice versa. An accumulating ETF is taxed
     only on sale; units held over 3 years are exempt (§ 4(1)(w)). Frequent selling to meet
     margin calls makes some of the gain taxable, but the amounts are small. The EUR/CZK move
     enters the CZK gain of the ETF.
  5. *Alternative.* Keeping only margin plus buffer at IBKR and the rest at a Czech bank or in
     short government bills may be as good or simpler; I expect it to be comparable, with
     transfer delays as its main risk.
- **Why this prior:** IBKR's segment structure and Reg T margin are well known; run
  20261216T1800 (unreviewed) found the interest rule; run 20261213T1500 (reviewed) found EUR
  money-market ETFs with TER about 0.10 %; run 20261215T1800 (reviewed) found that derivatives
  and securities are different kinds of § 10 income.
- **What would refute or change it:** an IBKR page saying securities (or UCITS ETFs) count
  directly as futures margin collateral without a loan, or that EU retail clients at IBKR
  Ireland cannot hold futures and ETFs in a margin account together (cash account only), or
  that a debit is created automatically and costs more than the yield; an ETF yield well below
  €STR − TER (swap costs, tracking); a legal source that puts derivatives and securities in the
  same kind, or that denies the time test to money-market ETFs.
- **Search plan:** IBKR (interactivebrokers.ie / .com) pages on futures margin, segments,
  "excess funds sweep", margin account eligibility for EU retail, interest rates and debit
  rates, ETF margin requirements; Xtrackers and Amundi factsheets/KIDs (TER, tracking, swap
  fee) and Deutsche Börse Xetra liquidity data if available; ECB €STR page; Income Tax Act
  § 4(1)(w), § 10 (zakonyprolidi.cz), Financial Administration guidance. Key terms: "IBKR
  futures margin securities collateral", "commodities segment cash", "excess funds sweep",
  "Xtrackers EUR overnight rate swap TER tracking difference", "€STR". **Counter-searches:**
  "IBKR stocks cannot be used for futures margin", "IBKR futures margin call liquidation
  securities segment", "money market ETF tracking difference negative swap cost", and whether
  the 3-year time test applies to money-market ETFs.

## TL;DR

A money-market ETF **cannot serve as futures margin at IBKR**: IBKR does not hold securities in the
commodities segment as margin collateral, cash is the only asset moved between the segments, cash
held there earns no interest, and IBKR Ireland liquidates without a margin call (#1, #2, #3, #5).
The workable design is a **split**: keep cash at IBKR equal to the futures margin plus a buffer
(about 12 % to 26 % of the account), and put the rest (74 % to 88 %) in an EUR overnight-rate ETF,
which has tracked compounded €STR within about 0.02 points a year and yields about 2.4 % now
(#7 to #10). That raises the account's cash yield from 0.00 / 0.19 / 0.61 % to about 1.8 to 2.1 %
at 250 000 / 500 000 / 1 000 000 CZK (own, low, #12), somewhat less than run 20261216T1800
assumed, and it does not make a held index future beat buy and hold (#13). The ETF gain is
taxed as a security (its own kind, 3-year time test), separately from futures (#11).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR keeps securities and commodities in separate segments; "While the regulations allow for the custody of fully-paid securities positions in the commodities segment as margin collateral, Interactive Brokers (IBKR) does not do so"; "cash remains the only asset eligible to be transferred between the two". Under the default sweep setting cash moves only to cure a margin deficiency or reduce a debit. | [4] | FAQ "Cash sweeps", sections "Background" and "Cash Sweep Options" | primary (undated FAQ, written for the IB LLC SEC/CFTC structure) | medium (applicability to IBKR Ireland not confirmed) |
| 2 | "For commodities trading, margin is the amount of cash or cash equivalent that you must hold in your account as collateral to support a futures contract"; IB "is authorized to automatically transfer funds as necessary between your IB securities and commodities account segments to satisfy margin requirements". | [8] | "Understanding IB Margin" webinar notes, margin definitions and "Universal Account" section | primary-old (undated) | medium (with #1) |
| 3 | Interest: EUR "0 ≤ 10,000 0%", "> 10,000 2.074% (BM - 0.5% )"; accounts below USD 100 000 NAV are paid "at rates proportional to the size of the account"; "No interest will be paid on excess funds in the commodities segment"; "interest is payable only on the uninvested cash in the securities segment" (IBLLC). | [1] | Rates table; "Calculations" step 4; "Rates and Tiers" | primary (17 Dec 2026) | high |
| 4 | Eurex Micro-EURO STOXX 50 (FSXE) margin, EUR per contract: intraday initial 405.402, intraday maintenance 352.524, overnight initial 579.146, overnight maintenance 503.605. | [3] | Futures & FOPs margin table, Europe, EUREX row "ESTX50 EURO STOXX50 FSXE" | primary (17 Dec 2026; changes often) | high |
| 5 | IBIE "generally will not issue margin calls and will not allow a grace period"; it "is authorised to liquidate account positions immediately"; it may value ETFs conservatively, "effectively" a higher house margin; requests for a liquidation order are "not binding". | [7] | Customer Agreement 4750 (2 Nov 2026), section 4 iii, v, vi | primary | high |
| 6 | IBKR Ireland may apply a "Margin Financing Charge" on overnight futures margin: credit rate minus IBKR's effective deposit rate if cash covers the margin, benchmark rate minus that rate on any remaining margin balance. The rate earned by IBKR is not published. | [2] | Margin Requirements page (Ireland), "Margin Financing Charge" | primary (17 Dec 2026) | high (existence), size unknown |
| 7 | Xtrackers II EUR Overnight Rate Swap UCITS ETF 1C (XEON): TER "0,10%", benchmark "Solactive EUR STR + 8.5 Daily Index", fund assets "24,18 Mrd." EUR (30.11.2026), Xetra liquidity measure "0,81" bps, spread "0,008 / 0,01%", max. spread 0,05 %. | [9] | Deutsche Börse product page, "Gebühren", "Benchmark", "Handelsparameter Xetra" | primary (17 Dec 2026) | high |
| 8 | Amundi EUR Overnight Return (FR0010510800) replicates "a deposit paid at the Eurozone short-term rate (Euro Short Term Rate, or ESTER) increased by 0.085%" through OTC swaps; ongoing costs 0.10 %, "no transaction charges". | [10] | KID of 28/04/2026, "Objectives", "Composition of costs" | primary | high |
| 9 | €STR 2.443 % on 14, 15 and 16 Dec 2026. | [11] | ECB data portal, series EST.B.EU000A2X2A25.WT | primary | high |
| 10 | Own: XEON price return minus compounded €STR = −0.001 / −0.003 / −0.017 / −0.009 points a year over 1 / 2 / 3 / 5 years to 17 Dec 2026 (the +0.085 % in the index offsets the 0.10 % TER). | [13], [11], own | `data/track.py`, `data/track.txt` | own | low |
| 11 | Exempt: income from selling a security if the time between acquisition and sale "dobu 3 let" exceeds 3 years (not for business assets); § 10(1)(b) separates "2. cenného papíru" and "3. jiné věci"; a loss of one kind is ignored ("k rozdílu se nepřihlíží"). | [12] | ITA § 4 odst. 1 písm. u); § 10 odst. 1 písm. b); § 10 odst. 4 (version 157, 1 Aug to 31 Dec 2026) | primary | high |
| 12 | Own: cash yield of the account (cash at IBKR earns the IBKR rule, the rest earns XEON 2.428 %, refills and spreads deducted): A all cash at IBKR **0.00 / 0.19 / 0.61 %**; B split with buffer 10 % to 20 % of notional **2.10–1.95 / 1.98–1.77 / 1.99–1.77 %** at 250 000 / 500 000 / 1 000 000 CZK; gain **+2.0 / +1.6 to +1.8 / +1.2 to +1.4 points**; about 0.3 points less if the ETF gain is taxed (sale within 3 years). | [1], [3], [7], [9], own | `data/cash_model.py`, `data/cash_model.txt` | own (recomputes primary inputs; buffer rule is a choice) | low |
| 13 | Own, `benchmark.py --project`: a held FSXE position (0.59x / 0.88x / 0.88x, index 7 %, financing = €STR) ends 10 years at 365 410–369 919 / 800 347–814 077 / 1 600 693–1 628 154 CZK with the split, 311 128 / 703 542 / 1 456 376 CZK with all cash at IBKR, against 483 396 / 966 791 / 1 933 582 CZK for buy and hold. | own | `data/projection.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**1. Does the ETF count towards futures margin?** No, as far as the documents go. IBKR's
Universal account keeps futures in the commodities segment and ETFs in the securities segment.
IBKR states that it does not hold securities in the commodities segment as margin collateral and
that cash is the only asset moved between the two (#1). Futures margin is a cash deposit (#2).
So the money-market ETF can only help indirectly: a bot (or the account holder) sells ETF units
for cash, and the cash then moves to cover the futures margin. I found no IBKR text saying that
IBKR creates a margin loan in the securities segment against the ETF's loan value to fund a
futures deficit; the cash-sweep FAQ speaks only of moving existing cash, and the Day 1 commodities
call FAQ says the call is raised "regardless of the balance in the securities segment" ([5];
IBKR "will generally liquidate positions prior to the close rather than issue a margin call", [6]). Combined with IBIE's policy of immediate liquidation without a margin call (#5), the safe
assumption is that **a futures loss larger than the cash at IBKR leads to forced liquidation of
the future, not to a loan against the ETF**. The haircut question in the plan therefore does not
arise; the ETF's own margin value matters only for the account-wide checks.

A limitation: the segment documents are written for IB LLC (SEC/CFTC). The IBKR Ireland interest
page carries the same formula, including the sentence that excess commodities-segment cash earns
nothing (#3), but I found no IBIE document that confirms the segment split or the cash-only rule
for IBIE accounts (search log #19, #22). If IBIE margins the whole account in one risk-based pool,
the ETF could count directly; that would only make the design below safer.

**2. A workable design.** Keep at IBKR cash equal to the overnight initial margin plus a buffer,
and hold the rest in an EUR overnight-rate ETF in the same account:

- FSXE overnight initial margin is EUR 579.146 per contract (#4), about 9.6 % of the contract
  value (SX5E about 6 008). With 1 / 3 / 6 contracts that is 5.7 % / 8.5 % / 8.5 % of the account
  at 250 000 / 500 000 / 1 000 000 CZK.
- Buffer: 10 % of notional covers a gap of about the worst one-day fall in the index; 20 % of
  notional covers a loss up to roughly the user's 20 % drawdown stop (at 0.88x, a 20 % index fall
  is 17.6 % of the account). The 20 % version means the bot never has to sell ETF units in a
  hurry before the stop fires: refills happen in normal Xetra hours. Cash at IBKR is then 12 % to
  26 % of the account; the ETF holds 74 % to 88 %.
- Operations: the futures trade almost around the clock, the ETF only in Xetra hours
  (spread about 1 bp, Xetra liquidity measure 0.81 bps, #7). The bot needs a cash-management
  rule (refill when cash < maintenance margin + half the buffer; sweep surplus into the ETF
  weekly), and it must never rely on selling the ETF to meet a same-day futures deficit.
- Hidden cost: IBKR Ireland may charge a margin financing charge on overnight futures margin
  (#6). If cash covers the margin, the rate is the credit rate minus IBKR's deposit rate; since
  the credit rate on the first EUR 10 000 is 0 %, this is probably zero or small, but IBKR does
  not publish the rate it earns, so it is unquantified.

**3. Yield.** Both EUR overnight ETFs track €STR plus 0.085 % before a 0.10 % TER (#7, #8). Measured
against compounded €STR, XEON lost only 0.001 to 0.017 points a year over 1 to 5 years (#10,
own). With €STR at 2.443 % (#9) the ETF yields about 2.43 %. IBKR pays 0 % on the first EUR 10 000
and only a NAV-proportional share of 2.074 % above it below USD 100 000 NAV, and nothing on cash
in the commodities segment (#3). The split therefore lifts the cash yield of the account from
0.00 / 0.19 / 0.61 % to about 2.0 / 1.8–2.0 / 1.8–2.0 % (#12). The cash kept at IBKR as margin and
buffer still earns nothing, which costs 0.3 to 0.6 points against a fully invested cash leg.

**4. Tax.** The ETF is a security under § 10(1)(b) point 2; futures are another kind (point 3,
run 20261215T1800, reviewed, low confidence on that classification). A loss of one kind is
ignored and cannot reduce the other (#11), so a losing futures year does not shelter the ETF's
gain and vice versa. Units held more than 3 years are exempt (§ 4(1)(u)), unless the activity is
reclassified as business and the ETF enters business assets (run 20261217T0900, unreviewed,
found that risk low). Refills sell units early, so part of the yield is taxed at 15 %: between 0
and 0.3 points a year (#12). The EUR/CZK move also enters the ETF's CZK gain; it is the same
currency exposure the futures account already has. `tools/benchmark.py` taxes the whole futures
account yearly, which is conservative for the ETF leg.

**5. Effect on the comparison with buy and hold** (`data/projection.txt`). The relevant
parameters: index 7 %, implied financing inside the future = €STR 2.443 % (assumption; run
20261216T1800 used IBKR's EUR benchmark 2.574 %), exposure 0.59x / 0.88x / 0.88x, 4 round
trips a year, costs from run 20261216T1800 (`--fee-pct 0.0000666 --half-spread-pct 0.0000416`),
no exemptions for the active side, benchmark defaults of `BENCHMARK.md`. Gross: 2.7 / 4.2 / 4.6 %
with all cash at IBKR, 4.6–4.8 / 5.8–6.0 / 5.8–6.0 % with the split. Even with the split, a held
future ends 10 years 24 % / 16 % / 16 % behind buy and hold (#13), mostly because of the
exposure below 1x, yearly tax and the idle margin cash. The grid at 500 000 CZK (4 round trips,
0.88 position fraction) gives a break-even gross of 6.93 % (1 year) and 8.13 % (3 years) in the
7 % scenario, i.e. 197 and 231 bps per round trip; 3.94 % / 4.60 % in the 4 % scenario and
9.93 % / 11.65 % in the 10 % scenario; with 20 % volatility the 3-year break-even in the 7 %
scenario rises to 8.65 %. These numbers are for a cash yield input, not a strategy; checklist
4.4 does not apply.

**Comparison with run 20261216T1800 (unreviewed).** That run's variant B assumed 90 % of the
account in the ETF at IBKR's benchmark minus TER (about 2.23 % for the account). This run finds a
realistic 1.8 to 2.1 %, because the ETF tracks €STR (2.44 %), not IBKR's benchmark (2.57 %), and
because 12 % to 26 % must stay in non-earning cash. On the other hand, if the future's implied
financing is about €STR rather than IBKR's benchmark, the futures leg is about 0.1 points better.
Net, run 20261216T1800's B rows are roughly 0.2 to 0.5 points too optimistic; its conclusion
(no futures design beats buy and hold) is unchanged.

**Counter-arguments and limitations.**
- IBIE might margin the account as one pool, making the ETF count directly (§1); that would allow a
  smaller buffer and add perhaps 0.2 to 0.4 points. It does not change any conclusion.
- Swap-based money-market ETFs carry counterparty risk and could track worse in a stress (search
  log #20); a physical alternative (short Bubills, or a physical ultrashort bond ETF) was not
  priced in this run.
- A cash alternative outside IBKR (a Czech savings account at the CZK 1-month rate of about 4 %,
  run 20261213T1500, reviewed) could yield more before tax, but interest is taxed at source and a
  transfer to IBKR takes days, which does not fit IBIE's no-grace-period policy (#5). Not
  researched in depth.
- The margin figures change often (#4); a volatility spike raises margin and the buffer needed.

**Deviations from the pre-registration.** (1) Prior: "the ETF counts only through a margin loan".
Found: no evidence of even that; cash is the only transferable asset (#1), so the design must hold
real cash, which is a stricter version of the prior. (2) Prior: ETF yield about IBKR benchmark
minus TER. Found: about €STR (lower by 0.13 points). (3) Haircut: not needed, because the ETF does
not count for futures margin. (4) The margin financing charge (#6) was not anticipated. (5) The
alternative of a Czech bank account was only touched. The rest of the prior (gain of about 1.5 to
2 points, separate tax kinds, time test) was confirmed.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 securities not used as commodities collateral, cash only | [4] re-fetched raw HTML | sentence "While the regulations allow ... IBKR does not do so" matches the archive word for word | none |
| #3 IBKR EUR rate tiers and no interest in commodities segment | [1] re-fetched raw HTML | "EUR 0 ≤ 10,000 0% > 10,000 2.074% (BM - 0.5% )" and "No interest will be paid on excess funds in the commodities segment" match | none |
| #4 FSXE margins | [3] re-fetched raw HTML | row "ESTX50 EURO STOXX50 FSXE 405.402 352.524 579.146 503.605 EUR" matches | none |

Extra counter-evidence search: whether IBIE accounts have a single segment in which securities
count for futures margin (search log #19, #22): nothing found either way; recorded as a limitation
and an Inbox question. Confidence caps checked: rows #1 and #2 lowered to medium because the
sources describe the IB LLC structure and are undated; own rows are low.

## Implications for EvilTrade

- **D4 (platform):** an autonomous IBKR futures bot needs a cash-management module: cash at IBKR =
  overnight initial margin + a buffer (20 % of notional recommended, so that no ETF sale is needed
  before the 20 % stop), the rest in an EUR overnight-rate ETF (XEON or Amundi EUR Overnight
  Return), refilled during Xetra hours; never count on the ETF for a same-day futures deficit.
- **D1:** unchanged. The split recovers about 1.2 to 2.0 points a year of cash yield, but run
  20261216T1800's variant B was about 0.2 to 0.5 points too optimistic, and a held future still
  ends 10 years 16 % to 24 % behind buy and hold in the base case.
- **D7 (tax):** the ETF leg is a security: separate kind from futures (no netting), exempt after
  3 years; refills make a small part taxable.
- **Q-128 (tool change, approved by the user as U-21):** model the cash leg as
  `min(cash, IM + buffer)` at the IBKR rule plus the rest at €STR − 0.015 %, and the future's
  financing at about €STR.
- Questions for the user: none.


## Review note (2026-12-17, daily review 20261217T2100)

Row 3: the structure was confirmed on the live IBKR Ireland interest page ("No interest will be paid on excess funds in the commodities segment", NAV-proportional below USD 100 000, first EUR 10 000 unpaid), but the EUR rate shown tonight is 2.058 % (BM − 0.5 %), not 2.074 %; CZK shows 1.876 % above 250 000 CZK (BM − 2 %). The benchmark moves daily; a 0.02-point change does not alter rows 12 and 13 or any conclusion. Rows 1, 4, 5, 12 and 13 confirmed (row 13 reproduced exactly with `--position-fraction` equal to the exposure).

## Open questions

- 2026-12-17 | 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral | Platforms and fees | D4, D6 | P2 | On an IBKR Ireland paper account (or by asking IBKR support in writing): does an IBIE account have separate securities and commodities segments, and what happens when a futures loss exceeds the commodities cash while the account holds a money-market ETF (margin loan, automatic transfer, or immediate futures liquidation)? Decides the cash buffer of the bot (12 % vs 26 % of the account).
- 2026-12-17 | 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral | Platforms and fees | D4, D1 | P3 | Size of IBKR Ireland's "Margin Financing Charge" on Eurex micro futures margin when cash covers the margin; is it ever non-zero for a retail account below USD 100 000 NAV?

## Sources

1. Interactive Brokers Ireland, "Interest Rates", https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, accessed 2026-12-17, official page.
2. Interactive Brokers Ireland, "Margin Requirements" (margin-futures-fops.php, rendered), https://www.interactivebrokers.ie/en/trading/margin-futures-fops.php, accessed 2026-12-17, official page.
3. Interactive Brokers, "Futures & FOPs Margin Requirements", Europe, https://investors.interactivebrokers.com/en/index.php?f=26662&hm=eu&ex=eu&rgt=0&rsk=1&pm=0&rst=101004100808080101, accessed 2026-12-17, official page.
4. Interactive Brokers FAQ, "Cash sweeps", https://www.interactivebrokers.com/support/faq/content/cash-sweeps-1112354345, accessed 2026-12-17, official page (undated).
5. Interactive Brokers FAQ, "What is a Day 1 Commodities Margin Call ...", https://www.interactivebrokers.com/support/faq/content/day-1-commodities-margin-call-696234408, accessed 2026-12-17, official page (undated).
6. Interactive Brokers FAQ, "Margin considerations for IBLLC commodities accounts", https://www.interactivebrokers.com/support/faq/content/margin-considerations-ibllc-commodities-accounts-1163247024, accessed 2026-12-17, official page (undated).
7. Interactive Brokers Ireland Limited, Customer Agreement, form 4750, 2 November 2026, https://www.interactivebrokers.com/Universal/servlet/Registration_v2.formSampleView?formdb=4750, accessed 2026-12-17, full text.
8. Interactive Brokers, "Understanding IB Margin" webinar notes, https://www.interactivebrokers.co.uk/en/general/education/pdfnotes/WN-UnderstandingIBMargin.php/1000, accessed 2026-12-17, official page (undated).
9. Deutsche Börse, "Xtrackers II EUR Overnight Rate Swap UCITS ETF 1C", https://live.deutsche-boerse.com/etf/xtrackers-ii-eur-overnight-rate-swap-ucits-etf-1c, accessed 2026-12-17, official page (rendered).
10. Amundi, KID "Amundi EUR Overnight Return UCITS ETF Acc" (FR0010510800), 28/04/2026, https://www.amundietf.com/pdfDocuments/kid-priips/FR0010510800/ENG/DEU, accessed 2026-12-17, full text.
11. European Central Bank, €STR volume-weighted trimmed mean rate, series EST.B.EU000A2X2A25.WT, https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT, accessed 2026-12-17, official data.
12. Zákon č. 586/1992 Sb., o daních z příjmů, version 157 (1 Aug to 31 Dec 2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-17, full text.
13. Yahoo Finance chart API, XEON.DE daily closes (5 years), https://query1.finance.yahoo.com/v8/finance/chart/XEON.DE?range=5y&interval=1d, accessed 2026-12-17, data vendor (used only for the own tracking calculation; raw data not committed).

Leads not accessed: DWS/Xtrackers product page and KID for XEON (URL returned "wrong address");
IBIE-specific documentation of segments or an excess funds sweep; Eurex margin parameter files;
iShares EUR overnight-rate ETF factsheet (not opened).
