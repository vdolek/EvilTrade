# Devil's advocate: does a long-only European small and mid cap momentum book beat VWCE?

- Run: 20261219T0600_DA-Small-Cap-Momentum-Beats-BH
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-170, Q-171   Decisions: D1, D3, D5
- Research question: Does a long-only book of 20 to 40 European small and mid cap momentum names,
  rebalanced monthly or quarterly at IBKR, beat VWCE buy and hold in return at 250 000 to
  1 000 000 CZK after **measured** quoted spreads, commissions, FX and Czech tax (no 100 000 CZK
  exemption)?
- Devil's advocate: yes (target: D1 "no active bot beats buy and hold for this user", the
  negative lean; my job is to make the momentum book win if any credible evidence allows it)

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The target (D1) **survives**: in the base case the momentum
book does not beat VWCE after measured costs and yearly Czech tax at any standard account size.
Expected numbers: measured round-trip trading cost (full quoted spread plus commission and
exchange fees) for EUR 3 000 to 30 000 orders of about 0.3 % to 0.8 % for index small and mid
caps (SDAX, MDAX, CAC Mid & Small, FTSE 250 class names) and above 1 % for non-index small caps;
a 20 to 40 name book with a hold or buffer rule turning over about 150 % to 300 % one way a year;
total implementation drag (cost plus tax relative to a 3-year-exempt VWCE) about 2.5 to 4 points
a year; break-even gross return about 9 % to 11 % against 7 % for VWCE; base-case gross return
of the book about 8 % to 9 % (the paper excess of run 20261218T1800 with haircuts for
publication decay, crash risk and tracking a 30-name sample). Expected verdict: target survives,
perhaps "weakened" if measured spreads in mid caps prove much smaller than the 0.25 % half-spread
assumed yesterday.

**Why this prior.** (1) Run 20261218T1800 (reviewed): paper hold-out +3.73 points a year
(t = 1.77), 2017 to 2026 +1.87 (t = 0.66), DSR 0.36, break-even 9.6 % to 11.1 % gross with an
assumed 0.25 % half-spread. (2) Novy-Marx and Velikov (2016) and Frazzini, Israel and Moskowitz
(2012), cited there: momentum costs eat about half its gross long-short spread; impact is higher
in small caps. (3) Run 20261215T0600 (reviewed): the only live momentum product above the index
(a momentum factor ETF) has t = 0.57. (4) Momentum crashes (Daniel and Moskowitz) make the left
tail worse than the index's, which matters under the user's 20 % stop.

**What would refute or change it.** The target **falls** (D1 flips to "a candidate exists") only
if the **base case** beats VWCE at the recommended account size: base gross return above the
break-even computed with measured costs, at 3 and 10 years in `benchmark.py --project`, and the
evidence for the base return includes post-publication or out-of-sample results for European (or
international) small-cap momentum net of costs from a source other than this project's own
test. "Survives, weakened" if only the optimistic case wins or if measured costs cut the
break-even below about 9 %. Specific evidence that would move me: (a) exchange or regulator
statistics showing round-trip costs for EUR 10 000 orders in European small and mid caps below
about 0.3 %; (b) peer-reviewed evidence that a long-only, low-turnover (buffered, quarterly)
momentum portfolio keeps most of the premium with turnover below about 100 % a year; (c) a live
European (small-cap) momentum UCITS ETF that beat MSCI World / FTSE All-World after fees over 5
to 10 years.

**Own calculation, fixed now (PROTOCOL 4.7).**
- Costs: a cost table per size band (large, mid, small) from measured sources, then
  `tools/benchmark.py --grid` and `--project` with `--active-small-sales-exemption 0`, accounts
  250 000 / 500 000 / 1 000 000 CZK, round trips per year from the turnover evidence (not tuned),
  `--fee-pct` and `--fee-fixed` from the IBKR Ireland price list, `--trade-fx-pct` 0 (EUR account
  balance; one conversion as deposit cost), stamp duty for UK names where relevant.
- Secondary own trial (descriptive, logged in `trials.md` before running): from Ken French's
  `Europe_25_Portfolios_ME_Prior_12_2` (if available), the **winner quintile in size quintiles 2
  and 3** (more liquid small and mid caps than the bottom size group), equal mix, value-weighted,
  monthly reformation, gross, against the Developed market (VWCE proxy). Same split as run
  20261218T1800: in-sample 1990-11 to 2009-12, hold-out 2010-01 to the latest month. No tuning.
  Purpose: check whether the paper excess survives in the more tradable size band where measured
  costs are lower. If the file is unavailable, the trial is not run and logged as such.
- Success criterion: as in "What would refute or change it".

**Search plan.**
- Costs (Q-171): Deutsche Börse Xetra Liquidity Measure (XLM) for shares (SDAX, MDAX, other
  Prime/General Standard names); Euronext market quality or spread statistics; LSE / FTSE 250 and
  AIM spread statistics; ESMA market-quality or MiFID II transparency statistics; academic papers
  measuring European small-cap bid-ask spreads (e.g. effective spreads by size decile).
- IBKR Ireland commission page for Germany, France, Netherlands, Italy, UK, Nordics (official).
- Momentum evidence: Rouwenhorst (1998, JF) international momentum; Asness, Moskowitz and Pedersen
  (2013, JF) value and momentum everywhere; Fama and French (2012); Jacobs and Müller (2020);
  Daniel and Moskowitz (2016, JFE) momentum crashes; Novy-Marx and Velikov (2016) buy/hold spread;
  Frazzini, Israel and Moskowitz (2018) "Trading costs"; work on momentum turnover reduction
  (holding-period, banding); long-only momentum and small caps (Israel and Moskowitz 2013 "The
  role of shorting, firm size and time on market anomalies").
- Live record: iShares Edge MSCI Europe Momentum Factor UCITS ETF and any European small-cap
  momentum UCITS product; MSCI Europe Momentum index factsheet versus MSCI Europe / World.
- **Opposite answer (for the target, i.e. evidence that the book wins):** "European momentum
  small caps net of transaction costs profitable", "momentum long-only after trading costs
  Europe", "low turnover momentum strategy retains premium". **Against the book:** "momentum
  crash Europe 2009", "momentum decline after publication Europe", "small cap momentum trading
  costs exceed returns".
