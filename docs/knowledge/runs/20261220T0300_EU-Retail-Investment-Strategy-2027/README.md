# EU Retail Investment Strategy: what changes for a Czech retail client from 2027

- Run: 20261220T0300_EU-Retail-Investment-Strategy-2027
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-043   Decisions: D2, D1
- Research question: Does the EU Retail Investment Strategy (as adopted or in its final trilogue text) amend MiFID II or PRIIPs in a way that changes a Czech retail client's access to UCITS ETFs, futures or broker APIs, or the cost model of zero-commission brokers, from 2027 onwards?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The Retail Investment Strategy (RIS; Commission proposals
  COM(2023) 279 amending MiFID II, IDD, UCITS, AIFMD, Solvency II, and COM(2023) 278 amending
  PRIIPs) reached a provisional political agreement in trilogue in late 2025 or 2026, but (a)
  the Commission's partial inducement ban for execution-only sales was dropped or heavily
  diluted, (b) "value for money" survives as peer-group benchmarks mainly for packaged
  products sold with advice (insurance-based products and funds), (c) the best-interest test
  and appropriateness changes concern advised sales, and (d) PRIIPs KID changes are format and
  digital-presentation changes, with UCITS funds already in PRIIPs since 2023. Application is
  expected no earlier than about 2028 (18 to 36 months after publication). Expected net effect
  for EvilTrade: **no change** to D2 (UCITS ETFs at a retail broker), no change to futures
  access (appropriateness test stays) or to broker APIs, and no direct change to the
  zero-commission model (the PFOF ban is a separate MiFIR change already in force since
  30 June 2026, earlier runs). Possible small effects: cost disclosures in euro amounts,
  possibly ETF-specific inducement disclosure, a "simplified" investor category.
- Why this prior: the 2026-12-10 run found no adopted text; public debate (from memory, to be
  verified) centred on inducements for advised distribution and insurance products, not on
  execution-only ETF trading; Trading 212 takes no inducements from ETF issuers as far as known
  and earns from FX, interest and stock lending; earlier runs found PFOF already banned.
- What would refute or change it: (1) an adopted or agreed text that bans or caps
  zero-commission models, restricts execution-only access to complex products such as futures
  (e.g. stricter appropriateness, a mandatory knowledge test that blocks retail futures), or
  imposes value-for-money benchmarks on ETFs that would remove share classes; (2) a provision
  that affects FX conversion charges, securities lending revenue or interest on cash; (3) an
  application date in 2027 for anything that touches D2; (4) a change to PRIIPs scope that
  would block US-domiciled ETFs differently or hit UCITS ETF KIDs; (5) the RIS being withdrawn
  (Commission 2025 work programme lists withdrawals), which would make the question moot.
- Search plan: EUR-Lex procedure pages for 2023/0167(COD) and 2023/0166(COD) and any adopted
  act in the Official Journal; Council press releases (provisional agreement, position of June
  2024); European Parliament legislative observatory (OEIL) and press releases; Commission
  pages (FISMA retail investment); ESMA statements; CNB news. Key terms: "retail investment
  package provisional agreement", "retail investment strategy trilogue agreement inducements",
  "value for money benchmarks agreement", "PRIIPs amendment KID agreement 2025 2026",
  "2023/0167(COD)". Counter-evidence searches (opposite answer): "retail investment strategy
  zero commission brokers impact", "retail investment strategy execution-only inducement ban
  agreed", "retail investment strategy withdrawn", "appropriateness test derivatives retail
  investment package". Check also the Savings and Investments Union communication (March 2025)
  for related retail-access measures, and the MiFIR review PFOF date as a cross-check.

## TL;DR

The Retail Investment Strategy does **not** change anything for EvilTrade in 2027. Its main part,
the omnibus directive amending MiFID II, UCITS, AIFMD, IDD and Solvency II, was **rejected by the
European Parliament on 12 November 2026** and is back in the procedure with no new date; even the
agreed text had dropped the execution-only inducement ban, left the execution-only regime for
non-complex instruments (UCITS ETFs, shares) untouched, and would have applied only 30 months after
publication. The PRIIPs amending regulation passed Parliament but still awaits the Council; it
changes the KID's format (a "Product at a glance" dashboard, electronic by default, layered) and
applies 30 months after entry into force, so about 2029 at the earliest, with no change to which
products need a KID. D2 (unleveraged UCITS ETFs at a retail broker) and futures access stand; the
one regulatory change that does arrive in 2027 is unrelated to the strategy: EU T+1 settlement
from 11 October 2027.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The Retail Investment Directive (2023/0167(COD)) has status "Awaiting Parliament's position in 1st reading"; the plenary vote of 12/11/2026 produced no "Decision by Parliament" entry. | [1] | Status; Key events | primary | high |
| 2 | Parliament rejected the provisionally agreed directive by 300 votes to 286 with 23 abstentions and approved the PRIIPs amending regulation by 311 to 261 (12 Nov 2026). | [6] | Key takeaways | secondary | medium (consistent with #1, #3) |
| 3 | The PRIIPs amending regulation (2023/0166(COD)) was adopted by Parliament at first reading (T10-0372/2026) and is "Awaiting Council's 1st reading position"; it is not yet in the Official Journal. | [2] | Status; Key events | primary | high |
| 4 | The procedure for the directive continues: a new deadline for amendments, then another plenary vote; the Commission is "considering the next steps"; no way forward announced. | [7] | text, "What happens next" | secondary | medium |
| 5 | The agreed texts (Council docs 9538/26 and 9539/26, 28 May 2026) followed the provisional political agreement of 17/18 December 2025; Coreper endorsed it on 5 June 2026 and ECON on 23 June 2026 (33/23/2). | [3], [11] | [3] paras 6, 8; [11] para. 3 | primary | high (with #1) |
| 6 | PRIIPs amendments apply 30 months after entry into force (scope and definition points from entry into force). | [4] | Article 2, p. 19 | primary | high |
| 7 | The PRIIPs amendments change the KID's form: a "Product at a glance" dashboard (type, summary risk indicator, total costs ...), electronic delivery by default, optional layered format. The only new scope exclusion is immediate annuities; UCITS and exchange-traded derivatives stay in scope as before. | [4] | Art. 1(5)(a) new Art. 8(3)(aa); Art. 1(7) new Art. 14(1)-(2); Art. 1(1)(b); recital 7a | primary | high |
| 8 | The agreed directive contains no execution-only inducement ban; it would only have allowed a Member State with a full national ban to apply it to all firms active in its territory, and required digital execution-only filtering tools to show instruments without inducements. | [5], [6] | [5] recital 6a, amended MiFID II Art. 24 (p. 76); [6] "Political and industry context" | primary (compromise text) | high |
| 9 | The agreed directive would have tightened appropriateness (no transaction after a negative or impossible appropriateness warning "unless the retail client asks to proceed"), versus today's warning-only rule; the execution-only exemption for non-complex instruments (MiFID II Art. 25(4)) was not amended. | [5], [9] | [5] amended Art. 25(1)-(3), p. 90-93; [9] Art. 25(3)-(4) | primary | high |
| 10 | The directive's rules would have applied 30 months after its entry into force (transposition 24 months). | [5] | Article 6, p. 217 | primary | high |
| 11 | The ban on payment for order flow is a separate MiFIR rule (Art. 39a), with national exemptions only until 30 June 2026; it is already in force EU-wide. | [8] | Art. 39a(1)-(2) | primary | high |
| 12 | EU T+1 settlement for transactions on trading venues applies from 11 October 2027. | [10] | amended CSDR Art. 5(2); Art. 2 | primary | high |
| 13 | Earliest realistic dates (own estimate): PRIIPs KID changes late 2029 or later (Council adoption and publication in 2027 plus 30 months); the directive not before 2029 to 2030 even if a revised text passes in 2027. | own, from #3, #4, #6, #10 | data: none (date arithmetic) | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Where the file stands.** The two texts of the Retail Investment Strategy (RIS) took different
paths. After six trilogues the co-legislators reached a provisional political agreement on
17/18 December 2025 (#5); the Cyprus Presidency finalised the legal texts by March 2026, Coreper
endorsed them on 5 June and ECON on 23 June 2026 (#5). In the November plenary Parliament split
the package: the PRIIPs amending regulation passed and now awaits the Council's formal first
reading position (#3), while the directive, the part that would have amended MiFID II, was voted
down 300 to 286 (#2). The Legislative Observatory confirms the split: the PRIIPs file shows a
"Decision by Parliament, 1st reading", the directive file shows only "Results of vote in
Parliament" and is still awaiting Parliament's position (#1, #3). Under Parliament's rules a new
amendment deadline and another plenary vote follow (#4). A renegotiation, a slimmed-down text or a
withdrawal are all possible; none had been announced by the time of this run (#4, self-check
search).

**What the rejected directive would have done for this user.** Even if it is revived in its agreed
form, the directive does not touch D2:

- *Inducements.* The Commission's 2023 proposal had a partial ban on inducements for execution-only
  sales, which commentators expected to hit free ETF savings plans financed by issuer payments
  (search log #18). The agreed text dropped it (#8): it keeps inducements allowed under a stricter
  "inducements test", lets a Member State with a full national ban extend it to foreign firms
  (the Czech Republic has no such ban as far as this run saw; not checked in detail), and asks
  digital execution-only platforms with a filtering tool to flag instruments without inducements.
  For a user buying VWCE at a broker that, as earlier runs found, takes no PFOF and earns from FX
  conversion and interest, this is a disclosure change at most.
- *Value for money.* Peer-group cost comparisons and Union supervisory benchmarks target product
  manufacturers and distributors (UCITS, AIFs, insurance-based products); an outlier product
  "should not be made available to retail investors" (9538/26, recital on UCITS value for money,
  read but not in Key findings). A broad index ETF with a TER of about 0.2 % is the reference
  low-cost product, not an outlier, so this would not remove the benchmark ETF; if anything it
  pushes expensive active funds out. (Inference, low.)
- *Appropriateness.* The one change that touches execution-only trading of complex products (#9):
  after a negative appropriateness warning a firm could proceed only if the retail client asks to
  proceed, with a record kept. Today a warning is enough (#9). For futures at IBKR (a complex
  instrument outside Art. 25(4)) this adds one explicit confirmation step, not a barrier. The
  execution-only regime for shares and UCITS ETFs (Art. 25(4)) is not amended, so a bot buying
  ETFs needs no appropriateness test now or under the agreed text.
- *Annual cost statement and professional status.* Annual statements of costs in money and
  percentages, and a lower wealth threshold (EUR 250 000) for opting up to professional status
  ([5] recital 38ac). Neither matters at 50 000 to 1 000 000 CZK with leverage at most 1x.
- *Timing.* Application 30 months after entry into force (#10), so nothing in 2027 in any case.

**PRIIPs.** The amending regulation changes the KID's form (#7): a dashboard ("Product at a
glance") with type, risk indicator, total costs and holding period; electronic delivery by default;
a layered digital format; machine-readable KIDs. It does not change which products need a KID:
the only new scope exclusion is immediate annuities (#7). So US-domiciled ETFs stay unavailable to
EU retail clients for lack of a KID (run 20261210T1200), UCITS ETFs keep their KIDs, and
exchange-traded futures keep needing a KID as before (run 20261217T1500 found Eurex KIDs). The
changes apply 30 months after entry into force (#6); with the Council's formal adoption still
pending (#3), late 2029 is the earliest plausible date (#13, own estimate).

**What does arrive in 2027.** T+1 settlement on EU trading venues from 11 October 2027 (#12). For a
Trading 212 or IBKR client this is invisible in normal use (buying power is credited at trade
time); it shortens the gap between an exchange trade and cash settlement and may change broker
cut-off times around the switch-over week. It does not change costs or the strategy. The PFOF ban
is already in force since mid-2026 (#11).

**Counter-arguments and limitations.**
- The strongest case against "no change": the directive is not dead. A revised text could return
  with a stricter inducement regime (the Parliament's left wing wanted more; ABBL notes the
  tension), and a fresh Commission proposal could reinstate an execution-only ban. Even then,
  application would be about 2029 to 2030 (#13), and Trading 212's model, as far as earlier runs
  found, does not depend on issuer inducements. Whether Trading 212's EU entity receives any
  payment from ETF issuers was not established in this run (search log #19; open question).
- The texts used are the Council's final compromise texts before lawyer-linguist revision (#3).
  The Parliament's adopted PRIIPs text (T10-0372/2026) and the plenary minutes were not
  accessible (CloudFront 403); the vote counts rest on a law-firm note (#2, medium). The directive
  (217 pages) was searched for the relevant provisions, not read line by line; a provision
  affecting execution-only brokers elsewhere in the text cannot be fully excluded.
- The Council's press release of 18 December 2025 was behind a browser check and is not cited; the
  Council's own note 8703/26 covers the same fact (#5).

**Deviations from the pre-registration.** The prior was confirmed in substance (no effect on D2,
inducement ban dropped, application no earlier than about 2028) but wrong on the status: I expected
a provisional agreement on its way to adoption and did not expect Parliament to reject the
directive. The pre-registration's refutation conditions (1) to (4) were not met: no zero-commission
ban, no block on retail futures, no value-for-money rule against index ETFs, nothing applying in
2027, no PRIIPs scope change for ETFs. Condition (5) (withdrawal) partly materialised as a
rejection, which makes the question largely moot for now. The Savings and Investments Union and
ESMA's March 2026 simplification report were not opened (leads). `tools/benchmark.py` was not run:
this run assesses no strategy and no cost parameter changes.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 directive status and #3 PRIIPs status | [1], [2] raw text re-read (grep of saved pages, same session) | Wording matches the archive exactly | None |
| #6 PRIIPs application 30 months | [4] Article 2, p. 19 re-read | Matches | None |
| #2 vote counts | [6] re-read; [11] (EPRS) confirms ECON 33/23/2 but predates the plenary | 300/286/23 and 311/261 match the archive; no primary source for the plenary numbers | Kept at medium, noted in limitations |
| #8, #9 directive content | [5] pp. 7, 76, 90-93 re-read | Matches | None |

Confidence caps (4.3): primary rows high only for facts of record read in the primary text; the
compromise texts are dated 28 May 2026 (within 12 months); secondary rows capped at medium; own
estimate low. Extra counter-evidence search (search log #20): looked for a revival, new ECON or
plenary vote, or Commission decision in December 2026; none found; conclusion unchanged.

## Implications for EvilTrade

- **D2** (UCITS ETFs at a retail broker, futures only later at IBKR): unchanged. No EU rule in force
  or agreed changes retail access to UCITS ETFs, futures or broker APIs, or the zero-commission
  model, in 2027. Markets and products pillar: re-check only if the directive returns.
- **D1, D4**: unchanged. Trading 212's revenue sources (FX conversion, interest, no PFOF) are not
  targeted by any agreed text.
- **Bot design**: no change. If a futures bot is ever built, expect one extra explicit "proceed
  despite warning" step at onboarding should a revised directive keep the appropriateness change.
  T+1 from 11 October 2027 needs no design change for a bot that trades at a retail broker.
- **Benchmark**: no change to `BENCHMARK.md` parameters.

Questions for the user: None.

## Open questions

- 2026-12-20 | 20261220T0300_EU-Retail-Investment-Strategy-2027 | Markets and products | D2, D4 | P3 | After Parliament's rejection of the Retail Investment Directive (12 Nov 2026): if a revised directive or a new Commission proposal reinstates an execution-only inducement ban or a stricter appropriateness rule, does it change Trading 212's or IBKR's offer to a Czech client? Re-check only when the procedure 2023/0167(COD) moves.

## Sources

1. European Parliament, Legislative Observatory, procedure file 2023/0167(COD), https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2023/0167(COD), accessed 2026-12-20, official page.
2. European Parliament, Legislative Observatory, procedure file 2023/0166(COD), https://oeil.secure.europarl.europa.eu/oeil/en/procedure-file?reference=2023/0166(COD), accessed 2026-12-20, official page.
3. Council of the EU, doc. 8703/26, "Retail Investment Strategy ... Confirmation of the final compromise text with a view to agreement", 28 May 2026, https://data.consilium.europa.eu/doc/document/ST-8703-2026-INIT/en/pdf, accessed 2026-12-20, full text.
4. Council of the EU, doc. 9539/26, final compromise text of the regulation amending Regulation (EU) No 1286/2014 (PRIIPs), 28 May 2026, https://data.consilium.europa.eu/doc/document/ST-9539-2026-INIT/en/pdf, accessed 2026-12-20, full text.
5. Council of the EU, doc. 9538/26, final compromise text of the Retail Investment Directive, 28 May 2026, https://data.consilium.europa.eu/doc/document/ST-9538-2026-INIT/en/pdf, accessed 2026-12-20, full text (searched for relevant provisions).
6. Arthur Cox LLP, "EU Retail Investment Strategy: Parliament rejects Directive but approves PRIIPs reforms", 12/11/2026, https://www.arthurcox.com/insights/eu-retail-investment-strategy-parliament-rejects-directive-but-approves-priips-reforms/, accessed 2026-12-20, full text (secondary).
7. ABBL, "European Parliament rejects Retail Investment Strategy compromise", November 2026, https://www.abbl.lu/retail-investment-strategy-parliament-rejects-compromise/, accessed 2026-12-20, full text (secondary).
8. ESMA Interactive Single Rulebook, MiFIR Article 39a, https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifir/article-39a-prohibition-receiving-payment, accessed 2026-12-20, official page.
9. EUR-Lex, Directive 2014/65/EU (MiFID II), consolidated version of 28 March 2024, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014L0065-20240328, accessed 2026-12-20, full text.
10. EUR-Lex, Regulation (EU) 2025/2075 amending Regulation (EU) No 909/2014 as regards a shorter settlement cycle, OJ L, 14.10.2025, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202502075, accessed 2026-12-20, full text.
11. European Parliamentary Research Service, "Union retail investor protection rules", At a glance, EPRS_ATA(2026)797023, November 2026, https://research.europarl.europa.eu/EPRS_ATA(2026)797023, accessed 2026-12-20, official page.

Earlier runs used (reviewed): 20261210T0900_Broker-Costs-API and 20261211T1500_Real-Spreads-Small-Orders (Trading 212 takes no PFOF; MiFIR Art. 39a), 20261210T1200_EU-Retail-Products-Min-Size (US ETFs blocked for lack of a KID), 20261217T1500_Micro-Futures-Access-EU-Retail (Eurex KIDs).

Leads not accessed: Council press release of 18 Dec 2025 (browser check); Parliament plenary minutes PV-10-2026-11-12-VOT and adopted text TA-10-2026-0372 (CloudFront 403); Parliament press release on the 12 Nov 2026 vote; ESMA report on the retail investor journey (March 2026); Commission statement after the vote; Lexology, Becobra, European Post and Agence Europe items on the vote (secondary, not opened).
