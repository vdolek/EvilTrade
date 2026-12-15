# Czech tax on active instruments: futures, options, crypto and short-held securities

- Run: 20261215T1800_CZ-Tax-Active-Instruments
- Status: complete
- Model: claude-opus-5-5
- Pillar: CZ regulation and taxes
- Questions: Q-036, Q-037 (reopened), Q-095   Decisions: D7, D2, D1
- Research question: How are gains and losses from futures, options, crypto (including crypto-to-crypto and stablecoin swaps) and short-held securities taxed for a Czech natural person who cannot rely on the 100 000 CZK exemption (U-14 yes), can losses in one category offset gains in another in the same year, and how much of a gross edge does tax remove for each family compared with buy and hold held over 3 years?
- Devil's advocate: no

This is research, not tax advice.

Length: about 3 100 words, slightly over the soft limit, because the instrument table and the tax-drag grid had to stay together to answer the question; not split into two runs.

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

## TL;DR

For a non-business Czech natural person every active instrument the research is considering is
taxed at 15 % on each year's net gain of its "kind" of income, with no carry-forward and no
offset against salary. Shares and ETFs are one kind (§ 10(1)(b) point 2); futures, options,
CFDs and crypto-assets all appear to fall under the same other kind, "jiná věc" (point 3), so a
derivatives loss can probably reduce a crypto gain in the same year but never a securities gain
(low confidence: no authority says so expressly). A crypto-to-crypto or crypto-to-stablecoin swap
is a taxable exchange at market value, and e-money-token stablecoins (USDC, EURC) do not get the
100 000 CZK crypto exemption. Taxing every year's gain while the benchmark is exempt after
3 years costs an active strategy about 1.2 points a year of gross return in the 7 % scenario,
rising to about 2.0, 3.2 and 4.6 points at strategy volatilities of 20 %, 40 % and 60 %, because
losing years are not credited; a zero-edge strategy pays about 0.6 to 3.6 % of the account a
year in tax on pure noise.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | § 10(1) lists the "jednotlivé druhy příjmu" (individual kinds of income); letter b) covers income from a paid transfer of "1. nemovité věci, 2. cenného papíru a 3. jiné věci". Securities and "other things" are separate points. | [1] | § 10 odst. 1 písm. b) | primary | high |
| 2 | Where expenses of one kind exceed its income, "k rozdílu se nepřihlíží" (the loss is ignored); the 50 000 CZK small-income exemption does not apply to any kind under letter b). | [1] | § 10 odst. 4 sentence 3; § 10 odst. 3 písm. a) | primary | high |
| 3 | The official 2025 return instructions treat each kind separately ("dva obytné domy a ... několik cenných papírů ... dva druhy příjmů") and state that a loss of one kind cannot offset another ("ztrátu z cenných papírů nelze kompenzovat příjmem z prodeje domu"); code D is "prodej cenných papírů", F "jiné ostatní příjmy". | [2] | Annex 2 (tax year 2025), section 2, "Údaje v tabulce", "Sloupec 4" | primary | high (with #4) |
| 4 | GFŘ guidance: "Za jinou věc se považuje také nehmotná věc, např. právo na pohledávku nebo měnový pár"; individual kinds are e.g. sales of immovable things, of movable things, of securities. Derivatives are not named. | [7] | D-59, K § 10 odst. 1 písm. b) and K § 10 odst. 4 point 1, p. 15 | primary-old (effective 1 Jan 2023) | medium |
| 5 | GFŘ: crypto income of a non-business natural person is "příjem podle § 10 odst. 1 písm. b) bod 3"; income from exchanging one cryptocurrency for another is taxed like income from an exchange ("Obdobně je zdaňovaný i příjem plynoucí ze směny kryptoměny za jinou kryptoměnu"). | [3] | Info č. j. 18809/22/7100-40050-205680, section 3, pp. 13–15 | primary-old (2022) | medium |
| 6 | Statute: income includes non-monetary income "dosažený i směnou"; for a thing acquired by exchange the expense is its value under the valuation act. | [1] | § 3 odst. 2; § 10 odst. 5 | primary | high |
| 7 | The 100 000 CZK crypto exemption excludes e-money tokens ("s výjimkou elektronického peněžního tokenu"); the 3-year crypto test continues only when the **issuer** exchanges a crypto-asset for another, so an exchange the holder makes restarts the holding period. | [1] | § 4 odst. 1 písm. zj), zk) | primary (wording); own (restart inference) | high (wording), medium (restart, with #5) |
| 8 | A professional legal article (2025): the tax administration treats every crypto exchange as a taxable event, and USDT or USDC "se tedy daňově neodlišuje od bitcoinu". | [6] | section "Daňová úprava kryptoměn v ČR a její vztah ke stablecoinům" | secondary | medium (with #5) |
| 9 | KV KDP 625, version 29 Apr 2026 (KV 04/26), GFŘ position "Souhlas se závěry předkladatele": the crypto exemptions apply only to crypto-assets that fit the MiCA "regulatornímu a účelovému rámci", not to all crypto-assets in the widest technical sense. | [4] | section 2.1.1; "Stanovisko GFŘ", p. 5 | secondary (official KV minutes, GFŘ position) | medium |
| 10 | Income from trading financial derivatives "není od daně z příjmů osvobozen" and is § 10(1)(b) point 3 income. No source opened places derivatives under the residual letter r) (which would carry the 50 000 CZK exemption). | [5]; search log #19, #22 | answer of 25 May 2017 | secondary (older than 12 months) | medium (not exempt), low (point 3 vs letter r) |
| 11 | Tax drag (own, `tools/benchmark.py`, 50 000 CZK, 3 years, benchmark VWCE exempt after 3 years, active side 15 % yearly with no exemption): break-even gross return minus the same with 0 % tax = 1.21 points (deterministic), 1.41 / 1.96 / 3.21 / 4.57 points at strategy volatility 10 / 20 / 40 / 60 % in the 7 % scenario; 0.68 to 4.30 in the 4 % and 1.73 to 4.85 in the 10 % scenario; the same at 10 years and at 1, 12 and 250 round trips. | own | data/tax_drag.sh, data/tax_drag_output.txt | own | low |
| 12 | Tax on noise (own simulation): a strategy with zero expected gross return pays about 0.6 % (volatility 10 %), 1.2 % (20 %) and 3.6 % (60 %) of the account a year in tax because only winning years are taxed; netting two uncorrelated half-size strategies of the same kind saves 0.17 / 0.35 / 1.05 points a year (half that at correlation 0.5). | own | data/netting_sim.py, data/netting_sim_output.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### Instrument by instrument (tax years 2026 and 2027)

The ITA has no rule written for derivatives held by a non-business natural person (search log
#2): the word "derivát" appears only in corporate and pension provisions. Classification
therefore rests on § 10(1) and on guidance.

| Instrument | Kind of § 10 income (best reading) | Exemptions | Loss offset in the same year | Confidence |
|------------|------------------------------------|------------|-----------------------------|------------|
| Shares, UCITS ETFs held < 3 years | (b) point 2, code D | 3-year test; 100 000 CZK proceeds limit unusable for this user (U-14) | only against other securities gains | high (#1–#3) |
| Exchange futures and options (Eurex, CME micro) | (b) point 3 "jiná věc" | none: no time test, no proceeds limit, no 50 000 CZK | against other point-3 income (other derivatives, crypto, CFDs, FX pairs) | medium (not exempt), low (netting with crypto) |
| CFDs, forex pairs | (b) point 3 ("měnový pár" is a "jiná věc" in D-59) | none | as above | medium |
| Spot crypto (MiCA crypto-assets) | (b) point 3 | 3-year test; own 100 000 CZK limit separate from securities | as above | medium (#5, #9) |
| E-money tokens (USDC, EURC) | (b) point 3 | 3-year test only; no 100 000 CZK limit | as above | high (wording, #7) |
| Crypto outside the MiCA framework | (b) point 3 | possibly none (KV 04/26) | as above | medium (#9) |
| EUR cash converted back to CZK (Q-095) | § 10(4) FX sentence pointing to letter q) (drafting leftover) or point 3 | none found | unclear | low (unchanged from run 14/0300) |

**Why derivatives and crypto probably net against each other but not against securities.**
The statute names the kinds of income in § 10(1) and splits letter b) into three points; the
official form instructions (#3) and D-59 (#4) treat a sale of securities and a sale of other
things as different kinds, with examples showing that kinds are counted at the level of the
points, not of the letter. The GFŘ places crypto under point 3 (#5) and the only professional
source on derivatives does the same (#10). If both are point 3, they are one kind, and a loss on
futures reduces a gain on crypto in the same year. No authority states this expressly, and a
2024 reader question in a professional database asks exactly this and says "nikde není oficiálně
komentováno" (search log #27; the answer was behind a paywall). D-59's own example still says
"movitých věcí", the pre-2021 wording of point 2, so a tax office could also read crypto and
derivatives as different sub-kinds. **Confidence for netting derivatives with crypto: low.**
That securities losses cannot absorb derivative or crypto gains (and vice versa) is supported by
the statute's split, the form instructions and D-59: medium to high.

**Residual letter r) as the counter-reading.** A closed futures position or an expired option is
arguably not a "paid transfer" of a thing; if it were residual income under letter r), it would
be a separate kind and the 50 000 CZK exemption of § 10(3)(a) would apply. No source opened
supports this (search log #22), the 2017 Q&A says point 3, and the counter-searches found nothing
better. Practically, the 50 000 CZK limit is on gross income ("úhrn příjmů"), which an active
futures strategy exceeds quickly, so even this reading would help only a tiny test account.

**Timing of futures income.** No Czech source on when a natural person's futures income arises
(daily variation margin versus closing) was found (search log #24). The cautious practice for the
bot: record each closed position as income or expense in the year it is closed, avoid holding
positions across 31 December where possible, and log daily variation margin anyway. Confidence:
low; added to the Inbox.

**Crypto swaps and stablecoins (Q-037).** The statute counts income "dosažený i směnou" (#6),
the GFŘ says crypto-to-crypto exchanges are taxed (#5), and a professional article says the same
for stablecoins (#8). The 3-year test is preserved only when the issuer swaps the token (#7), so
a holder's swap starts a new 3-year period. Moving BTC into USDC to "park" a trend strategy's
cash is therefore a taxable sale at market value, and the USDC sale does not even count toward
the 100 000 CZK crypto exemption. A bot that trades against EUR (fiat) rather than a stablecoin
avoids the e-money-token exclusion but not the tax. New since run 10/0600: the 2026 version of
KV KDP 625 (#9), agreed by the GFŘ, limits the crypto exemptions to crypto-assets within the
MiCA framework; for a bot trading BTC or ETH at a MiCA-authorised venue this changes nothing,
but small or unregulated tokens may get no exemption at all.

**Rate and other income.** The rate is 15 %, 23 % only on the part of the whole tax base above
36 times the average wage (run 10/0600, reviewed), so at the user's account sizes 15 % applies to
the trading gain. The general 100 000 CZK securities exemption is unusable for this user (U-14).

### Effect on the benchmark comparison

Parameters (BENCHMARK.md defaults unless stated): 50 000 CZK (results are size-independent here
because costs are proportional), VWCE benchmark with TER 0.14 %, half-spreads 0.01 % and 0.02 %,
FX 0.15 %; tax 15 % with `--small-sales-exemption 0` (U-14, so the benchmark is tax-free only
through the 3-year test) and `--active-small-sales-exemption 0`; volatility 10 to 60 %;
4 000 simulations. Tax drag = break-even with 15 % tax minus break-even with 0 % tax, which
isolates tax from cost (data/tax_drag_output.txt).

| Benchmark scenario (3 years) | deterministic | vol 10 % | vol 20 % | vol 40 % | vol 60 % |
|------------------------------|---------------|----------|----------|----------|----------|
| 4 % | 0.68 | 1.03 | 1.65 | 2.93 | 4.30 |
| 7 % | 1.21 | 1.41 | 1.96 | 3.21 | 4.57 |
| 10 % | 1.73 | 1.84 | 2.32 | 3.52 | 4.85 |

The 0 % benchmark scenario was not separated; there the deterministic drag is small (tax only
on the strategy's own gain). The 10-year figures differ by at most 0.07 points. Break-even per
round trip at 7 %, 3 years, 12 round trips: 71.1 bps with tax and 61.0 bps without (scaled from
8.53 % and 7.32 %); at 250 round trips 7.2 and 6.7 bps.

Mapping to the families researched today (unreviewed runs; volatilities from those runs or
standard values, so the mapping is `own`, low):

| Family (run) | Typical volatility | Tax drag at 7 % | Offset partners |
|--------------|-------------------|-----------------|-----------------|
| Intraday index micro future, one contract on 50 000 to 100 000 CZK (unreviewed, run 20261215T0300_DA-Intraday-Algo-Steelman) | 20 to 40 % of account (leverage 1.5 to 3x) | about 2 to 3.2 points | crypto, other derivatives |
| Trend following or carry on futures (unreviewed, run 20261215T0600_Active-Strategy-Families-Ranked) | 10 to 20 % | about 1.4 to 2 points | crypto, other derivatives |
| Short-held ETF or share timing | 10 to 20 % | about 1.4 to 2 points | securities only |
| Spot BTC trend rule (unreviewed, run 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax) | 40 to 60 % | about 3.2 to 4.6 points | derivatives |

These add to the cost hurdle already found by the 03:00 to 15:00 runs. Today's 06:00 run
(unreviewed) reported a tax hurdle of about 1.1 to 1.5 points; this run confirms the
deterministic part (1.21 points) and shows that volatility adds 0.2 to 3.4 points more.

### Counter-arguments and limitations

- **Netting is the weakest link.** If a tax office treated derivatives and crypto as different
  kinds (or derivatives as letter r), the netting saving in #12 disappears; if it treated them as
  one kind, a mixed bot gains 0.2 to 1 point a year. Neither changes the conclusion that tax is a
  material extra hurdle.
- **The tool models one strategy with no carry-forward;** real strategies with negative skew
  (option selling) suffer less from the asymmetry in normal years and more in crash years. The
  normal-return model is a simplification.
- **Old guidance.** D-59 (2023) and the GFŘ crypto information (2022) are older than 12 months
  and are capped at medium. The KV minutes of April 2026 are recent but do not cover swaps.
- **Not checked:** health and social insurance on § 10 income (parked Q-021), the s.r.o.
  alternative (Inbox from run 0300), and court decisions (the case-law database was
  rate-limited).
- **Deviations from the pre-registration.** Hypotheses 1, 4 and 6 confirmed (6 with a larger
  volatility effect than expected: up to 4.6 points). Hypothesis 3 was wrong in its main part:
  there is no special statutory sentence letting derivatives offset securities; instead the
  likely offset is between derivatives and crypto. Hypothesis 2 (timing) found no source.
  Hypothesis 5 unchanged from run 14/0300. The explanatory memorandum of the 2025 crypto
  amendment was not opened (the crypto rules came from a deputies' amendment, which the KV minutes
  quote in full); NSS case law could not be searched.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1, #2, #6, #7 statute wording | [1] re-downloaded, exact-string search (search log #26) | all strings found once, version 157 | none |
| #3 loss of one kind not offset; two houses plus securities = two kinds | [2] re-downloaded | strings found once | none |
| #5 crypto § 10(1)(b) point 3, swaps taxed | [3] re-downloaded | strings found once | none |
| #9 MiCA framework limit, GFŘ agreement | [4] re-downloaded | strings found once | none |

Extra counter-evidence search after drafting (search log #27): looked for any source saying
crypto losses cannot offset derivative gains or vice versa; found only an unanswered (paywalled)
expert question confirming the point is not officially settled; netting confidence kept at low.
Confidence caps: #4, #5 primary-old capped at medium; #8, #9, #10 secondary capped at medium;
#11, #12 own, low; #3 rated high together with #4 as a fact of record (official form instructions
for 2025, within 12 months).

## Implications for EvilTrade

- **D1 (active part):** tax is a second hurdle next to costs. In the 7 % scenario an active
  strategy needs about 1.2 points of gross edge a year just to pay the yearly tax that the
  3-year-held benchmark avoids, and 2 to 4.6 points if it is as volatile as leveraged futures or
  crypto. Together with today's runs (no family with credible net edge), this strengthens "no
  active bot beats buy and hold for this user" (low, own).
- **D7:** extend the tax module of the bot: classify every closed position by kind (securities,
  code D; "jiná věc" for derivatives, CFDs, crypto), net only within a kind, never across years;
  treat every crypto swap, including into a stablecoin, as a sale at market value in CZK at the
  time of the swap and start a new 3-year period; keep the crypto proceeds sum separately from
  the securities sum; flag e-money tokens as not eligible for the 100 000 CZK crypto exemption;
  book futures and options in the year of closing and avoid open positions over 31 December
  until Q-timing is answered.
- **D2:** if crypto is ever traded, quote it against EUR rather than parking in a stablecoin;
  trade only MiCA crypto-assets at authorised venues (exemption scope, #9).
- **Benchmark tool:** no change needed; use `--small-sales-exemption 0` too for this user
  (U-14), because the benchmark's own sales inside 3 years are also taxable.

Questions for the user: None.

## Open questions

- 2026-12-15 | 20261215T1800_CZ-Tax-Active-Instruments | CZ regulation and taxes | D7 | P3 (P2 if a futures strategy survives) | When does a non-business natural person realise income on exchange futures (daily variation margin or closing) and on options (expiry, exercise), and how are positions open on 31 December treated? Find GFŘ, KV KDP or court sources.
- 2026-12-15 | 20261215T1800_CZ-Tax-Active-Instruments | CZ regulation and taxes | D7, D1 | P3 | Are derivatives (futures, options, CFDs) and crypto-assets the same "kind" of § 10 income (both § 10(1)(b) point 3), so that losses in one offset gains in the other in the same year, or is cash-settled derivative income residual income under letter r)? Look for KV KDP minutes, NSS decisions, the paywalled dauc expert answer 40709 (2024).
- 2026-12-15 | 20261215T1800_CZ-Tax-Active-Instruments | CZ regulation and taxes | D2, D7 | P3 | Which crypto-assets fall outside the "MiCA regulatory and purposive framework" of KV KDP 625 (version 29 Apr 2026), for example tokens bought before MiCA or at a non-authorised venue, and would BTC or ETH bought at Kraken or Coinmate keep the 3-year exemption?

## Sources

1. Act No. 586/1992 Coll., Income Tax Act, consolidated version 157 (valid for tax year 2026),
   zakonyprolidi.cz. https://www.zakonyprolidi.cz/cs/1992-586. Accessed 2026-12-15. Official page
   (full text). § 3(2), § 4(1)(zj), (zk), § 4(3), § 10(1), (3), (4), (5).
2. Financial Administration, Příloha č. 2 to the personal income tax return for tax year 2025
   (25 5405 vzor 30), form 5405-P2 vzor 21, with instructions.
   https://financnisprava.gov.cz/assets/tiskopisy/5405-P2_21.pdf. Accessed 2026-12-15. Official
   page (full text).
3. GFŘ, "Informace k daňovému posouzení transakcí s kryptoměnami (např. bitcoin)",
   č. j. 18809/22/7100-40050-205680 (2022).
   https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Info_kryptomeny_GFR.pdf.
   Accessed 2026-12-15. Official page (full text).
4. Koordinační výbor KDP a GFŘ, 625/30.04.25 "Osvobození příjmů z úplatného převodu
   kryptoaktiv", version dated 29.04.2026 (KV 04/26), with GFŘ position.
   https://financnisprava.gov.cz/assets/cs/prilohy/d-placeni-dani/Krypto-29_4_2026.pdf. Accessed
   2026-12-15. Official page (full text).
5. E. Sedláková, "Dotazy a odpovědi: Daň z příjmů fyzických osob", Daně a účetnictví (Wolters
   Kluwer), 25 May 2017. https://www.dauc.cz/clanky/328/dotazy-a-odpovedi-dan-z-prijmu-fyzickych-osob.
   Accessed 2026-12-15. Full text (secondary).
6. E. D. Cvik, O. Řeháček, "Daňový režim stablecoinů v ČR: právní nejasnosti a důsledky
   legislativní novely 2025", Právní prostor, 16 May 2025.
   https://www.pravniprostor.cz/clanky/financni-pravo/danovy-rezim-stablecoinu-v-cr-pravni-nejasnosti-dusledky-legislativni-novely-2025.
   Accessed 2026-12-15. Full text (secondary; contains an outdated reference to § 4(1)(ze)).
7. GFŘ, Pokyn č. GFŘ-D-59, č. j. 75325/22/7100-10111-702407, effective 1 Jan 2023.
   https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf.
   Accessed 2026-12-15. Official page (full text).

Context (opened, not cited as evidence): Ministry of Finance FOI answer MF-903/2025/74-4 of
22 Jan 2025 (https://mfcr.cz/assets/attachments/2025-01-22_Info-106-99-MF-903-2024-74.pdf);
Pokyny k DAP 2025 (https://adisspr.mfcr.cz/dpr/adis/idpr_pub/dpf/dp7/doc/pokyny_dap_2025.pdf).

Leads not accessed: dauc.cz expert answer 40709 "Druhy příjmů u tradingu v přiznání k daním z
příjmů" (8 Apr 2024, answer behind paywall,
https://www.dauc.cz/detail-otazky/40709/druhy-prijmu-u-tradingu-v-priznani-k-danim-z-prijmu);
NSS case law on derivatives and § 10(4) kinds (DirectCase rate-limited); explanatory material of
the 2025 crypto amendment (Chamber print 694/2, amendment D).
