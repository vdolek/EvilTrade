# Czech tax on active instruments: futures, options, crypto and short-held securities

- Run: 20261215T1800_CZ-Tax-Active-Instruments
- Status: in progress
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-036, Q-037 (reopened), Q-095   Decisions: D7, D2, D1
- Research question: How are gains and losses from futures, options, crypto (including crypto-to-crypto and stablecoin swaps) and short-held securities taxed for a Czech natural person who cannot rely on the 100 000 CZK exemption (U-14 yes), can losses in one category offset gains in another in the same year, and how much of a gross edge does tax remove for each family compared with buy and hold held over 3 years?
- Devil's advocate: no

This is research, not tax advice.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Futures and options gains of a non-business natural person are § 10(1)(b) income
     ("jiná věc", point 3), never exempt (no 3-year test, no 100 000 CZK limit) and excluded
     from the 50 000 CZK small-income exemption of § 10(3)(a). Expected confidence: medium
     (statute wording plus older secondary sources; no fresh GFŘ document expected).
  2. Timing: for a non-accounting natural person the income arises when the position is
     closed or settled (cash principle); daily variation margin is not taxed day by day. Expected
     confidence: low to medium.
  3. Loss offsetting: inside § 10 a loss of one kind of income is ignored ("k rozdílu se
     nepřihlíží"); I expect the statute (§ 10(4)) to contain a special sentence that lets
     securities sales and derivative ("obchody s cennými papíry / finanční deriváty") results
     be added up together, which would allow a derivatives loss to offset a securities gain in
     the same year, but not crypto against either (crypto is a separate item since 2025).
     Prior strength: weak (about 50 %); earlier run 10/0600 read the official form instructions
     as "separate kinds". No carry-forward in any case.
  4. Crypto: a crypto-to-crypto or crypto-to-stablecoin swap is a taxable exchange at market
     value (§ 3(2) "směnou"); stablecoins that are e-money tokens (USDC, EURC) are excluded
     from the crypto exemptions, so moving into them realises the gain. Expected: probably yes,
     confirmed by KV KDP 625 or the explanatory memorandum of the 2025 amendment (medium).
  5. EUR cash (Q-095): a gain on converting a foreign-currency balance is taxable § 10 income
     with weak classification (low), immaterial at the user's sizes.
  6. Tax drag: an active strategy taxed yearly at 15 % with no exemption and no loss
     carry-forward needs roughly 1.1 to 1.6 points a year more gross return than a benchmark
     exempt after 3 years (7 % scenario), more for volatile strategies because losing years
     are not credited; the differences between families come from volatility and from whether
     losses in one family can offset another, not from the rate.
- Why this prior: earlier reviewed runs (10/0600, 14/0300) read the ITA version 157 and found
  derivatives never exempt and losses netted only within a kind; the offsetting question was
  left open because practitioner sources disagree; today's runs 0600 and 0900 (unreviewed)
  assumed 15 % with no exemption.
- What would refute or change it: a statute sentence, GFŘ guidance or KV KDP minute that puts
  derivatives under § 10(1)(r) (residual, with the 50 000 CZK exemption) or that lets a
  derivatives loss reduce other income; a GFŘ position that a crypto-to-crypto swap is not a
  taxable event; a 2026 or 2027 amendment changing § 10(4); evidence that daily variation
  margin is taxed as it accrues.
- Search plan:
  - Primary: ITA 586/1992 on zakonyprolidi.cz (version for 2026 and 2027): § 3(2), § 4(1)(t),
    (u), (zj), (zk), § 10(1), (3), (4), (5), § 38; explanatory memorandum of the 2025 crypto
    amendment (psp.cz print), KV KDP minutes on crypto (625) and on derivatives, Pokyn GFŘ D-59
    (K § 10), Financial Administration tax return instructions (Annex 2, codes for securities,
    derivatives, crypto), NSS case law (DirectCase search on "finanční deriváty", "§ 10 odst. 4",
    "kryptoměna směna").
  - Secondary: professional tax journals and Big-4 / chamber guidance (Daňová a hospodářská
    kartotéka, Komora daňových poradců, ČDS) for practice on futures timing and loss netting.
  - Counter-searches: "ztráta z derivátů lze započíst proti zisku z akcií", "derivát § 10
    odst. 1 písm. r) osvobození 50 000", "směna kryptoměny není zdanitelná", "stablecoin
    směna nedaňová".
  - Calculations: `tools/benchmark.py --grid` and `--volatility` with
    `--active-small-sales-exemption 0`, per family volatility from today's runs; a small own
    simulation of the loss-offset effect (two families, with and without netting).
