# Daily plan 2026-12-14

- Run: 20261214T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261213T2100_Daily-Review](../20261213T2100_Daily-Review/README.md)
  exists (`Status: complete`). All six research runs planned for 2026-12-13 exist and were set
  to `reviewed`; none is missing, `failed`, stuck `in progress` or `needs rework`. No `run/*`
  branch is pending. Nothing to carry over.
- The review noted that it made no separate `Start:` commit (PROTOCOL 3.3). No effect on today.
- **Weekly checkpoint U-13 is unanswered** (checked at 00:05 Prague: no answer recorded in
  `DECISIONS.md`). The review recommended option (c): narrow to the devil's-advocate runs on
  D2, D6 and D7 plus Q-075, with three research slots a day on 2026-12-14 and 2026-12-15, then
  end the research phase if the criteria are met. A planning run cannot change the schedule (six
  research tasks fire regardless) and must not invent the user's answer. This plan therefore
  keeps six slots but **orders them by the review's priority**: slots 03:00 to 12:00 are the
  narrowed set the user would keep under (b) or (c); slots 15:00 and 18:00 are lower-value
  items that can be dropped without loss if the user narrows.

## Rationale

End-of-research criteria (DECISIONS.md) still unmet: (2) D2, D6 and D7 have never survived a
devil's-advocate run; (3) two consecutive days without a change of leading option (2026-12-13 was
the first). Criterion 4 (no open P1) and 5 (return-over-time rows) are met. So today's main job
is the three missing devil's-advocate runs, plus Q-075, which decides whether option (c) of U-10
(half overlay) is a real alternative to the static mix or a 2000-to-2009 artefact.

**Devil's-advocate direction.** Yesterday's target was a negative lean (D5, "no strategy type
has a reachable edge"). Today's direction is **positive lean**: each devil's-advocate run attacks
a "this set-up works" conclusion: D7 "the tax set-up works for this user", D2 "unhedged VWCE at
Trading 212 is the right instrument", D6 "the validation ladder (demo paper stage, micro live
test of mechanics and costs, scale-up on historical evidence) is sound". Three devil's-advocate
runs in one day are justified because criterion 2 cannot be met otherwise and all three are
the same direction, so tomorrow's plan should return to a negative-lean target.

**Pillar coverage** (INDEX.md coverage table, window 2026-12-12 to 2026-12-14): Platforms and
fees and Backtesting and data were last covered on 2026-12-12 and must appear by 2026-12-15;
both get a slot today. Each slot is in a different pillar; Infrastructure is the only pillar
without a slot today (last covered 2026-12-13, so it is due by 2026-12-15).

**Not scheduled, and why.** Intraday and swing execution (Q-013): D3 rules intraday out and no
devil's-advocate run challenges that lean today. Q-072 (Xetra close of VWCE versus ACWI): its
value depends on the user choosing the half overlay (U-10 c); deferred until U-10 is answered or
Q-075 supports option (c). Q-064 (eToro): D4 needs no full automation at about one trade a year.
Q-078 (GTAA rotation): P3, only after U-10. Q-057 and Q-068 parts that need a live demo login
cannot be done from the container.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261214T0300_DA-CZ-Tax-Setup-Holds` | CZ regulation and taxes | Q-074, Q-076 / D7 | Can the leading tax set-up (non-business natural person, s. 10 ITA, 3-year and 100 000 CZK exemptions, per-lot records, whole units) fail for this user in 2026 to 2027? | yes (target: D7 "the tax set-up works"; positive lean) |
| 06:00 | `20261214T0600_DA-VWCE-Unhedged-Right-Instrument` | Markets and products | Q-045 / D2, D4 | Is unhedged VWCE (Xetra, EUR, via Trading 212) really the best instrument for this user, or does a cheaper or structurally better all-world UCITS ETF (Amundi Prime All Country World, SPDR ACWI IMI, iShares MSCI ACWI, a CZK-listed option) beat it net of TER, tracking difference, spread and tax? | yes (target: D2 "unhedged VWCE at Trading 212 is the right instrument"; positive lean) |
| 09:00 | `20261214T0900_Partial-Overlay-Robustness-Long-Samples` | Strategies | Q-075 / D1, U-10 | Does the drawdown-matched advantage of a 50/50 partial 10-month SMA overlay over a static equity/cash mix hold on long and independent samples (US from 1926, MSCI World or developed markets from 1970, other base currencies), or is it specific to 2000 to 2009? | no |
| 12:00 | `20261214T1200_DA-Validation-Ladder-Sound` | Backtesting and data | Q-055, Q-016 / D6 | Is the D6 validation ladder sound, or does it miss failure modes (look-ahead and survivorship in index backtests, an unreported trial count, demo fills unlike live, a micro test too short to catch operator failure) that would let a bad bot reach 50 000 CZK? | yes (target: D6 "the validation ladder is sound"; positive lean) |
| 15:00 | `20261214T1500_Trading212-Whole-Units-And-ReadOnly-Key` | Platforms and fees | Q-079, Q-068 / D4, D7, U-12 | From Trading 212's official documentation: are a client's fractions of one ETF held as whole units once they sum to one or more, can AutoInvest or Pies be limited to whole units, and which API key permissions allow read-only access to positions, orders history and CSV exports for per-lot tax records? | no |
| 18:00 | `20261214T1800_Panic-Guard-Reentry-Rule` | Risk management | Q-077 / D1, D6 | Does a pre-committed re-entry rule (after any manual sale the bot schedules re-entry after N months or on the 10-month SMA signal) remove most of the cost of a panic sale at near-zero expected cost, on long data and after Czech tax? | no |

## Slot notes

**03:00 DA CZ tax set-up (D7).** New: D7 has never been challenged; earlier runs (10/0600,
13/0900) built the set-up, this one tries to break it.
- Is there a draft or adopted amendment of s. 4(1)(t)/(u) ITA effective 2026 or 2027 (the 2024
  consolidation package raised the limits; check for later changes and their transition rules)?
- Do proceeds of sales exempt under the 3-year test count toward the 100 000 CZK gross limit;
  is the limit per taxpayer across all brokers and asset types including crypto (s. 4(1)(w))?
- Per-lot identification (FIFO, average or chosen lot) for ETF lots bought monthly: what does the
  Financial Administration accept, and can it break the 3-year exemption?
- Q-076: retry the reported Financial Administration statement on fractional shares
  (financnisprava.gov.cz news, GFŘ, KV KDP minutes), and whether the penize.cz article can be
  opened.
Sources: zakonyprolidi.cz, psp.cz (prints of bills), financnisprava.gov.cz (guidance, KV KDP),
NSS case law, professional tax journals (secondary).

**06:00 DA VWCE unhedged (D2).** New: D2 has never been challenged; run 13/1500 found the
Amundi alternative but did not compare tracking difference, spread, size or availability.
- Compare VWCE with Amundi Prime All Country World, SPDR MSCI ACWI IMI, iShares MSCI ACWI and
  Xtrackers MSCI AC World: TER, tracking difference over 3 to 5 years, fund size, Xetra spread
  (Deutsche Börse XLM or exchange data), replication, securities lending.
- Accumulating versus distributing for a Czech holder (withholding on dividends inside the fund,
  s. 4(1)(t)/(u) consequences, record-keeping).
- Is there a case for a CZK-listed product (Prague Stock Exchange, START segment) or a CZK unit
  class at this account size, and does the unhedged argument (CZK weakens in equity crashes)
  hold on 2022 and other recent episodes?
Sources: official KIDs and factsheets, issuer annual reports, Deutsche Börse liquidity data,
peer-reviewed work on ETF tracking difference and currency hedging for small-currency investors.

**09:00 Partial overlay robustness (Q-075).** New: run 13/0300 compared the options only on
MSCI ACWI in CZK from 1999 (one deep slow bear market, 2000 to 2009). This run tests other samples.
- Use freely available long series (Shiller US data from 1871 or 1926, Kenneth French market
  factor, MSCI World developed from 1970 if obtainable) for the same comparison at matched
  maximum drawdown and matched volatility.
- Rolling 10- and 20-year windows: in what share does the half overlay beat the static mix on
  return at equal drawdown?
- Effect of costs, cash rate and Czech tax on the comparison (reuse 13/0300 assumptions).
- Peer-reviewed evidence on trend-filter versus static allocation (Faber, Hurst-Ooi-Pedersen,
  Levine-Pedersen, critiques).
Sources: Shiller data, Ken French data library, MSCI index pages, peer-reviewed papers.

**12:00 DA validation ladder (D6).** New: D6 never challenged; run 11/0900 designed it.
- Which known backtest pitfalls (look-ahead in month-end signals, index versus investable ETF,
  survivorship, data revisions) could make the historical evidence that D6 relies on misleading?
- Trial register (Q-055): how many variants have the runs implicitly tested, and does the
  deflated Sharpe ratio of the leading option change if counted honestly?
- Can paper trading on the Trading 212 demo reveal what it is meant to (fills, delays), or should
  the ladder skip it?
- Operator-failure detection: is a few months of micro test enough to see a missed-signal rate,
  and what minimum test length or drill would show it?
Sources: Bailey and López de Prado (DSR, PBO), Harvey-Liu, peer-reviewed backtesting pitfalls,
Trading 212 demo documentation, ESMA or FCA guidance on algorithm testing.

**15:00 Trading 212 whole units and read-only key.** New: narrower than 11/1200 and 12/1200;
targets the U-12 tax mitigation and the reconciliation design.
- Help-centre and terms wording on fractional rights, conversion of fractions to whole units,
  and whether the client can choose whole-unit orders in AutoInvest or Pies.
- API documentation: the list of permission scopes, which endpoints need which scope, whether
  history and CSV export endpoints work with a read-only key, rate limits.
- Cost of a manual whole-unit market or limit order versus AutoInvest (FX, spread).
Sources: Trading 212 help centre, terms (Trading 212 Markets Ltd and Trading 212 EU GmbH), public
API documentation.

**18:00 Panic guard (Q-077).** New: follow-up of 13/1200, which found no evidence that timing
rules reduce the investor's own behaviour gap but did not test a re-entry rule.
- Simulate a panic sale at the worst points of major declines with re-entry rules (after 3, 6,
  12 months; on the 10-month SMA turning up) versus staying out for 1 to 3 years, on long data.
- Czech tax effect of a forced sale and re-entry (loss of the 3-year clock, 100 000 CZK limit).
- Evidence on pre-commitment devices for investors (behavioural finance, peer-reviewed).
Sources: Shiller and French data, peer-reviewed behavioural finance (Thaler-Benartzi commitment
devices, investor flows studies), regulator investor-behaviour reports.

## Questions for the user

None new. U-8, U-10, U-11, U-12 and the weekly checkpoint U-13 remain open in `DECISIONS.md`.
If the user chooses option (b) or (c) of U-13, slots 15:00 and 18:00 are the ones to drop.
