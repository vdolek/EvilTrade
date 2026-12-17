# Micro index futures access for a Czech retail client at IBKR Ireland

- Run: 20261217T1500_Micro-Futures-Access-EU-Retail
- Status: complete
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-041   Decisions: D2, D4, D3
- Research question: Can a Czech retail client of IBKR Ireland trade the micro index futures every candidate relies on (CME MES/MNQ, Eurex Micro-EURO STOXX 50 and Micro-DAX, E-nano), given PRIIPs KID requirements and IBKR's retail permissions, and what are their exchange fees, tick sizes and margins today?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Eurex Micro-EURO STOXX 50 (FSXE) and Micro-DAX (FDXS) futures are tradable by an EU retail
     client at IBKR Ireland: Eurex is an EU venue and publishes PRIIPs KIDs for its futures, so the
     KID condition is met (expected confidence medium to high).
  2. CME Micro E-mini (MES, MNQ) are tradable by EU retail at IBKR because CME publishes PRIIPs
     KIDs for its main equity-index futures; this is the less certain part (prior about 70 %).
  3. CME E-nano (NES, NNQ, N2K, NDOW), launched 24 Aug 2026, are the most uncertain (prior about
     50 %): a KID may not exist yet for a product only four months old, so IBKR may block them for
     retail clients.
  4. Permissions: futures trading at IBKR needs a knowledge and experience declaration (MiFID II
     appropriateness); a retail client without stated experience may be refused or warned, but
     there is no professional-status requirement.
  5. Costs: exchange fees for micro contracts are small (Eurex about EUR 0.10 to 0.20 a side, CME
     micro about USD 0.35 a side plus NFA fee), tick sizes as in the contract specifications;
     overnight initial margin roughly 5 % to 10 % of notional.
- Why this prior: run 20261215T1200 (reviewed) found that IBKR blocks a PRIIP when no KID is
  available and that futures are PRIIPs; Eurex is an EU exchange with a KID obligation for products
  it makes available to EU retail investors; CME has served EU customers for years and the micro
  contracts are widely marketed to retail. E-nano is new, and a KID is a manufacturer's document
  that may lag a launch.
- What would refute or change it: an official IBKR, CME or Eurex page saying that no KID exists
  for MES/MNQ or E-nano, or that IBKR Ireland restricts US futures for EU retail clients; IBKR
  documentation requiring professional status or a minimum experience for futures; a KID library
  without the contracts. Conversely, finding KIDs for E-nano would remove the main doubt.
- Search plan:
  - Primary: CME Group PRIIPs KID library (cmegroup.com "PRIIPs KID"), Eurex KID page
    (eurex.com "Key Information Documents"), IBKR Knowledge Base on PRIIPs and trading permissions,
    IBKR Ireland commission pages (futures), IBKR margin pages for CME and Eurex, CME and Eurex
    contract specifications and fee schedules, ESMA PRIIPs Q&A on exchange-traded derivatives.
  - Key terms: "PRIIPs KID Micro E-mini", "KID E-nano", "Eurex KID Micro-EURO STOXX 50",
    "IBKR futures trading permission EU retail", "IBKR Ireland PRIIPs blocked", "CME fee
    schedule Micro E-mini non-member", "Eurex price list micro futures".
  - Opposite answer: "EU retail cannot trade US futures KID missing", "IBKR KID not available
    futures blocked", "E-nano not available Europe" to find evidence that access is blocked;
    and for Eurex "Micro-DAX KID not available retail".
  - Use `tools/benchmark.py` only if fee figures change the break-even of run 20261215T1200
    materially (round-trip bps for each contract at the standard sizes).

## TL;DR

The Eurex micro index futures are open to a Czech retail client at IBKR Ireland. Eurex
publishes English and Czech PRIIPs KIDs mapped to Micro-EURO STOXX 50 (FSXE) and Micro-DAX
(FDXS), and its KID names retail clients in the intended market. IBKR needs nothing more than an
English KID (#1, #2, #3). For the CME contracts (MES, MNQ, E-nano) this run could not open CME's
KID list (blocked from this environment), so their retail status stays **unverified**. There are
indirect signs that MES/MNQ are offered to EU clients (#5, #8), and nothing either way for E-nano.
Costs favour the larger contracts. E-nano pays the same CME fee per contract as MES on a tenth of
the notional, so it costs about 3.8 bps per round trip against about 0.7 bps for MES and 2.0 bps
for FSXE (#7, #11). FDXS (about 608 000 CZK a contract) fits at 1x only on the 1 000 000 CZK
account (#10). The practical instrument for every candidate at 250 000 to 1 000 000 CZK is
therefore FSXE, with MES as an option once its KID is confirmed in the IBKR order ticket.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR must "block trading in a PRIIP if a KID is not available"; an English KID lets "all EEA and UK clients" trade regardless of residence; clients need not open the KID before trading; elective professionals are exempt. | [1] | sections "What is PRIIPs", "Who should receive a KID?", "Client categorisation" | primary | high |
| 2 | Eurex's KID overview of 30 Nov 2026 maps FSXE and FDXS (long and short) to the generic KIDs "EQUITY_INDEX_FUTURES_LONG/SHORT_EN.pdf"; a Czech overview maps them to "..._CS.pdf". | [2] | Overview_en.csv and Overview_cs.csv, rows FSXE, FDXS | primary | high |
| 3 | The Eurex equity-index-futures KID (manufacturer Eurex Deutschland, produced 1 December 2026) lists "retail clients" among potential customers, says the product suits "clients with extensive knowledge and/ or experience in derivative financial products", risk class 7 of 7. The Czech KID exists (dated 19 Dec 2018). | [3] | "Product", "Intended retail investor", "Risk indicator" | primary | high |
| 4 | PRIIPs: the KID must be in an official language of the Member State or another language its authority accepts (Art. 7(1)); it is given "in good time" before the retail investor is bound (Art. 13(1)). | [4] | Art. 7(1), Art. 13(1) | primary | high |
| 5 | IBKR Ireland's futures price list includes E-Nano (NES, NNQ, N2K, NDOW) and E-micro (MES, MNQ, M2K, MYM, MGC, MCL ...) at "USD 0.25 /contract" (≤ 1 000 contracts a month) plus fees to offset exchange and regulatory fees. A listing is not proof of retail access (KID rule in #1). | [5] | US section, "Spot-Quoted Futures, E-Nano Futures, E-micro Futures ..." row | primary | high (listing); low as evidence of retail access |
| 6 | IBKR Ireland: Micro DAX and Micro ESTX50 "EUR 0.25 /contract" tiered, "EUR 0.40 /contract" fixed (≤ 1 000 a month); worked example Micro DAX all-in "EUR 0.38". | [5] | Germany table and example | primary | high |
| 7 | IBKR passes on the CME exchange fee: Micro E-Mini (MES, MNQ, M2K) USD 0.35 and E-Nano (NES, N2K, NNQ) USD 0.35 per contract, CBOT MYM and NDOW USD 0.35; regulatory USD 0.01. | [6], [7] | CME and CBOT exchange-fee tables, first (non-member) column | primary | high |
| 8 | Saxo Bank A/S (a Danish bank) markets CME Micro E-mini S&P 500, Micro E-mini Nasdaq 100, Micro Gold and Micro WTI on its international site. Under CME's and IBKR's KID rule this suggests KIDs exist for these micro contracts, but the page does not say retail clients in the EU may trade them. | [8], own | "Most popular CME Group products" | own (inference from primary) | low |
| 9 | Eurex specs: FSXE EUR 1 per index point, minimum change 0.5 points = EUR 0.50, exchange fee EUR 0.08 per contract (A-accounts); FDXS EUR 1 per point, tick 1 point = EUR 1, fee EUR 0.12. | [9], [10], [14] | "Contract values and price gradations"; "Transaction fees" tab | primary | high |
| 10 | Eurex indicative initial margin for one long front-month contract on 17/12/2026: FSXE EUR 421.48 (7.09 % of notional), FDXS EUR 1 832.24 (7.38 %); implied notional EUR 5 948.7 and EUR 24 823.4, i.e. 145 683 CZK and 607 924 CZK at the CNB rate 24.490. | [11], [13], own | Prisma_MP sheet rows FSXE, FDXS; `data/contract_costs.txt` | primary (margins); own (notional, recomputes primary inputs) | high (margins); medium (notional) |
| 11 | Round trip at IBKR tiered with one tick of spread: FSXE 1.98 bps, FDXS 0.71 bps, MES 0.65 bps, NES 3.84 bps (MES/NES at August 2026 index levels). E-nano pays the same USD 0.61 a side as MES on a tenth of the notional, so its fees are 10 times higher per unit of exposure. | own from #6, #7, #9, #10 | `data/contract_costs.txt` | own | low |
| 12 | IBKR builds a "Financial Profile" from financial information, experience and objectives to approve trading permissions and "does not disclose the eligibility requirements for any products". | [12] | paragraph on trading permissions | primary | high |
| 13 | The only futures product-intervention measure found is BaFin's (ESMA opinion of 20 Oct 2022): futures with additional payment obligations may not be offered to retail clients **in Germany** unless that obligation is contractually excluded, the purpose is hedging, or positions are being closed. No Czech or EU-wide equivalent was found. | [15] | paras. 5 and 28; search log #31 to #33 | primary (opinion); own (absence elsewhere) | high (scope of the German measure); low (no Czech measure) |

## Analysis

**What the question was.** Since direction change 2 every remaining candidate (overlay, trend
book, overnight rule, leverage test) runs on micro or nano index futures at IBKR Ireland. Run
20261215T1200 (reviewed) established the KID rule (#1 here re-opened) but did not check the
individual contracts. If the contracts were blocked for a Czech retail client, the futures
designs in D2/D4 would lose their instrument.

**Eurex: access confirmed.** Eurex uses product-class KIDs, not one per contract. Its machine-
readable overview (#2) assigns FSXE and FDXS to the generic equity-index-futures KID in English
and in Czech, so both IBKR's English rule (#1) and PRIIPs Art. 7 (#4) are met. The KID was
refreshed on 1 December 2026 (#3). It names retail clients as part of the intended market, but
also "extensive knowledge and/ or experience in derivative financial products" (#3). That wording
matters for the MiFID II appropriateness test at IBKR, not for the KID rule. IBKR does not publish
its thresholds (#12), so the user must declare his futures knowledge and experience truthfully
in the Financial Profile. If he has none, IBKR may refuse or warn, and that cannot be known in
advance. This is a real but small blocker: it is a one-time application step, not a product ban.

**CME: unverified, not refuted.** CME's KID library (cmegroup.com) returned 403 or 503 to every
automated request, and the session's safety policy stopped attempts to get around the block.
So this run cannot cite a CME KID for MES, MNQ or any E-nano contract. What it can say:
(a) IBKR Ireland prices all of them (#5), which shows only that the entity offers them to some
clients; (b) an EU bank markets the CME micro contracts on its international site (#8), which is
weak, indirect evidence that KIDs exist for MES and MNQ; (c) nothing was found either way for
E-nano, which is four months old (launched 24 Aug 2026, run 20261215T1500). My pre-registered
prior (MES about 70 %, E-nano about 50 %) is neither confirmed nor refuted. The cheapest way to
settle it is not more web research. On an IBKR account, open the MES and NES order ticket in
Client Portal and see whether the "PRIIPs KID" link appears and the order is accepted (#1
describes the KID link in the order ticket). This goes to the Inbox as a check for the user or
the first paper-account session.

**Cost and size: E-nano is no free lunch.** E-nano was flagged on 2026-12-15 as the smallest
route to index futures (about 35 000 to 87 000 CZK a contract). IBKR's tables show its weakness.
CME charges the same USD 0.35 exchange fee as on MES (#7), and IBKR the same USD 0.25 commission
(#5). Per unit of exposure, NES therefore costs about 10 times MES in fees, and about 3.84 bps per
round trip against 0.65 bps once one tick of spread is added (#11). FSXE sits between them at
1.98 bps. At the standard sizes (`data/contract_costs.txt`):

| Contract | One contract (CZK) | Contracts at ≤ 1x for 250k / 500k / 1M | Exposure | RT cost |
|----------|-------------------|-----------------------------------------|----------|---------|
| FSXE | 145 683 | 1 / 3 / 6 | 0.58x / 0.87x / 0.87x | 1.98 bps |
| FDXS | 607 924 | 0 / 0 / 1 | — / — / 0.61x | 0.71 bps |
| MES (Aug 2026 level) | about 875 000 | 0 / 0 / 1 | — / — / 0.88x | 0.65 bps |
| NES (Aug 2026 level) | about 87 500 | 2 / 5 / 11 | 0.70x / 0.88x / 0.96x | 3.84 bps |

At 250 000 CZK only FSXE (0.58x) and NES (0.70x) fit at ≤ 1x. MES and FDXS need the 1 000 000
CZK account. The granular overlay proposed today (unreviewed, run 20261217T0600) needs small
steps of exposure, and only FSXE and NES give them below 1 000 000 CZK.

**Benchmark comparison** (`tools/benchmark.py --grid --round-trips 12 50 250
--active-small-sales-exemption 0`, all other parameters at the BENCHMARK.md defaults; FSXE
`--fee-pct 5.716e-05 --half-spread-pct 4.203e-05`, fixed yearly cost 0 because Eurex L1 data are
free (run 20261215T1200); NES `--fee-pct 1.594e-04 --half-spread-pct 3.267e-05
--fixed-cost-yearly 425` for the CME L1 feed at USD 1.55 a month × 12 × 22.868). Results in
`data/grid_fsxe.txt` and `data/grid_nes.txt`. In the 7 % scenario over 3 years the gross
break-even is:

| Round trips / yr | FSXE (all sizes) | NES 250k / 500k / 1M |
|------------------|------------------|----------------------|
| 12 | 8.29 % (69.1 bps per RT) | 8.67 / 8.59 / 8.55 % |
| 50 | 9.04 % (18.1 bps) | 10.13 / 10.05 / 10.01 % |
| 250 | 13.01 % (5.2 bps) | 17.81 / 17.73 / 17.69 % |

At 12 round trips the gap to the benchmark comes almost entirely from tax: futures gains are
taxed every year, while the benchmark ETF is exempt after 3 years. Trading cost dominates only at
intraday frequency. There NES costs about 4.8 points a year more than FSXE (cost drag 9.77 % against 4.96 % at 250 000 CZK), which rules E-nano out
for any intraday design. All four grid scenarios (0, 4, 7, 10 %) and the 20 % volatility column
are in the files. The ranking FSXE < NES in break-even holds in every one of them.

**Counter-arguments and limitations.**
- *KID is not the only gate.* The appropriateness test (#3, #12) can block a user without
  derivatives experience. IBKR does not disclose its criteria, so this run cannot estimate the
  chance of refusal.
- *Spread of one tick is optimistic for E-nano.* A new contract may have thin books outside US
  hours. The 3.84 bps is a lower bound (no real E-nano spread data found; Q-041 asked for it).
- *Stale CME notional.* MES/NES notionals use the August 2026 index level from run
  20261215T1500 (reviewed). A level 5 % to 10 % higher changes the contract counts by at most one.
- *German product intervention.* BaFin's measure (#13) applies to retail clients in Germany.
  Whether it took final effect was not confirmed from a primary source; it does not reach a Czech
  resident. No ČNB or ESMA measure on exchange-traded futures was found (low: absence of
  evidence).
- *Additional payment obligation.* Futures can lose more than the margin posted (#3, risk class
  7). At ≤ 1x with the full notional in cash this is remote, but it is the reason Germany
  restricted them, and the 20 % stop in PROTOCOL 4.6 is the project's own safeguard.

**Deviations from the pre-registration.** (1) CME's KID pages were not accessible, so
hypotheses 2 and 3 remain open rather than tested. (2) Hypothesis 5 on fees was partly wrong:
Eurex micro exchange fees are EUR 0.08 / 0.12, inside my range, but the CME fee on E-nano equals
the MES fee (USD 0.35), not a tenth of it, which I had not expected. Initial margins are about 7 %
of notional, inside the expected 5 % to 10 %. (3) Hypotheses 1 and 4 were confirmed: Eurex KIDs
exist in English and Czech, and no professional status is needed, only an undisclosed
appropriateness check. (4) A search for national product interventions was added at the
self-check (#13).

Strategy checklist (PROTOCOL 4.4): not applicable. This run assesses instrument access and cost,
not a strategy's profitability, so no `--project` output is given. The break-even grid above is
the cost input for strategy runs.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 FSXE/FDXS mapped to English KIDs | [2] Overview_en.csv downloaded again | identical rows (2026/11/30, EQUITY_INDEX_FUTURES_LONG/SHORT_EN.pdf, 1) | none |
| #1 IBKR blocks without KID; English KID suffices | [1] rendered again | both sentences match the archive word for word | none |
| #7 E-Nano exchange fee equals Micro E-Mini (USD 0.35) | [6] downloaded again | "Micro E-Mini Futures Products MES, MNQ, M2K, VOLQ USD 0.35 ... E-Nano Futures Products NES,N2K, NNQ USD 0.35" | none |

Extra counter-evidence search: "ESMA product intervention exchange-traded futures retail
clients" (search log #31 to #33). It found the BaFin measure, which applies only to retail
clients in Germany. Added as KF 13 and as a limitation. The conclusion is unchanged.

Confidence caps: all `primary` facts of record are dated within 12 months (high allowed).
KF 8 and 11 are `own` and therefore low. KF 10 notional recomputes primary inputs only (Eurex
margin file, CNB rate) and is set to medium, not high, because the margin file is indicative. KF 5
is high only for the listing; as evidence of retail access it is low. No row exceeds its cap.

## Implications for EvilTrade

- **D2 / D4:** the instrument basis of the futures designs holds for **Eurex FSXE** (and FDXS at
  1 000 000 CZK): KID available in English and Czech, fees and margins verified today. CME
  contracts remain usable only after the KID check in the IBKR order ticket. Until then, designs
  should be written on FSXE, with MES as an alternative at 1 000 000 CZK.
- **D3:** intraday on E-nano is the most expensive route per unit of exposure (17.7 % gross
  break-even at 250 round trips versus 13.0 % for FSXE). This strengthens the existing lean against
  intraday.
- **D6:** at 250 000 CZK FSXE gives only 0.58x exposure in one step (1 contract), so a
  granular overlay or a 1x equity-like book is coarse there. 500 000 CZK (3 contracts, 0.87x) is
  the smallest size where FSXE allows reasonably fine steps.
- **D1:** unchanged. Access is not the binding constraint. Tax and the lack of an edge are.

Questions for the user: none to decide now. For later, when an IBKR account is opened: does the
order ticket show a PRIIPs KID for MES and NES, and does IBKR grant futures permission given the
experience he can truthfully declare? (Inbox line 1.)

## Open questions

- 2026-12-17 | 20261217T1500_Micro-Futures-Access-EU-Retail | Platforms and fees | D2, D4 | P2 | When an IBKR Ireland account (paper or live) exists: does the Client Portal order ticket show a PRIIPs KID link and accept a retail order for CME MES, MNQ, NES and the micro commodity contracts in today's overlay (MGC, MCL), and does IBKR grant the futures permission for the experience the user can truthfully declare? CME's KID library was not reachable from the research environment; Eurex FSXE/FDXS are confirmed.
- 2026-12-17 | 20261217T1500_Micro-Futures-Access-EU-Retail | Markets and products | D3, D6 | P3 | Real quoted spread and depth of CME E-nano (NES) and Eurex FSXE in European hours (free snapshot via the Databento credit, U-22): is the one-tick spread assumed in run 20261217T1500 realistic, or does NES cost more than 3.84 bps per round trip?

## Sources

1. Interactive Brokers, Knowledge Base "PRIIPs Regulation", https://ibkb.interactivebrokers.com/node/2993, accessed 2026-12-17, official page (rendered).
2. Eurex, PRIIPs KID overview files Overview_en.csv / Overview_cs.csv (fact date 2026/11/30), https://www.eurexchange.com/static/dav/KIDs/en/Overview_en.csv, https://www.eurexchange.com/static/dav/KIDs/cs/Overview_cs.csv, accessed 2026-12-17, official page (raw file).
3. Eurex Deutschland, KID "Equity index futures long" (EN, produced 1 Dec 2026; CS, 19 Dec 2018), https://www.eurexchange.com/static/dav/KIDs/en/EQUITY_INDEX_FUTURES_LONG_EN.pdf, https://www.eurexchange.com/static/dav/KIDs/cs/EQUITY_INDEX_FUTURES_LONG_CS.pdf, accessed 2026-12-17, full text.
4. Regulation (EU) No 1286/2014 (PRIIPs), consolidated version 2024-01-09, https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02014R1286-20240109, accessed 2026-12-17, full text.
5. Interactive Brokers Ireland, futures commissions, https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php, accessed 2026-12-17, official page.
6. Interactive Brokers Ireland, CME exchange and regulatory fees, https://www.interactivebrokers.ie/en/accounts/fees/CME.php, accessed 2026-12-17, official page.
7. Interactive Brokers Ireland, CBOT exchange fees, https://www.interactivebrokers.ie/en/accounts/fees/CBOT.php, accessed 2026-12-17, official page.
8. Saxo Bank A/S, "Trade futures and options from CME Group with Saxo", https://www.home.saxo/campaigns/cme-group, accessed 2026-12-17, official page (marketing; used only as indirect evidence).
9. Eurex, Micro-EURO STOXX 50 Index Futures (specifications, transaction fees), https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510, accessed 2026-12-17, official page.
10. Eurex, Micro-DAX Futures (specifications, transaction fees), https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Futures-2615490, accessed 2026-12-17, official page.
11. Eurex Clearing, Indicative Prisma margin requirements (LastUpdate 17/12/2026), https://www.eurex.com/resource/blob/337404/208ce3efced065902c1ac3c7cd5bc246/data/IndicativePrismaMarginRequirements.xls, accessed 2026-12-17, official page (raw file).
12. Interactive Brokers Campus, "Trade Permissions", https://www.interactivebrokers.eu/campus/trading-lessons/trade-permissions-mkt/, accessed 2026-12-17, official page.
13. Czech National Bank, exchange-rate fixing 17 Dec 2026, https://www.cnb.cz/en/financial-markets/foreign-exchange-market/central-bank-exchange-rate-fixing/central-bank-exchange-rate-fixing/daily.txt?date=17.12.2026, accessed 2026-12-17, official page.
14. Eurex, "Micro Product Suite" factsheet, https://www.eurex.com/resource/blob/4105974/8513b2d73db20502861ae2caaf1ac102/data/factsheet-micro-product-suite.pdf, accessed 2026-12-17, full text.
15. ESMA, Opinion on the product intervention measure of BaFin (futures with additional payment obligations), ESMA35-43-3109, 20 Oct 2022, https://www.esma.europa.eu/sites/default/files/library/esma_opinion_-_bafin_pi_measure_-_futures_mit_nachschusspflicht.pdf, accessed 2026-12-17, full text.

Leads not accessed: CME Group EU PRIIPs futures products page
(https://www.cmegroup.com/market-regulation/european-regulation/priips-futures-products.html,
403/503), CME E-nano fact card and FAQ, CME SER-8068 (2017, PRIIPs implementation), Schwab
International PRIIPs page (403), IBKR margin tables for CME (dynamic), BaFin's final general
ruling on futures (status not confirmed), Eurex target-market overview (image-only PDF; meaning of
TARGETMARKET codes 1 and 2).
