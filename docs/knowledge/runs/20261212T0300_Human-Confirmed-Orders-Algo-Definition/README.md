# Human-confirmed orders and the definition of algorithmic trading

- Run: 20261212T0300_Human-Confirmed-Orders-Algo-Definition
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-048, Q-028   Decisions: D4, D6
- Research question: Does a design in which a program proposes each order and the user approves it by hand fall outside "Algorithmic Trading" as defined in the Trading 212 terms and in MiFID II Art. 4(1)(39), and what written question should be sent to Trading 212 support?
- Devil's advocate: no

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
