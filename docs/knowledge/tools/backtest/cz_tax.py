"""Czech income tax of a natural person (non-business, ITA s. 10) for a split account (Q-148):
an ETF leg held as securities with the 3-year time test, and a futures leg taxed every year.

Python standard library only. Kept outside `tools/benchmark.py` on purpose: the user approved a
structure change of benchmark.py only for the futures cash model (U-21), not for the tax model.
Design and sources: runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md.

Rules implemented (Income Tax Act No. 586/1992 Coll., version 157, 1 Aug to 31 Dec 2026):
- s. 4(1)(u): income from selling a security is exempt if the time between acquisition and sale
  exceeds 3 years. Exempt lots are left out of the base entirely (their gains and losses).
- s. 10(1)(b) separates "2. cenneho papiru" (securities: shares, ETFs, also a money-market ETF)
  from "3. jine veci"; futures are taken as point 3 (reviewed run 20261215T1800, medium).
- s. 10(4): if expenses of one kind exceed its income, "k rozdilu se neprihlizi": a net loss of a
  kind in a year is ignored; no carry-forward, no offset across kinds.
- s. 16(1): 15 % up to 36 times the average wage, 23 % above; `rate` is one flat rate (the
  user's other income decides the band; give 0.23 for a sensitivity case).
- The 100 000 CZK gross-proceeds exemption is NOT applied (user answer U-14: he sells other
  securities, do not count on it).
- Futures income is taken in the year of the mark-to-market result (a futures position rolls
  within the year, so realised and mark-to-market results differ only for positions open over
  31 December; when a non-business person's futures income arises is open, run 20261215T1800).
- Broker interest (IBKR credit interest) is taken as s. 8 capital income at the same rate and
  without any offset (own reading, low).
FIFO per instrument (one consistent method; the Financial Administration accepts FIFO or average
cost only as a consistent choice, not verified in this run).
"""
from __future__ import annotations

import datetime as dt
from collections import defaultdict, deque
from dataclasses import dataclass, field

TIME_TEST_YEARS = 3


def _add_years(d: dt.date, years: int) -> dt.date:
    try:
        return d.replace(year=d.year + years)
    except ValueError:            # 29 February
        return d.replace(year=d.year + years, day=28)


def exempt_by_time_test(acquired: dt.date, sold: dt.date, years: int = TIME_TEST_YEARS) -> bool:
    """s. 4(1)(u): exempt if the time between acquisition and sale exceeds `years` years."""
    return sold > _add_years(acquired, years)


@dataclass
class Lot:
    date: dt.date
    qty: float
    unit_cost: float  # purchase price per unit including buying costs, CZK


@dataclass
class Realised:
    sold: dt.date
    acquired: dt.date
    qty: float
    gain: float       # proceeds minus cost, CZK
    exempt: bool


@dataclass
class LotBook:
    """FIFO lots of securities per instrument."""
    lots: dict = field(default_factory=lambda: defaultdict(deque))
    realised: list = field(default_factory=list)

    def buy(self, instrument: str, date: dt.date, qty: float, price: float, cost: float = 0.0):
        if qty <= 0:
            raise ValueError("qty must be positive")
        self.lots[instrument].append(Lot(date, qty, price + cost / qty))

    def sell(self, instrument: str, date: dt.date, qty: float, price: float, cost: float = 0.0):
        """Sell `qty` FIFO; returns the realised pieces (each with its own exemption)."""
        q = self.lots[instrument]
        if qty > sum(l.qty for l in q) + 1e-9:
            raise ValueError("selling more than held")
        out, left = [], qty
        unit_net = price - cost / qty
        while left > 1e-12:
            lot = q[0]
            take = min(left, lot.qty)
            out.append(Realised(date, lot.date, take, take * (unit_net - lot.unit_cost),
                                exempt_by_time_test(lot.date, date)))
            lot.qty -= take
            left -= take
            if lot.qty <= 1e-12:
                q.popleft()
        self.realised.extend(out)
        return out

    def taxable_securities_by_year(self) -> dict:
        """Net taxable securities result per calendar year (exempt pieces left out; a net loss
        is kept here as a negative number and floored only in yearly_tax)."""
        res = defaultdict(float)
        for r in self.realised:
            if not r.exempt:
                res[r.sold.year] += r.gain
        return dict(res)


def yearly_tax(securities: dict, other: dict, interest: dict | None = None,
               rate: float = 0.15) -> dict:
    """Tax per year: rate x (max(securities net, 0) + max(other net, 0) + max(interest, 0)).
    Each argument maps year -> net result in CZK. Kinds never offset each other (s. 10(4))."""
    interest = interest or {}
    years = sorted(set(securities) | set(other) | set(interest))
    return {y: rate * (max(securities.get(y, 0.0), 0.0) + max(other.get(y, 0.0), 0.0)
                       + max(interest.get(y, 0.0), 0.0)) for y in years}


def split_account_projection(initial: float, years: int, index_return: float, etf_weight: float,
                             futures_exposure: float, rf: float, cash_yield: float,
                             overlay_excess: float = 0.0, financing_spread: float = 0.0,
                             ter: float = 0.0014, etf_half_spread: float = 0.0001,
                             futures_cost: float = 0.0, fx_pct: float = 0.0015,
                             rate: float = 0.15, interest_share: float = 1.0,
                             futures_returns: list | None = None,
                             index_returns: list | None = None) -> dict:
    """Deterministic yearly projection of a split account, comparable with
    benchmark.buy_and_hold():

    - ETF leg: `etf_weight` of the account bought once (FX and half spread), grows at
      index_return x (1 - TER), never sold before the horizon, sold at the end: exempt if the
      horizon exceeds 3 years (here: years > 3; at exactly 3 years the sale date decides, taken
      as exempt for years >= 3 to match benchmark.py's convention), else taxable as securities.
    - Futures leg on the rest of the account: futures_exposure (share of the account at the
      start of each year) earns index_return - rf - financing_spread, plus `overlay_excess`
      (share of the account), minus `futures_cost` (share of the account per year), plus
      `cash_yield` on the futures part (share of the futures part per year, from
      FuturesCashModel.yearly_yield). The futures result is taxed every year as "other" income
      (a loss ignored); the share `interest_share` of the cash yield is taxed as interest.
    - No rebalancing between the legs (a rebalance would sell ETF lots inside 3 years).
    `futures_returns` / `index_returns`: optional per-year lists overriding the constants
    (index_returns drive both legs; futures_returns replaces the futures part's whole result).
    """
    cash_in = initial * (1 - fx_pct)
    etf_buy = cash_in * etf_weight
    etf_cost_basis = initial * etf_weight   # CZK paid, FX and spread as acquisition costs (as benchmark.py)
    etf_value = etf_buy * (1 - etf_half_spread)
    fut = cash_in - etf_buy
    tax_total = 0.0
    idx = index_returns or [index_return] * years
    for y in range(years):
        r = idx[y]
        etf_value *= (1 + r) * (1 - ter)
        if fut > 0:
            if futures_returns is not None:
                res = futures_returns[y] * fut
                interest = 0.0
            else:
                # exposure and overlay are shares of the whole account, carried by the futures part
                acct = etf_value / ((1 + r) * (1 - ter)) + fut  # account at the start of the year
                res = (futures_exposure * acct * (r - rf - financing_spread)
                       + overlay_excess * acct - futures_cost * acct)
                interest = cash_yield * fut
            fut_tax = rate * max(res, 0.0) + rate * max(interest * interest_share, 0.0)
            fut += res + interest - fut_tax
            tax_total += fut_tax
            if fut <= 0:
                fut = 0.0
    proceeds = etf_value * (1 - etf_half_spread)
    etf_gain = proceeds - etf_cost_basis
    etf_tax = 0.0 if years >= TIME_TEST_YEARS else rate * max(etf_gain, 0.0)
    final = (proceeds - etf_tax + fut) * (1 - fx_pct)
    return {"final": final, "tax": tax_total + etf_tax, "etf_tax": etf_tax,
            "etf_final": proceeds - etf_tax, "futures_final": fut}
