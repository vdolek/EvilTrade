# Human-confirmed orders and the definition of algorithmic trading

- Run: 20261212T0300_Human-Confirmed-Orders-Algo-Definition
- Status: complete
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-048, Q-028   Decisions: D4, D6
- Research question: Does a design in which a program proposes each order and the user approves it by hand fall outside "Algorithmic Trading" as defined in the Trading 212 terms and in MiFID II Art. 4(1)(39), and what written question should be sent to Trading 212 support?
- Devil's advocate: no
- Length: about 3 700 words including the Key findings table and the draft letter to Trading 212; not split because the legal test, the design classification and the draft question depend on each other.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: A grey zone, leaning against the "approve button" design.
  (a) Trading 212's contractual definition ("a computer algorithm automatically determines
  individual parameters of Orders, such as whether to initiate the Order, the timing ..., price
  or quantity ... with limited to no human intervention") is copied from MiFID II. Under the
  MiFID II implementing rules (Delegated Regulation (EU) 2017/565 Art. 18) a system counts as
  having "no or limited human intervention" whenever an automated system makes decisions at
  ANY stage of initiating, generating, routing or executing orders according to pre-determined
  parameters. Read literally, a program that computes the instrument, timing and quantity and
  only waits for a click still "generates" the order automatically, so a one-click approval
  may well still be algorithmic trading. (b) The MiFID II obligations on algorithmic trading
  (Art. 17) bind investment firms and trading venues, not retail clients; for the user the
  binding text is the broker contract, which borrows the definition but is interpreted by the
  broker. (c) The design that is clearly outside the definition is "the program recommends,
  the user decides and enters the order by hand in the app" (the human sets whether, when,
  price and quantity). (d) Only a written answer from Trading 212 can settle the contractual
  point; the run drafts a neutral question.
- Why this prior: run 20261211T1200 read the Trading 212 definition in full; from memory the
  MiFID II Delegated Regulation Art. 18 wording is broad ("at any of the stages"), and
  regulators exclude only pure order-routing systems and systems that merely confirm orders.
  Not yet verified in this run.
- What would refute or change it: (1) an ESMA Q&A, regulator guidance (ESMA, ČNB, FCA, BaFin,
  CySEC) or court decision saying that human approval of each order takes a system outside
  "algorithmic trading"; (2) a Trading 212 document (terms, help centre, API docs) that
  explicitly permits or forbids user-confirmed programmatic orders; (3) another broker's terms
  that draw the line explicitly at human confirmation. If (1) or (2) says human approval is
  enough, the semi-automated path at Trading 212 opens at medium or high confidence; if (2)
  forbids any program-generated order, the path closes.
- Search plan: EUR-Lex text of Directive 2014/65/EU Art. 4(1)(39) and Art. 17, Delegated
  Regulation (EU) 2017/565 Art. 18 and recitals, Delegated Regulation 2017/589 (RTS 6); ESMA
  Q&A on MiFID II/MiFIR market structures (algorithmic trading section); ČNB, FCA and BaFin
  guidance on algorithmic trading and "human intervention"; Trading 212 API Terms, Invest
  Terms, help centre and API docs (terms "manual", "confirm", "human intervention",
  "automated"); terms of comparable brokers (Degiro, Saxo, eToro, Freedom24, Revolut) for
  how they word their bans. Opposite-answer searches: "human intervention" "not algorithmic
  trading" "manually confirmed" / "order confirmed by a human" ESMA, and "Trading 212 API
  semi-automated allowed".

## TL;DR

A one-click "approve" step does **not** take a bot outside algorithmic trading. The MiFID II
definition and its implementing rule count any system in which an automated system decides at
any stage of initiating or generating an order, and ESMA's supervisory briefing of 26 February
2026 says explicitly that a trader authorising orders before submission "does not negate" that
an algorithm set the order's parameters; the exclusion covers only cases where a human sets
**all** parameters. Trading 212 copies this definition without the statutory carve-outs and
itself frames its prohibition as "required by MiFID II", so a design where the program builds
the order and the user only approves it should be treated as prohibited at Trading 212. What
remains clearly outside: a program that only informs the user of a signal, after which the user
decides and enters the order (in the app, or through the API with parameters the user types),
plus read-only API use and AutoInvest. The MiFID II duties themselves bind investment firms, not
a private client; for the user the binding text is the broker contract, so a short written
question to Trading 212 is still worth sending (draft below).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | MiFID II defines algorithmic trading as trading where "a computer algorithm automatically determines individual parameters of orders such as whether to initiate the order, the timing, price or quantity ... with limited or no human intervention", and excludes systems used only for routing, "the processing of orders involving no determination of any trading parameters", "the confirmation of orders" or post-trade processing. | [1] | Art. 4(1)(39), consolidated version 2026-06-06 | primary | high |
| 2 | The implementing rule treats a system as having "no or limited human intervention" where "an automated system makes decisions at any of the stages of initiating, generating, routing or executing orders ... according to pre-determined parameters". | [2] | Delegated Reg. 2017/565 Art. 18; recital 21 | primary | high |
| 3 | ESMA (26 Feb 2026): a trader may be required to "authorise single or multiple orders prior to submission ... However, such intervention does not negate the fact that a computer algorithm has determined individual parameters of the order(s)." Human intervention in the process does not change the classification (para. 8). The briefing is non-binding (para. 3). | [3] | paras. 3, 8, 13, pp. 1 to 3 | primary | high (with #2) |
| 4 | ESMA reads the statutory exclusion as "excluding only cases where human intervention takes place with respect to the determination of all individual trading parameters"; excluded systems: pure routing, processing with no determination of parameters, confirmation of orders, post-trade processing. | [3] | para. 14, p. 4 | primary | high (with #1) |
| 5 | Algorithms "which only serve to inform a trader of a particular investment opportunity" are not algorithmic trading, "provided that the execution is not algorithmic"; "The algorithm thus doesn't determine any of the parameters of the order." | [3], [4] | [3] para. 9, p. 2; [4] ESMA_QA_1603 (Q&A 3.7, 2017) | primary | high (with #4) |
| 6 | ESMA's list of activities that count as "determining trading parameters" when automated includes "Portfolio Rebalancing Decisions ... based on pre-defined rules or market conditions" and signal-based or quantitative models; automated order management (slicing, re-routing) is in scope. | [3], [5] | [3] para. 11, item 4, pp. 2 to 3; [5] ESMA_QA_1490 (Q&A 3.33, 2022) | primary | high |
| 7 | The algorithmic-trading duties (systems, risk controls, notification) are addressed to investment firms ("An investment firm that engages in algorithmic trading ...", MiFID II Art. 17(1); "Obchodník s cennými papíry, který provádí algoritmické obchodování ...", ZPKT § 17c(1)); an investment firm is a "legal person" providing investment services to third parties or investment activities on a professional basis; the ESMA briefing addresses investment firms and venue members. | [1], [7], [3] | [1] Art. 4(1)(1), Art. 17(1); [7] § 17c odst. 1; [3] para. 4 | primary | high |
| 8 | Czech law (ZPKT § 2(1)(s), version 01.09.2026 to 31.12.2026) transposes the same definition word for word, including the four exclusions ("potvrzení pokynů" = confirmation of orders). | [7] | § 2 odst. 1 písm. s) | primary | high |
| 9 | The Trading 212 API Terms (12.11.2026, file unchanged since run 20261211T1200) prohibit API use "for Algorithmic Trading purposes" and define it with the MiFID wording ("with limited to no human intervention") but **without** the statutory exclusions; they also contemplate third-party "API Client" software acting "on your behalf" and "automated mass data entry" within rate limits. | [8] | cl. 4.2(a), p. 4; cl. 11, p. 10; cl. 6.6, p. 7 | primary | high |
| 10 | The Invest Terms of Trading 212 Markets Ltd, new version 11.12.2026, keep the prohibition for the Share Dealing Services as a whole and the right "to unilaterally close any such Invest Account", with the same definition. | [9] | cl. 5.1, p. 7; Definitions, p. 59 | primary | high |
| 11 | Trading 212's own AI-agent plugin states: "You are required to comply with our API Terms at all times. As required by MiFID II, you are prohibited from using this tool for algorithmic trading." Trading 212 thus reads its ban through MiFID II. | [10], [11] | [10] README, "Disclaimer"; affiliation: [11] staff post #1 links the repository as "our README file" | primary (company material; README undated) | medium |
| 12 | Trading 212 staff promote connecting the live API to AI agents (Claude Code, Codex) that "Buy and sell shares via market, limit, stop, and stop limit orders" (4 Feb 2026), i.e. program-transmitted orders that the user instructs are expected use. | [11] | post #1, 2026-02-04 | primary (official staff post on company forum) | medium |
| 13 | Three user questions on the company forum in October 2026 asking what counts as algorithmic trading received no staff answer; no official Trading 212 interpretation of "limited to no human intervention" was found in the terms, help centre, API docs or forum. | [12], search log #12, #14, #17, #22 | threads 93694, 93804, 93690 (raw JSON) | own (observation of absence) | low |
| 14 | Classification of five EvilTrade designs (table in Analysis 2): read-only API and "inform, then the user enters the order" are outside; "program builds the order, user clicks approve" is inside the MiFID/ESMA reading and therefore at high risk under the Trading 212 terms; fully automatic is prohibited. | own, from #2 to #11 | Analysis 2 | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. The legal test is "who determines the parameters", not "who presses the button"

The question for Q-048 was whether a human approval step turns an algorithmic design into a
non-algorithmic one. The texts answer it in three layers that agree.

- **Level 1 (MiFID II, #1).** The definition hinges on the algorithm *determining individual
  parameters* (whether, when, price, quantity, management) with "limited or no human
  intervention". The words "limited ... intervention" already imply that some human involvement
  is compatible with algorithmic trading. The carve-outs are functional: routing, processing
  "involving no determination of any trading parameters", confirmation, post-trade.
- **Level 2 (Delegated Regulation 2017/565, #2).** "Limited" is defined broadly: an automated
  decision "at any of the stages of initiating, generating, routing or executing" is enough.
  A program that generates the order (instrument, side, quantity, timing) has made decisions at
  the generating stage, whatever happens afterwards.
- **Level 3 (ESMA, 2026, #3 to #6).** ESMA addresses exactly the argument this run was asked to
  test: firms that require a trader to authorise each order and therefore claim they do not
  trade algorithmically. ESMA rejects it. The exclusion holds only where a human determines
  *all* parameters. The "confirmation of orders" carve-out, which might look like it covers a
  confirm button, refers to systems that confirm orders without determining parameters (for
  example confirming execution back to the client), not to a human approving a
  machine-generated order. The briefing is non-binding, but it is the EU supervisors' stated
  common reading, and the Czech transposition (#8) is word for word the same, so a Czech or
  Cypriot supervisor would start from it.

The same briefing keeps one door open: an algorithm that only *informs* a trader of an
opportunity is not algorithmic trading, provided execution is not algorithmic and the algorithm
"doesn't determine any of the parameters of the order" (#5). This is the line EvilTrade can use.

### 2. What this means for EvilTrade designs at Trading 212

The Trading 212 terms borrow the MiFID definition but drop its exclusions (#9), so if anything
they are broader than the law; and Trading 212's own plugin says the ban is "required by MiFID
II" (#11), which suggests the broker would read it the ESMA way. On the other hand Trading 212
actively promotes AI agents that place orders through the live API at the user's instruction
(#12), so transmitting a human-specified order through software is plainly expected use.
Putting these together (own inference, #14):

| Design | Who determines whether / when / quantity | MiFID / ESMA reading | Risk under Trading 212 terms |
|--------|------------------------------------------|----------------------|-------------------------------|
| A. Read-only API: positions, history, CSV for tax records and monitoring | no orders | not trading | none found |
| B. AutoInvest (Trading 212's own recurring plan) | the user, once, in the broker's feature | the broker's service, not a client algorithm | none (run 20261211T1200) |
| C. Program computes a monthly signal and **notifies** the user; the user decides and enters the order in the app, or types instrument, side and quantity into a thin API script | the user | algorithm only informs (#5); script only transmits a human-specified order (processing without determining parameters, #1, #4) | low; it matches the use Trading 212 promotes (#12) |
| D. Program **builds** the complete order (instrument, side, quantity, timing) and sends it through the API after the user clicks "approve" | the program; the user only vetoes | algorithmic trading (#2, #3, #4) | high: prohibited on the most likely reading; account closure possible (#10) |
| E. Fully automatic monthly orders | the program | algorithmic trading | prohibited (run 20261211T1200) |

Design C carries one grey point. If the notification says "sell 3.4127 units of VWCE now" and
the user copies that number, the algorithm has arguably determined the quantity. The cleaner
form is a notification that states only the rule's state ("the 10-month rule switched to
cash"), with the user choosing the action and amount (for a long/cash overlay this is simply
"sell all" or "invest the cash"), and the user choosing the moment of entry. For a rule that
fires at most about 12 times a year, often only 1 to 3 times, the user's time cost is a few
minutes per signal, which the user said is acceptable (DECISIONS.md, 2026-12-11).

### 3. Does MiFID II bind the user at all?

No duty in Art. 17 or ZPKT § 17c to 17e is addressed to a private client: they bind investment
firms (#7), and a natural person trading their own money through a broker is neither a legal
person nor providing services to third parties. Algorithmic trading by a retail client is
therefore not unlawful in itself; it is a contractual matter with the broker, and brokers that
permit it (Interactive Brokers, run 20261210T0900) carry the controls themselves. Why Trading
212 bans it is not stated; plausible reasons (operational load, its own MiFID controls as an
executing firm and systematic internaliser) are own speculation and change nothing for the
user. This answers the regulatory part of Q-028 for the current designs: there is no Czech or
EU registration, notification or licensing duty for the user from running a low-frequency
personal bot; the only constraint is the broker contract. Market abuse rules apply to everyone,
but monthly orders of a few thousand CZK in a large ETF raise no realistic issue.

### Counter-arguments and limitations

- **The contract, not ESMA, decides.** Trading 212 interprets its own terms, and its sanction is
  discretionary. It could tolerate design D (it promotes agent-based ordering) or object even to
  C if it saw a pattern of program-driven orders. The ESMA reading makes D *likely* prohibited,
  not certainly; only a written answer settles it, and even that is not a contract amendment
  (terms can change; the API Terms changed on 12.11.2026).
- **"Limited" might be read narrowly.** One could argue that a human decision on every single
  order is more than "limited" intervention (the view noted as own inference in run
  20261211T1200). ESMA para. 13 contradicts that view directly; this run found no regulator,
  court or broker text supporting it (search log #6, #20, #22). That earlier inference should
  be treated as refuted.
- **Briefing is non-binding and addressed to firms.** True (#3, #7), but the user's broker is an
  investment firm that will apply it to its own interpretation, and Trading 212 already cites
  MiFID II for its ban (#11).
- **ESMA_QA_1597** ("Does a simple algorithm qualify as algorithmic trading?") was deleted on
  21 October 2026 (search log #9); its former answer could not be read. The 2026 briefing
  appears to supersede it; this is an inference.
- **No comparable broker terms were opened** that draw an explicit line at human confirmation
  (search log #18, #21). The 06:00 run covers broker terms.
- **Not a strategy assessment.** No profitability claim is made, so the checklist of PROTOCOL
  4.4 and `benchmark.py` do not apply; designs C and D have the same trading costs as the API
  case already modelled (runs 20261211T1200, 20261211T1500).

### Deviations from the pre-registration

The prior (grey zone, leaning against the approve-button design; "inform, then decide by hand"
clearly outside; MiFID duties bind firms) was confirmed, and more strongly than expected: the
2026 ESMA briefing, which the prior did not know of, addresses human authorisation of orders
explicitly. Searches for the opposite answer found nothing. Comparable broker terms were not
reached (left to the 06:00 run). No other deviations.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 / #4 ESMA: authorisation "does not negate"; exclusion only where a human determines all parameters | [3] re-downloaded at self-check, same sha256 (7db767...a95); both quotes found verbatim in the PDF text | confirmed | none |
| #9 Trading 212 API Terms prohibition and definition | [8] re-downloaded, same sha256 (12a479...5c9); cl. 4.2(a) and cl. 11 quotes found verbatim | confirmed | none |
| #2 Delegated Reg. 2017/565 Art. 18 | Live re-open failed (EUR-Lex returned HTTP 202 with an empty body three times); compared against the raw HTML of the consolidated version 02017R0565-20220802 and of the original 32017R0565 downloaded earlier in this run: quote found verbatim in both | confirmed (against this run's raw copy) | none |

Extra counter-evidence search (search log #22): "Trading 212 support reply API algorithmic
trading confirmed allowed rebalancing script manual approval". Result: affiliate blog,
unofficial wrappers, an old API-beta thread; no official statement permitting program-generated
orders with human approval. Conclusion unchanged.

Confidence caps: #1 to #10 are law text, regulator documents and the broker's current terms read
in full this run (`primary`, high; empirical-claim caps do not apply because these are facts of
record about rules and their stated interpretation). #11 and #12 rest on company material
whose affiliation is shown only by a forum staff post, so medium. #13 and #14 are `own`, low.

## Implications for EvilTrade

- **D4 (platform).** The semi-automated path at Trading 212 survives only in the "inform, then
  the user decides and enters" form (design C). A one-click approve flow (design D) should be
  treated as prohibited unless Trading 212 confirms otherwise in writing. Practical design for a
  monthly overlay at Trading 212: the bot computes the signal from end-of-day data and notifies;
  the user places the order in the app (or through a minimal script where the user types the order);
  the bot reads positions through a read-only key for records. Fully automated orders stay at a
  broker that permits them (06:00 run).
- **D6 (validation).** The live micro stage at Trading 212 must use design C; its "mechanics"
  checks then cover the notification and record-keeping path, not automated order placement.
  Measuring cost per fill still works (fills are read through the API).
- **D1 / D5.** No change: the passive default (AutoInvest) is unaffected; the overlay option
  remains feasible with a few minutes of manual work per signal.
- **D7 / Q-028.** No regulatory duty for the user arises from personal, low-frequency
  algorithmic trading; the constraint is contractual.
- **Correction for the review.** Run 20261211T1200 Analysis 2 called a human decision on every
  order "arguably outside the definition" (own inference, low). ESMA para. 13 contradicts that
  for the approve-button form; the review may want to add a note there and in INDEX.md
  ("possibly for human-confirmed orders (Q-048)").

Questions for the user:

- **U-8 (proposal): send the written question below to Trading 212 support** (in-app chat or
  e-mail from the account's address), and paste the answer into the project. The run did not send
  anything. Draft, neutral, in English:

  > Subject: API Terms clause 4.2(a) – which of these set-ups count as "Algorithmic Trading"?
  >
  > Hello, I hold an Invest account with Trading 212 Markets Ltd. Before using the Public API on
  > my live account I want to be sure I comply with clause 4.2(a) of the API Terms (version
  > 12.11.2026) and clause 5.1 of the Invest Terms (version 11.12.2026). I would trade one UCITS
  > ETF, without leverage, at most about 12 times a year. Could you confirm for each set-up below
  > whether it is permitted?
  > 1. A program uses the API read-only (positions, history, exports) for my records; it places
  >    no orders.
  > 2. A program calculates a monthly signal from end-of-day prices and notifies me; I decide and
  >    place the order myself in the Trading 212 app.
  > 3. As 2, but I place the order myself through the API with a small script in which I type
  >    the instrument, side and quantity each time.
  > 4. A program prepares a complete order (instrument, side, quantity, order type) and sends it
  >    through the API only after I review and approve that individual order.
  > 5. A program sends the monthly order through the API automatically, without my approval of
  >    each order.
  >
  > Does the Algorithmic Trading prohibition also apply to the demo (practice) environment?
  > Please answer in writing so that I can keep the reply for my records. Thank you.

## Open questions

Appended to the Inbox of `open-questions.md`:

- 2026-12-12 | 20261212T0300_Human-Confirmed-Orders-Algo-Definition | Infrastructure | D4, D6 | P2 | Design C ("bot notifies, user enters the order"): how much does a delay of 1 to 5 trading days between a month-end signal and the manual order cost a 10-month SMA or 12-month momentum overlay (published evidence or own backtest), and what operational safeguards (reminders, missed-signal rule, records) does the manual step need?
- 2026-12-12 | 20261212T0300_Human-Confirmed-Orders-Algo-Definition | Platforms and fees | D6 | P3 | Does the Trading 212 Algorithmic Trading prohibition apply to the demo (practice) environment, so that a fully automated paper stage there is allowed? (Included in the draft support question U-8; close when answered.)

## Sources

1. Directive 2014/65/EU (MiFID II), consolidated version 02014L0065-20260606, EUR-Lex. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02014L0065-20260606, accessed 2026-12-12, official page (full text). The 2024-03-28 consolidated version was also read; Art. 4(1)(39) is identical.
2. Commission Delegated Regulation (EU) 2017/565, consolidated version 02017R0565-20220802 (latest listed) and original 32017R0565, EUR-Lex. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02017R0565-20220802, accessed 2026-12-12, official page (full text).
3. ESMA, "Supervisory Briefing on Algorithmic Trading in the EU", ESMA74-1505669079-10311, 26 February 2026. https://www.esma.europa.eu/sites/default/files/2026-02/ESMA74-1505669079-10311_Supervisory_Briefing_on_Algorithmic_Trading_in_the_EU.pdf, accessed 2026-12-12, official page (full text, PDF).
4. ESMA, Q&A ESMA_QA_1603 (Q&A 3.7, MiFID II/MiFIR market structures), answer 03-04-2017. https://www.esma.europa.eu/print/pdf/node/203923, accessed 2026-12-12, official page (full text).
5. ESMA, Q&A ESMA_QA_1490 (Q&A 3.33), answer 15-07-2022. https://www.esma.europa.eu/print/pdf/node/203755, accessed 2026-12-12, official page (full text).
6. ESMA, Q&A ESMA_QA_1597, "Does a simple algorithm qualify as algorithmic trading?". https://www.esma.europa.eu/print/pdf/node/203917, accessed 2026-12-12, official page (states "deleted on 21 October 2026"; answer not accessible).
7. Zákon č. 256/2004 Sb., o podnikání na kapitálovém trhu, znění 01.09.2026 to 31.12.2026 (verze 60), zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/2004-256, accessed 2026-12-12, official page (full text, consolidated by the publisher).
8. Trading 212, "API Terms", last updated 12.11.2026. https://www.trading212.com/legal-documentation/API-Terms_EN.pdf, accessed 2026-12-12, official page (full text, PDF).
9. Trading 212 Markets Ltd, "Invest Terms", last updated 11.12.2026. https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-12, official page (full text, PDF).
10. trading212-labs, "Trading 212 API Agent Skills", README.md. https://github.com/trading212-labs/agent-skills (raw: https://raw.githubusercontent.com/trading212-labs/agent-skills/master/README.md), accessed 2026-12-12, official page (company repository, undated).
11. Trading 212 Community, "Trading 212's API can now integrate with AI", staff post of 2026-02-04. https://community.trading212.com/t/trading-212s-api-can-now-integrate-with-ai/90278, accessed 2026-12-12, official page (staff post).
12. Trading 212 Community, threads 93694, 93804 and 93690 (October 2026). https://community.trading212.com/t/93694, /t/93804, /t/93690, accessed 2026-12-12, used only to observe the absence of a staff answer.

Leads not accessed: AFM-hosted copy of an ESMA briefing on AI in trading (afm.nl, "page not found"); former answer of ESMA_QA_1597 (deleted); Saxo "auto trading" terms and other broker terms that draw a line at human confirmation (for the 06:00 run); commit history of the trading212-labs repository (outside this session's GitHub access).
