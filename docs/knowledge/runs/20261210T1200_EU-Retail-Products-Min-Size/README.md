# EU retail products and minimum position sizes

- Run: 20261210T1200_EU-Retail-Products-Min-Size
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-008   Decisions: D2 (also touches D3, D4)
- Research question: Which products can an EU retail client legally and practically trade (UCITS and non-UCITS ETFs under PRIIPs, shares, CFDs, futures and micro futures, options, crypto under MiCA), and what are their minimum position sizes relative to a 2 000 CZK account?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. US-domiciled ETFs are in practice not sold to EU retail clients because their issuers
     publish no PRIIPs KID; UCITS ETFs and single shares (including US shares) are available.
     With fractional shares (Trading 212, XTB, IBKR) a 2 000 CZK account can hold ETFs and
     shares in any size down to about EUR 1.
  2. CFDs are available to retail, but only under the ESMA measures that the ČNB made
     permanent: leverage caps of 30:1 (major FX) down to 2:1 (crypto), 50 % margin close-out
     per account, negative balance protection, standard loss warning. Minimum sizes are small
     (fractions of a lot), so CFDs fit 2 000 CZK technically, at high loss base rates.
  3. Futures, even micro futures (CME Micro E-mini, Eurex micro index futures), have a
     notional of several thousand to tens of thousands of USD/EUR and a margin of several
     hundred to a few thousand USD/EUR per contract. They do not fit 2 000 or 5 000 CZK at
     all, and at 50 000 to 100 000 CZK one contract would mean a notional leverage of
     roughly 5 to 15 times the account.
  4. Listed options have a multiplier of 100 (US equity options) and are reachable for EU
     retail mainly at IBKR; one contract usually costs more than a 2 000 CZK account in
     premium or margin, and options require an appropriateness test.
  5. Crypto spot is legal for retail; MiCA authorisation of service providers applies from
     30 Dec 2024 with national transitional periods ending at the latest 1 July 2026, so
     since then a Czech resident should use a MiCA-authorised CASP. Minimum order sizes are
     tiny (a few EUR).
  Expected overall answer: at 2 000 to 5 000 CZK the only unleveraged instruments that fit
  are fractional shares and ETFs and crypto spot; CFDs fit only with leverage; futures and
  options do not fit until well above the scale-up range, if at all.
- **Why this prior:** general knowledge of PRIIPs, ESMA product intervention, CME/Eurex
  contract specs and MiCA, and the 09:00 run (unreviewed) which found fractional shares at
  Trading 212 and IBKR.
- **What would refute or change it:** an official route by which EU retail can buy
  US-domiciled ETFs (e.g. KID published, or execution-only exemption); a futures contract
  listed on a regulated exchange and accessible via a candidate broker with margin below
  about 5 000 CZK (e.g. new "nano" or small micro contracts); ČNB or ESMA rules that changed
  CFD leverage limits after 2019; MiCA transition in CZ ending later than expected or a
  candidate venue not authorised; minimum order sizes or fractional-share limits that make a
  2 000 CZK ETF position impractical.
- **Search plan:** EUR-Lex (PRIIPs Reg. 1286/2014 Art. 13, MiCA Reg. 2023/1114 Art. 143,
  MiFID II product governance), ESMA (CFD product intervention, ESMA register of CASPs,
  MiCA transitional periods list), ČNB (CFD measure, MiCA transition, CASP licences), CME
  and Eurex contract specifications and margin pages, broker help pages (IBKR, Trading 212,
  XTB) only for their own product and minimum-size facts. Key terms: "KID US ETF retail
  PRIIPs", "Micro E-mini contract specifications", "Eurex micro futures", "Micro Bitcoin
  futures", "MiCA transitional period Czech", "fractional shares minimum order".
  **Opposite-answer searches:** "US ETF EU retail without KID" / "elective professional"
  routes; "smallest futures contract retail Europe margin" (nano / micro / event contracts);
  "options KID exchange-traded retail EU" to see whether options are in fact easy.
