"""Futures account cash model for EvilTrade (Q-128, approved by the user as U-21 on 2026-12-17).

Python standard library only, so that `tools/benchmark.py` can import it as well as the harness.
Design and sources: runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md; inputs from
runs 20261216T1800 and 20261217T1200 (both reviewed).

A futures account earns, per year and as a share of its equity,

    gross = exposure x (index total return - financing rate - financing spread) + cash yield

because a future's price already deducts the financing of the position (cost of carry: the
holder of a future "receives interest on its equivalent cash position", Montreal Exchange,
"Guide to the SXF roll", p. 2). The index return is a total return (dividends included), the
financing rate is the overnight rate (EUR: ESTR), and the spread is any extra financing priced
into the future (Q-149, run 20261218T1200). The cash yield is what the broker really pays:

- "flat":  every unit of equity earns the overnight rate (the old, optimistic assumption);
- "ibkr":  all cash stays at IBKR Ireland. Margin cash sits in the commodities segment and earns
           nothing; the rest earns IBKR's rate (benchmark - 0.5 %) only above the first
           EUR 10 000, scaled by NAV / USD 100 000 below that NAV;
- "split": IBKR keeps the initial margin plus a buffer (share of notional); the rest is held in
           an EUR overnight-rate ETF (ESTR + 0.085 % index, 0.10 % TER, run 20261217T1200) with
           a small yearly cost for refills.

IBKR's rule (interactivebrokers.ie "Interest Rates", read 2026-12-18): EUR "0 <= 10,000 0%",
"> 10,000 2.058% (BM - 0.5% )"; accounts below USD 100 000 NAV "receive interest at rates
proportional to the size of the account"; "No interest will be paid on excess funds in the
commodities segment". Negative-rate periods are not modelled specially (the rate is not floored;
how IBKR treated negative EUR rates was not checked).
"""
from __future__ import annotations

from dataclasses import dataclass, field

# Dated defaults (2026-12-18). A run restates the ones it uses and overrides what it verified.
ESTR = 0.02443            # ECB ESTR 16 Dec 2026 (data-api.ecb.europa.eu, EST.B.EU000A2X2A25.WT)
IBKR_EUR_BM = 0.02558     # IBKR EUR benchmark: 2.058 % paid = BM - 0.5 % (18 Dec 2026)
EURCZK = 24.495           # ECB reference rate 17 Dec 2026
EURUSD = 1.0711           # ECB reference rate 17 Dec 2026
FSXE_POINTS = 6008.30     # EURO STOXX 50 close 15 Dec 2026 (run 20261216T1800); EUR 1 a point
FSXE_INITIAL_MARGIN = 579.146  # EUR per contract, IBKR overnight initial (run 20261217T1200)


@dataclass
class IBKRInterest:
    """Credit interest of IBKR Ireland on uninvested cash in the securities segment."""
    spread_below_bm: float = 0.005     # "BM - 0.5%" for EUR
    threshold: float = 10_000.0        # no interest on the first EUR 10 000 of each currency
    full_rate_nav_usd: float = 100_000.0

    def yearly_amount(self, cash_securities_eur: float, nav_eur: float, bm: float,
                      usd_per_eur: float = EURUSD) -> float:
        """Interest in EUR per year on `cash_securities_eur` for an account with NAV `nav_eur`."""
        if nav_eur <= 0:
            return 0.0
        frac = min(1.0, nav_eur * usd_per_eur / self.full_rate_nav_usd)
        return max(cash_securities_eur - self.threshold, 0.0) * (bm - self.spread_below_bm) * frac


@dataclass
class FuturesCashModel:
    """Cash yield of a futures account (share of equity per year). Amounts in the account
    currency are converted to EUR with `account_per_eur` (CZK per EUR for a CZK-measured account;
    1.0 if the account is measured in EUR)."""
    mode: str = "split"                    # "flat", "ibkr" or "split"
    account_per_eur: float = EURCZK
    usd_per_eur: float = EURUSD
    margin_rate: float = FSXE_INITIAL_MARGIN / FSXE_POINTS  # initial margin / notional (FSXE 9.6 %)
    buffer: float = 0.10                   # extra cash at IBKR, share of notional (run 20261217T1200: 10 % to 20 %)
    bm_over_rf: float = IBKR_EUR_BM - ESTR  # IBKR benchmark minus ESTR (0.115 points on 18 Dec 2026)
    etf_over_rf: float = 0.00085 - 0.0010  # ESTR + 0.085 % index minus 0.10 % TER
    etf_fixed_cost_eur: float = 5.0        # 4 refills a year at the EUR 1.25 IBKR minimum (run 20261217T1200)
    etf_pct_cost: float = 0.00002          # half spread on refills of about 10 % of the ETF, 4 a year
    interest: IBKRInterest = field(default_factory=IBKRInterest)

    def __post_init__(self):
        if self.mode not in ("flat", "ibkr", "split"):
            raise ValueError("mode must be 'flat', 'ibkr' or 'split'")

    def components(self, equity: float, exposure: float, rf: float) -> dict:
        """Yearly cash income split by source, in the account currency, for `equity` with gross
        futures notional `exposure` x equity and overnight rate `rf` (per year)."""
        out = {"ibkr_interest": 0.0, "etf_yield": 0.0, "etf_costs": 0.0,
               "cash_at_ibkr": 0.0, "etf_holding": 0.0, "margin": 0.0}
        if equity <= 0:
            return out
        if self.mode == "flat":
            out["ibkr_interest"] = equity * rf
            out["cash_at_ibkr"] = equity
            return out
        eq_eur = equity / self.account_per_eur
        notional = abs(exposure) * eq_eur
        im = min(self.margin_rate * notional, eq_eur)
        bm = rf + self.bm_over_rf
        if self.mode == "ibkr":
            cash = eq_eur
            etf = 0.0
        else:
            cash = min(eq_eur, im + self.buffer * notional)
            etf = eq_eur - cash
        interest = self.interest.yearly_amount(cash - im, eq_eur, bm, self.usd_per_eur)
        etf_yield = etf * (rf + self.etf_over_rf)
        etf_cost = (self.etf_fixed_cost_eur + self.etf_pct_cost * etf) if etf > 0 else 0.0
        k = self.account_per_eur
        out.update(ibkr_interest=interest * k, etf_yield=etf_yield * k, etf_costs=etf_cost * k,
                   cash_at_ibkr=cash * k, etf_holding=etf * k, margin=im * k)
        return out

    def yearly_yield(self, equity: float, exposure: float, rf: float) -> float:
        """Net cash yield per year as a share of equity."""
        if equity <= 0:
            return 0.0
        c = self.components(equity, exposure, rf)
        return (c["ibkr_interest"] + c["etf_yield"] - c["etf_costs"]) / equity

    def bar_yield(self, equity: float, exposure: float, rf_bar: float, periods_per_year: float) -> float:
        """Cash yield for one bar (share of equity), from the per-bar overnight rate."""
        return self.yearly_yield(equity, exposure, rf_bar * periods_per_year) / periods_per_year


def whole_contract_exposure(account: float, target: float, contract_value: float) -> float:
    """Exposure after rounding to whole contracts toward zero (never above `target`)."""
    if account <= 0 or contract_value <= 0:
        return 0.0
    n = int(target * account / contract_value)
    return n * contract_value / account


def futures_gross_return(account: float, index_return: float, exposure: float, rf: float,
                         cash: FuturesCashModel, financing_spread: float = 0.0,
                         overlay_excess: float = 0.0) -> float:
    """Gross yearly return (share of equity, before trading costs and tax) of a futures account:
    exposure x (index total return - rf - financing spread) + overlay excess + cash yield.
    `overlay_excess` is any extra return already expressed as a share of equity (for example a
    trend overlay's excess over financing)."""
    return (exposure * (index_return - rf - financing_spread) + overlay_excess
            + cash.yearly_yield(account, exposure, rf))
