# Devil's advocate: what the 20 % stop costs an ETF core in Czech crowns

- Run: 20261220T0600_DA-Stop-Cost-In-CZK
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-181   Decisions: D6, U-25 (D1 only indirectly)
- Research question: Devil's advocate (positive lean): is the claim "an automatic 20 % stop with one restart is too costly on an ETF core" wrong for a CZK investor in MSCI ACWI / VWCE, i.e. does the stop cost at most a few percent of buy and hold's 10-year result in CZK samples?
- Devil's advocate: yes (target: D6 / U-25 proposal "an ETF core carries no automatic stop, only an alert; the 20 % stop with one restart only on active capital", runs 20261219T0300 and 20261219T1500)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. The figure "median 0.999 of buy and hold, never fired since 2010" for MSCI ACWI net in CZK
     (run 20261219T1500, monthly checks, 10-year windows starting 2001 to 2016) is partly an
     artefact of (a) **monthly** checks, which miss intramonth troughs (March 2020, 2022), and
     (b) the **short sample**: about half of its 192 windows start after 2009 and contain no
     bear market that a month-end check in CZK sees.
  2. Part of the effect is structural: the koruna tends to weaken against the USD and EUR in
     global equity crashes (2008, 2020, 2022), which cushions the drawdown of an unhedged world
     ETF in CZK. The literature on currency hedging (USD and EUR as "safe-haven" currencies
     whose value rises when world equities fall) should support that mechanism. But it does not
     hold in a slow bear market with a weakening dollar: in 2000 to 2003 the koruna rose strongly
     against the USD, so in CZK that bear market was deeper than in USD.
  3. Expected numbers: on the longest CZK sample (US equities in CZK, daily, 1993 to 2026, and
     developed markets in CZK, monthly, 1993 to 2026) the stop with one restart (R2-1) fires in
     a clear majority of 10-year windows and keeps a median of about 0.80 to 0.95 of buy and
     hold's 10-year result, with a 10th percentile below 0.75. On MSCI ACWI / World net in CZK
     with **daily** checks from 2001 the median stays high (about 0.90 to 1.00), because the
     2001-start windows are the only ones that contain a deep CZK drawdown.
  4. Verdict expected: the target **survives, weakened**: the stop is cheaper in CZK than the USD
     figures (0.50 to 0.83) suggest, so INDEX.md / DECISIONS.md should quote CZK figures beside
     USD ones, but it is not "a few percent" in every CZK sample, and its worst cases remain
     large. The relative kill (K1) cannot fire on a pure ETF core in any currency (the core is
     the benchmark), so it is reported only as that identity.
- **Why this prior:** reviewed run 20261219T1500 (CZK 0.999 monthly; USD samples 0.50 to 0.83);
  reviewed run 20261216T1800 (ACWI CZK monthly hits a 20 % drawdown in about a third of 5-year
  windows, "monthly data understate"); the known history of USD/CZK (about 38 in 2001, about 15
  in mid-2008, about 22 in early 2009); the safe-haven currency literature (Campbell,
  Serfaty-de Medeiros and Viceira 2010) that a later run should confirm from the source.
- **What would refute or change it:**
  (a) **Target refuted** (stop is cheap for a CZK investor): R2-1 median 10-year ratio ≥ 0.95
  **and** 10th percentile ≥ 0.85 in every CZK sample (ACWI net CZK daily and monthly 2001+,
  World net CZK daily 2001+, US in CZK daily 1993+, developed in CZK monthly 1993+), with both
  daily and month-end checks where daily data exist. Then U-25's wording ("keeps about 50 % to
  83 %") is wrong for this user and the whole-account stop is a cheap option.
  (b) **Target survives intact:** R2-1 median < 0.90 in at least two CZK samples, or < 0.85 in one.
  (c) **Survives, weakened:** anything in between, e.g. medians 0.90 to 0.95, or medians high but
  10th percentiles below 0.85.
  (d) The structural explanation is refuted if, over the same period and same index, the CZK
  version of the index has deeper drawdowns than the USD version in the 2008 and 2020 crashes.
- **Own calculation (PROTOCOL 4.7), pre-registered.** No new rule is tested; the rules are the
  reviewed R2-1 and plain buy and hold, re-used from run 20261219T1500 (`graduated.py`
  `simulate`), plus R0 (absolute 20 % stop, no restart) as context. Logged in `trials.md` as
  descriptive risk-rule rows, not strategy trials.
  - R2-1: stop when equity ≤ 0.80 × running peak (checked at every bar of the data: daily or
    month-end), exit at the next close (daily) or the same month-end (monthly, convention of the
    earlier runs); one restart at the first month-end close with the index above its 10-month
    average of month-end closes, peak reset to equity; a second stop stays flat. Costs 10 bps
    per unit traded, as before. Also a variant with **daily data but month-end-only checks**
    (stop decided only at a month-end close) to isolate the check frequency.
  - Cash while stopped: CZK rate. Primary: the CNB two-week repo rate history (cnb.cz,
    from 8 Dec 1995; before that the first value 11.30 % is back-filled and labelled).
    Sensitivity: the flat 2.44 % a year of the earlier runs.
  - Samples, all in CZK:
    S1 MSCI ACWI net in CZK, **daily**, as computed by MSCI (app2.msci.com, code 892400,
    currency CZK), 2000-12-29 onward; S2 the same at month-end (comparison with run
    20261219T1500); S3 MSCI World net in CZK daily (code 990100) 2000-12-29 onward;
    S4 US total market (Kenneth French daily, Mkt-RF + RF) converted with the CNB daily USD/CZK
    fixing, 1993-01-04 onward (the longest daily CZK history available free); S5 French
    developed markets monthly converted with the CNB month-end USD/CZK fixing, 1993 onward.
    Control: S3 in USD over the same dates, and S4 in USD from 1993, to isolate the currency
    effect (same index, same dates, only the currency changes).
  - Measures: 5- and 10-year windows starting at every month start: median and 10th percentile
    of the R2-1 / buy-and-hold ratio, share of windows ≥ 0.99, share of windows in which the
    stop fires, share where the user is needed (second stop), worst drawdown of buy and hold and
    of R2-1 from the start; the dates of every stop and restart on the full path; drawdowns of
    the CZK and USD versions of each index in 2000–03, 2008–09, 2020 and 2022.
  - Czech tax: full-path FIFO with the 3-year time test (`tools/backtest/cz_tax.py` via the
    `after_tax` routine of run 20261219T1500), 15 %, no 100 000 CZK exemption (U-14), on S1 and
    S4 from their starts and from 2010.
  - `benchmark.py --grid` and `--project` with the R2-1 window medians converted to gross
    returns (7 % × ratio^(1/10), the convention of runs 20261219T0300 / 1500).
  - Hold-out: none needed (no parameter is chosen); the 2010+ part is reported separately.
- **Search plan:** (1) currency and equity crashes: Campbell, Serfaty-de Medeiros and Viceira
  (2010) "Global currency hedging" (Journal of Finance), Ranaldo and Söderlind (2010) safe-haven
  currencies, BIS / CNB papers on koruna behaviour in risk-off episodes; (2) CNB inflation /
  financial-stability reports on CZK depreciation in 2008–09 and March 2020 and appreciation
  2002–08; (3) home-bias and unhedged foreign equity risk for small open economies; (4)
  **opposite answer** searches: "emerging market currency equity correlation investor
  perspective drawdown deeper", "koruna appreciation losses foreign equities Czech investors
  2000s", "currency hedging reduces drawdown non-US investor", and studies arguing that unhedged
  foreign equity is riskier for the domestic investor; (5) stop-loss theory already reviewed
  (Kaminski and Lo) only as context, not re-cited unless re-opened.
