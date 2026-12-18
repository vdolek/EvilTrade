"""Minimal backtest harness for EvilTrade research runs (PROTOCOL 4.7).

Design and evidence: runs/20261216T1200_Backtest-Harness-Design/README.md.
Python 3, pandas and numpy only. Evidence type of any result produced with it: `own` (low).

What it does by construction
- No look-ahead: the signal function only ever receives bars up to and including the decision
  bar t, and the position it returns is executed at the open of bar t+1 (default), at the
  close of bar t+1, or, only when explicitly allowed, at the close of bar t (closing auction or
  month-end rebalancing whose signal is known before that close).
- Costs on every change of position: percentage fee, half spread, slippage and FX per side,
  a fixed fee per order with a minimum, and a fee per contract for futures, all from a Venue.
- Whole contracts: with `lot_value` the position is rounded to whole contracts and never above
  the leverage cap (granularity matters at 250 000 CZK, run 20261216T0300).
- Risk limits of PROTOCOL 4.6: leverage cap (default 1x) and a drawdown stop from the peak
  (default 20 %) after which the strategy stays flat, unless a pre-registered restart rule is
  given (`restart`, `max_restarts`; the user's rule U-23 is `sma_monthend_restart(10)` with
  `max_restarts=1`: one automatic restart, a second stop waits for the user, i.e. stays flat).
- Futures accounts (Q-128, U-21): with `funded=False`, `price_is_total_return=True` charges the
  position the overnight rate plus `financing_spread` (the future's cost of carry), and
  `cash_model` (futures_account.FuturesCashModel) replaces the flat cash rate with the cash
  yield IBKR Ireland actually pays (or the margin-plus-ETF split).
- Czech tax: 15 % of a positive net result per calendar year, no loss carry-forward
  (ITA s. 10; derivatives and active trading, user answer U-14). Mark-to-market at year end
  is used as the taxable amount (exact for futures that roll within the year; for securities it
  ignores the 3-year time test, which only matters for holds over 3 years).
- Statistics: CAGR, volatility, Sharpe, max drawdown, turnover, round trips, cost drag, PSR,
  DSR with the trial count from docs/knowledge/trials.md, minimum track record length.
- Walk-forward splits and a pre-registered hold-out; a paper-to-live haircut.

What it does not do (yet): intrabar fills, limit orders, order-book depth, borrow and
financing of short ETF positions, futures roll construction (feed it back-adjusted
continuous series and state the roll rule), dividends unless the price series is total-return.
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass, field, asdict
from pathlib import Path
from statistics import NormalDist
from typing import Callable, Iterator

import numpy as np
import pandas as pd

N = NormalDist()
EULER_GAMMA = 0.5772156649015329


# --------------------------------------------------------------------------------------------
# Venues and costs
# --------------------------------------------------------------------------------------------
@dataclass
class Venue:
    """Cost model of one venue and instrument. All percentages are shares (0.0002 = 2 bps)
    of the traded value, per side (one buy or one sell)."""
    name: str
    fee_pct: float = 0.0
    fee_fixed: float = 0.0          # per order, account currency
    fee_min: float = 0.0            # minimum fee per order, account currency
    fee_per_contract: float = 0.0   # futures: per contract per side, account currency
    half_spread_pct: float = 0.0
    slippage_pct: float = 0.0       # extra adverse move per side beyond the half spread
    fx_pct: float = 0.0             # FX conversion per side if every trade converts
    source: str = ""                # where the values come from, with date

    def side_cost(self, traded_value: float, contracts: float = 0.0) -> float:
        if traded_value <= 0:
            return 0.0
        fee = max(self.fee_fixed + self.fee_pct * traded_value + self.fee_per_contract * contracts,
                  self.fee_min)
        return fee + traded_value * (self.half_spread_pct + self.slippage_pct + self.fx_pct)


# Values in CZK-equivalent terms are not hard-coded; percentages and per-contract fees in the
# instrument currency are. A run must restate and, if needed, override them.
VENUES = {
    # IBKR Ireland, Micro-EURO STOXX 50 (FSXE): EUR 0.40 fixed per contract and side, spread one
    # tick EUR 0.50 (half = 0.25 per contract). Run 20261216T0300 (unreviewed when written):
    # 2.16 bps per round trip at SX5E 6008.30. Use with lot_value = contract value.
    "ibkr_micro_fsxe_eur": Venue("IBKR Ireland FSXE (EUR)", fee_per_contract=0.40,
                                 half_spread_pct=0.25 / 6008.30,
                                 source="run 20261216T0300 Key findings 11, 12, 14; 2026-12-16"),
    # Trading 212, VWCE in EUR, orders entered by hand: no commission, Xetra half spread about
    # 0.01 % (benchmark) to 0.02 % (strategy default of BENCHMARK.md, run 20261211T1500).
    "t212_etf_eur": Venue("Trading 212 ETF (EUR)", half_spread_pct=0.0002,
                          source="BENCHMARK.md defaults, run 20261211T1500; 2026-12-11"),
    # IBKR Ireland ETF, tiered: 0.05 % with a minimum of EUR 1.25 per order (run 20261215T1500).
    # fee_min is in account currency: pass the EUR value if the account is in EUR.
    "ibkr_etf_eur": Venue("IBKR Ireland ETF (EUR)", fee_pct=0.0005, fee_min=1.25,
                          half_spread_pct=0.0002,
                          source="run 20261215T1500 (minimum EUR 1.25), BENCHMARK.md spread"),
    # Spot crypto taker at 0.4 % a side (lower end of run 20261215T1500's 0.4 to 0.8 %).
    "crypto_spot_taker": Venue("Spot crypto, taker", fee_pct=0.004, half_spread_pct=0.0005,
                               source="run 20261215T1500 (0.4 % to 0.8 % a side); spread assumed"),
    # No costs: only for tests and for showing the cost drag separately. Never a result.
    "zero": Venue("zero cost (tests only)"),
}


# --------------------------------------------------------------------------------------------
# Engine
# --------------------------------------------------------------------------------------------
FILL_RULES = ("next_open", "next_close", "same_close")


@dataclass
class BacktestConfig:
    venue: Venue
    initial: float = 500_000.0
    fill: str = "next_open"
    allow_same_bar_close: bool = False  # required for fill="same_close"
    funded: bool = True       # True: cash instrument (unused cash earns cash rate);
                              # False: futures (whole equity earns cash rate, P&L = w * return)
    leverage_cap: float = 1.0  # PROTOCOL 4.6
    allow_short: bool = False
    lot_value: float | None = None  # value of one contract in account currency (whole lots)
    dd_stop: float | None = 0.20     # PROTOCOL 4.6; None = off
    tax_rate: float = 0.15
    tax: bool = True
    periods_per_year: float | None = None  # inferred from the index if None
    initial_weight: float = 0.0     # position already held at the first bar (no cost); 0 = start flat
    # Restart after the drawdown stop (Q-146). `restart(history) -> bool` is checked at every
    # decision while stopped; True resumes the signal with the peak reset to current equity.
    restart: Callable[[pd.DataFrame], bool] | None = None
    max_restarts: int | None = 0    # automatic restarts allowed; None = unlimited; U-23: 1
    # Futures account (Q-128). Only used with funded=False.
    price_is_total_return: bool = False  # True: P&L = w x (return - cash rate - financing_spread)
    financing_spread: float = 0.0   # per year, on the futures notional (Q-149)
    cash_model: object | None = None  # futures_account.FuturesCashModel; None = flat cash_rate


@dataclass
class BacktestResult:
    equity: pd.Series
    weights: pd.Series         # position in force during each bar (after execution)
    costs: pd.Series           # money paid per bar for trading
    taxes: pd.Series           # tax paid per bar (at year ends)
    trades: int
    stopped_at: object | None      # first stop
    config: BacktestConfig
    stats: dict = field(default_factory=dict)
    stops: list = field(default_factory=list)      # dates of every stop
    restarts: list = field(default_factory=list)   # dates of every restart decision


def _infer_ppy(index: pd.DatetimeIndex) -> float:
    if len(index) < 3:
        return 252.0
    days = (index[-1] - index[0]).days / (len(index) - 1)
    if days > 25:
        return 12.0
    if days > 5:
        return 52.0
    return 252.0


def run_backtest(prices: pd.DataFrame, signal: Callable[[pd.DataFrame], float],
                 cfg: BacktestConfig, cash_rate: pd.Series | None = None) -> BacktestResult:
    """Event loop over bars. `prices` has a DatetimeIndex and a `close` column (`open` needed
    for fill="next_open"). `signal(history)` gets prices.iloc[:t+1] and returns the target
    weight (share of equity, signed). `cash_rate` is the per-bar simple return of cash, aligned
    to the bar in which it is earned."""
    if cfg.fill not in FILL_RULES:
        raise ValueError(f"fill must be one of {FILL_RULES}")
    if cfg.fill == "same_close" and not cfg.allow_same_bar_close:
        raise ValueError("fill='same_close' trades at the close the signal has just seen; set "
                         "allow_same_bar_close=True only if the signal is known before that close "
                         "(closing auction with an earlier cut-off, month-end rule) and say so")
    if cfg.fill == "next_open" and "open" not in prices:
        raise ValueError("fill='next_open' needs an open column")
    prices = prices.sort_index()
    if prices.index.has_duplicates:
        raise ValueError("duplicate timestamps")
    if prices["close"].isna().any() or (prices["close"] <= 0).any():
        raise ValueError("missing or non-positive closes: clean the data first")
    n = len(prices)
    close = prices["close"].to_numpy(float)
    opn = prices["open"].to_numpy(float) if "open" in prices else close
    rf = np.zeros(n) if cash_rate is None else cash_rate.reindex(prices.index).fillna(0).to_numpy(float)

    equity = np.empty(n)
    w_hist = np.zeros(n)
    cost_hist = np.zeros(n)
    tax_hist = np.zeros(n)
    eq = cfg.initial
    equity[0] = eq
    w = 0.0            # weight currently held
    pending = None     # target decided at an earlier bar, waiting for its fill
    peak = eq
    stopped_at = None
    stopped = False
    stops, restarts = [], []
    trades = 0
    ppy = cfg.periods_per_year or _infer_ppy(prices.index)
    year_start_eq = eq
    years = prices.index.year

    def target_to_weight(target: float, eq_now: float) -> float:
        t = float(target)
        if not cfg.allow_short:
            t = max(t, 0.0)
        t = max(-cfg.leverage_cap, min(cfg.leverage_cap, t))
        if cfg.lot_value:
            lots = math.trunc(t * eq_now / cfg.lot_value)  # toward zero: never above the cap
            t = lots * cfg.lot_value / eq_now
        return t

    def execute(new_w: float, price_eq: float) -> float:
        nonlocal trades
        dv = abs(new_w - w) * price_eq
        if dv <= 1e-9:
            return 0.0
        trades += 1
        contracts = dv / cfg.lot_value if cfg.lot_value else 0.0
        return cfg.venue.side_cost(dv, contracts)

    if cfg.initial_weight:
        w = target_to_weight(cfg.initial_weight, eq)
        w_hist[0] = w

    for t in range(n):
        if t > 0:
            # 1) return of bar t on the position held, with any fill inside this bar
            if cfg.funded:
                gross_cash = rf[t] * (1.0 - abs(w))
                carry = 0.0
            else:
                gross_cash = (cfg.cash_model.bar_yield(eq, abs(w), rf[t], ppy)
                              if cfg.cash_model is not None else rf[t])
                carry = (rf[t] + cfg.financing_spread / ppy) if cfg.price_is_total_return else 0.0
            if cfg.fill == "next_open" and pending is not None:
                gap = opn[t] / close[t - 1] - 1.0
                eq_open = eq * (1.0 + w * (gap - carry) + gross_cash)
                new_w = target_to_weight(pending, eq_open)
                c = execute(new_w, eq_open)
                eq_open -= c
                cost_hist[t] = c
                w = new_w
                pending = None
                eq = eq_open * (1.0 + w * (close[t] / opn[t] - 1.0))
            else:
                eq = eq * (1.0 + w * (close[t] / close[t - 1] - 1.0 - carry) + gross_cash)
                if cfg.fill == "next_close" and pending is not None:
                    new_w = target_to_weight(pending, eq)
                    c = execute(new_w, eq)
                    eq -= c
                    cost_hist[t] = c
                    w = new_w
                    pending = None
            # 2) Czech tax at the end of each calendar year (last bar of the year)
            if cfg.tax and (t == n - 1 or years[t + 1] != years[t]):
                gain = eq - year_start_eq
                if gain > 0:
                    tx = cfg.tax_rate * gain
                    eq -= tx
                    tax_hist[t] = tx
                year_start_eq = eq
        # 3) drawdown stop: flatten at the next fill; stay flat unless a restart rule fires
        peak = max(peak, eq)
        if cfg.dd_stop is not None and not stopped and eq <= peak * (1 - cfg.dd_stop):
            stopped = True
            stops.append(prices.index[t])
            if stopped_at is None:
                stopped_at = prices.index[t]
        # 4) decision at the close of bar t, using bars 0..t only
        if t < n - 1:
            hist = prices.iloc[: t + 1]
            if (stopped and stops[-1] != prices.index[t] and cfg.restart is not None
                    and (cfg.max_restarts is None or len(restarts) < cfg.max_restarts)
                    and cfg.restart(hist)):
                stopped = False
                restarts.append(prices.index[t])
                peak = eq   # fresh 20 % budget from the restart (run 20261217T0300)
            target = 0.0 if stopped else signal(hist)
            if cfg.fill == "same_close":
                new_w = target_to_weight(target, eq)
                c = execute(new_w, eq)
                eq -= c
                cost_hist[t] += c
                w = new_w
            else:
                pending = target
        equity[t] = eq
        w_hist[t] = w

    idx = prices.index
    res = BacktestResult(pd.Series(equity, idx), pd.Series(w_hist, idx), pd.Series(cost_hist, idx),
                         pd.Series(tax_hist, idx), trades, stopped_at, cfg, stops=stops,
                         restarts=restarts)
    res.stats = summary_stats(res, cash_rate)
    return res


# --------------------------------------------------------------------------------------------
# Restart rules after the drawdown stop (Q-146)
# --------------------------------------------------------------------------------------------
def mark_month_ends(prices: pd.DataFrame) -> pd.DataFrame:
    """Add a boolean `month_end` column: True on the last bar of each calendar month in the data
    (and on the last bar). This uses the trading calendar, not prices: a live bot knows on the
    day that it is the last trading day of the month. Same convention as run 20261217T0300."""
    per = prices.index.to_period("M")
    me = np.r_[per[1:] != per[:-1], True]
    out = prices.copy()
    out["month_end"] = me
    return out


def sma_monthend_restart(months: int = 10, col: str = "close") -> Callable[[pd.DataFrame], bool]:
    """R2 restart (run 20261217T0300; the user's choice U-23 with max_restarts=1): True at a
    month-end bar whose close is above the simple average of the last `months` month-end closes
    (including the current one). Needs the `month_end` column from mark_month_ends()."""
    def rule(history: pd.DataFrame) -> bool:
        if "month_end" not in history:
            raise ValueError("sma_monthend_restart needs a month_end column (mark_month_ends)")
        if not bool(history["month_end"].iloc[-1]):
            return False
        me = history[col].to_numpy(float)[history["month_end"].to_numpy(bool)]
        if len(me) < months:
            return False
        return bool(me[-1] > me[-months:].mean())
    return rule


# --------------------------------------------------------------------------------------------
# Statistics
# --------------------------------------------------------------------------------------------
def max_drawdown(equity: pd.Series) -> float:
    e = equity.to_numpy(float)
    peak = np.maximum.accumulate(e)
    return float(np.max(1 - e / peak)) if len(e) else 0.0


def summary_stats(res: BacktestResult, cash_rate: pd.Series | None = None) -> dict:
    eq = res.equity
    ppy = res.config.periods_per_year or _infer_ppy(eq.index)
    r = eq.pct_change().dropna()
    years = len(r) / ppy if len(r) else float("nan")
    ex = r - (cash_rate.reindex(r.index).fillna(0) if cash_rate is not None else 0.0)
    sd = float(ex.std(ddof=1)) if len(ex) > 1 else float("nan")
    sr = float(ex.mean() / sd) if sd and sd > 0 else float("nan")
    turnover = float(res.weights.diff().abs().sum()) / years if years else float("nan")
    return {
        "start": str(eq.index[0].date()), "end": str(eq.index[-1].date()),
        "periods_per_year": ppy, "years": round(years, 2),
        "final": float(eq.iloc[-1]), "cagr": (float(eq.iloc[-1] / eq.iloc[0]) ** (1 / years) - 1) if years else float("nan"),
        "vol": float(r.std(ddof=1) * math.sqrt(ppy)) if len(r) > 1 else float("nan"),
        "sharpe_ann": sr * math.sqrt(ppy) if sr == sr else float("nan"),
        "sharpe_per_period": sr, "T": len(r),
        "skew": float(ex.skew()) if len(ex) > 2 else 0.0,
        "kurt": float(ex.kurt() + 3) if len(ex) > 3 else 3.0,   # non-excess kurtosis
        "max_dd": max_drawdown(eq),
        "orders": res.trades,
        "turnover_per_year": turnover,                 # sum |dw| per year
        "round_trips_per_year": turnover / 2 if turnover == turnover else float("nan"),
        "cost_drag_per_year": float(res.costs.sum() / eq.mean() / years) if years else float("nan"),
        "tax_paid": float(res.taxes.sum()),
        "stopped_at": str(res.stopped_at.date()) if res.stopped_at is not None else None,
        "stops": len(res.stops), "restarts": len(res.restarts),
    }


def psr(sr: float, sr_star: float, T: int, skew: float = 0.0, kurt: float = 3.0) -> float:
    """Probabilistic Sharpe ratio (Bailey and Lopez de Prado). sr, sr_star per period;
    kurt is non-excess kurtosis."""
    den = math.sqrt(max(1e-12, 1 - skew * sr + (kurt - 1) / 4 * sr * sr))
    return N.cdf((sr - sr_star) * math.sqrt(T - 1) / den)


def expected_max_sr(n_trials: int, var_trials: float) -> float:
    """SR0 of the deflated Sharpe ratio: expected maximum of n_trials Sharpe ratios with
    variance var_trials under the null (per period)."""
    if n_trials <= 1:
        return 0.0
    return math.sqrt(var_trials) * ((1 - EULER_GAMMA) * N.inv_cdf(1 - 1 / n_trials)
                                    + EULER_GAMMA * N.inv_cdf(1 - 1 / (n_trials * math.e)))


def dsr(sr: float, T: int, skew: float, kurt: float, n_trials: int, var_trials: float) -> float:
    """Deflated Sharpe ratio = PSR against the expected maximum Sharpe of n_trials trials."""
    return psr(sr, expected_max_sr(n_trials, var_trials), T, skew, kurt)


def min_track_record(sr: float, sr_star: float, skew: float = 0.0, kurt: float = 3.0,
                     alpha: float = 0.05) -> float:
    """Minimum track record length in periods (Bailey and Lopez de Prado 2012)."""
    if sr <= sr_star:
        return float("inf")
    z = N.inv_cdf(1 - alpha)
    return 1 + (1 - skew * sr + (kurt - 1) / 4 * sr * sr) * (z / (sr - sr_star)) ** 2


def trial_count(trials_md: str | Path) -> int:
    """Honest trial count from docs/knowledge/trials.md: the reconstructed count before
    2026-12-15 (stated in bold in the file) plus every table row whose 'Kept or dropped' cell
    is not marked 'harness validation'."""
    text = Path(trials_md).read_text(encoding="utf-8")
    m = re.search(r"Trials before 2026-12-15: \*\*(\d+)\*\*", text)
    base = int(m.group(1)) if m else 0
    rows = [l for l in text.splitlines() if re.match(r"\|\s*20\d\d-\d\d-\d\d\s*\|", l)]
    return base + sum(1 for l in rows if "harness validation" not in l.lower())


def live_haircut(cagr: float, vol: float, sharpe_ann: float) -> dict:
    """Paper-to-live haircut for a backtest that is already net of costs.
    base: Sharpe halved (Harvey and Liu 2015 rule of thumb; Falck, Rej and Thesmar 2021:
    about one half after publication); return reduced by 2.1 points per 10 points of
    volatility (Liu 2026, 1 726 bank strategies, 6-month live window, Table 3).
    pessimistic: 3.1 points per 10 points of volatility (12-month window) and Sharpe x 0.27
    (median 73 % Sharpe drop reported for 215 bank strategies, Suhonen et al. 2017; not opened
    in run 20261216T1200, so only the pessimistic case uses it)."""
    scale = vol / 0.10 if vol == vol else 1.0
    return {
        "base": {"cagr": cagr - 0.021 * scale, "sharpe_ann": sharpe_ann * 0.5},
        "pessimistic": {"cagr": cagr - 0.031 * scale, "sharpe_ann": sharpe_ann * 0.27},
    }


# --------------------------------------------------------------------------------------------
# Splits
# --------------------------------------------------------------------------------------------
def holdout_split(index: pd.DatetimeIndex, oos_start: str) -> tuple[pd.DatetimeIndex, pd.DatetimeIndex]:
    """Pre-registered hold-out: everything before oos_start is in-sample."""
    cut = pd.Timestamp(oos_start)
    return index[index < cut], index[index >= cut]


def walk_forward(index: pd.DatetimeIndex, train_years: float, test_years: float,
                 anchored: bool = True) -> Iterator[tuple[pd.DatetimeIndex, pd.DatetimeIndex]]:
    """Successive (train, test) windows; test windows do not overlap and follow their train
    window directly. anchored=True grows the train window from the start."""
    start = index[0]
    train_end = start + pd.DateOffset(days=int(365.25 * train_years))
    while True:
        test_end = train_end + pd.DateOffset(days=int(365.25 * test_years))
        tr_start = start if anchored else train_end - pd.DateOffset(days=int(365.25 * train_years))
        train = index[(index >= tr_start) & (index < train_end)]
        test = index[(index >= train_end) & (index < test_end)]
        if len(test) == 0:
            return
        yield train, test
        train_end = test_end


def walk_forward_select(prices: pd.DataFrame, make_signal: Callable[..., Callable], grid: list[dict],
                        cfg: BacktestConfig, train_years: float, test_years: float,
                        anchored: bool = True, cash_rate: pd.Series | None = None,
                        metric: str = "sharpe_ann") -> dict:
    """For each window pick the parameter set with the best in-sample metric and run it on the
    following test window (with the train data as warm-up history). Returns the stitched
    out-of-sample returns, the chosen parameters and the number of trials (len(grid)), which
    must be added to trials.md."""
    oos = []
    chosen = []
    for train, test in walk_forward(prices.index, train_years, test_years, anchored):
        best, best_val = None, -float("inf")
        for params in grid:
            r = run_backtest(prices.loc[train], make_signal(**params), cfg, cash_rate)
            v = r.stats.get(metric, float("nan"))
            if v == v and v > best_val:
                best, best_val = params, v
        window = prices.loc[train[0]:test[-1]]
        r = run_backtest(window, make_signal(**best), cfg, cash_rate)
        oos.append(r.equity.pct_change().loc[test].dropna())
        chosen.append({"test_start": str(test[0].date()), "params": best, "is_metric": best_val})
    return {"oos_returns": pd.concat(oos) if oos else pd.Series(dtype=float),
            "chosen": chosen, "trials": len(grid)}


def config_dict(cfg: BacktestConfig) -> dict:
    d = asdict(cfg)
    return d
