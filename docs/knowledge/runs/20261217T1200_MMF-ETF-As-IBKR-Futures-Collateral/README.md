# Money-market ETF as the cash of an IBKR futures account

- Run: 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-129, Q-108 (collateral part)   Decisions: D4, D7, D1
- Research question: Can the idle cash of an IBKR Ireland futures account sit in an EUR overnight-rate money-market UCITS ETF that still counts towards futures margin (haircut, margin treatment, forced-liquidation risk), what does it yield after TER and spreads against IBKR's cash interest rule, and how is its gain taxed next to futures for a Czech natural person?
- Devil's advocate: no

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
