# Micro index futures access for a Czech retail client at IBKR Ireland

- Run: 20261217T1500_Micro-Futures-Access-EU-Retail
- Status: in progress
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
