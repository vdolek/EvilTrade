"""Honest deflated Sharpe ratio for the EvilTrade trial register (run 20261219T1200).

Why: runs used four different, undocumented choices of V (the variance of the trials' Sharpe
ratios) and `harness.trial_count()` counts descriptive, not-run and duplicate rows. This module
fixes one reproducible convention (see the run README):

1. Metric: the trial's ACTIVE Sharpe ratio (strategy return minus buy and hold, same currency,
   same months), on the common hold-out (2010-01 onward) whenever a trial has one.
2. Units: annual. Under the null, Var(annual SR estimate) ~ (1 + SR_p^2 / 2) / years for iid
   returns, whatever the return frequency (Lo 2002 as restated by Bailey and Lopez de Prado), so
   trials of different frequency are pooled in annual units and converted back to the
   candidate's period by dividing by its periods per year.
3. V = max(empirical cross-trial variance of annual active SRs, mean null variance 1/years).
   The floor keeps V from falling below pure estimation noise when few trials are pooled.
4. N = effective number of independent trials. Primary: number of strategy families (clusters
   of near-identical variants, an ONC-like grouping done by hand). Sensitivity: the raw count of
   candidate trials, and Bailey-Lopez de Prado eq. (9), N = rho + (1 - rho) M.

Pure standard library plus `harness` (which needs pandas). Evidence type of any output: own (low).
"""
from __future__ import annotations

import csv
import math
import re
import statistics as st
from pathlib import Path

try:  # package import (python -m) or script import
    from .harness import dsr, expected_max_sr, psr
except ImportError:  # pragma: no cover
    from harness import dsr, expected_max_sr, psr  # type: ignore


def null_var_annual(years: float, sr_annual: float = 0.0, ppy: float = 12.0) -> float:
    """Sampling variance of an annualised Sharpe ratio estimate under iid normal returns:
    q * (1 + SR_p^2 / 2) / n = (1 + SR_p^2 / 2) / years."""
    sr_p = sr_annual / math.sqrt(ppy)
    return (1 + sr_p * sr_p / 2) / years


def effective_n(m: int, rho: float) -> float:
    """Bailey and Lopez de Prado (2014), Appendix A.3, eq. (9): N = rho + (1 - rho) M."""
    return rho + (1 - rho) * m


def honest_v_annual(trial_srs_annual: list[float], trial_years: list[float]) -> dict:
    """Empirical and null cross-trial variance of annual SRs; V used = max of the two."""
    v_emp = st.pvariance(trial_srs_annual) if len(trial_srs_annual) > 1 else 0.0
    v_null = st.mean(null_var_annual(y) for y in trial_years)
    return {"v_emp": v_emp, "v_null": v_null, "v_used": max(v_emp, v_null),
            "tau2": max(0.0, v_emp - v_null)}


def honest_dsr(sr_annual: float, T: int, ppy: float, skew: float, kurt: float,
               n_eff: float, v_annual: float) -> dict:
    """DSR of a candidate given its ANNUAL active SR, its number of return periods T, periods
    per year, skew, non-excess kurtosis, the effective N and V in annual units."""
    sr_p = sr_annual / math.sqrt(ppy)
    v_p = v_annual / ppy
    n_int = max(1, int(round(n_eff)))
    sr0_p = expected_max_sr(n_int, v_p)
    return {"sr_p": sr_p, "sr0_annual": sr0_p * math.sqrt(ppy),
            "psr0": psr(sr_p, 0.0, T, skew, kurt),
            "dsr": dsr(sr_p, T, skew, kurt, n_int, v_p)}


def classify_register(trials_md: str | Path) -> dict:
    """Split the rows of trials.md into candidate trials and rows that are not trials
    (harness validation, descriptive measurements, not run, result rows of an already
    registered trial). Returns counts and the list of candidate rule names."""
    text = Path(trials_md).read_text(encoding="utf-8")
    m = re.search(r"Trials before 2026-12-15: \*\*(\d+)\*\*", text)
    base = int(m.group(1)) if m else 0
    rows = [l for l in text.splitlines() if re.match(r"\|\s*20\d\d-\d\d-\d\d\s*\|", l)]
    out = {"pre_2026_12_15": base, "candidate": [], "validation": [], "descriptive": [],
           "not_run": [], "result_of_registered": []}
    for l in rows:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        rule, verdict = cells[2], cells[-1].lower()
        if "harness validation" in verdict:
            out["validation"].append(rule)
        elif "descriptive" in verdict and "not a strategy trial" in verdict:
            out["descriptive"].append(rule)
        elif "not run" in verdict:
            out["not_run"].append(rule)
            # "X (registered above) not run": the registration row was no trial either
            if "(registered above)" in rule and out["candidate"]:
                out["not_run"].append(out["candidate"].pop())
        elif "(registered above), result" in rule:
            out["result_of_registered"].append(rule)
        else:
            out["candidate"].append(rule)
    out["n_candidate_total"] = base + len(out["candidate"])
    return out


def load_trials_csv(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if not r["trial"].startswith("#")]
