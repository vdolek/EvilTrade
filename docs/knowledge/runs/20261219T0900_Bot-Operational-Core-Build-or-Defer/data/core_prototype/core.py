"""Thin-slice prototype of a broker-independent operational core (run 20261219T0900).

One-off research artefact, NOT a trading bot. It shows the strategy-independent parts that every
remaining outcome needs, tested against a simulated broker with injected faults:
  * target-position order logic (order = target - confirmed - pending), so a lost acknowledgement
    or a non-idempotent endpoint (Trading 212 docs: "this endpoint is not idempotent") cannot
    produce a duplicate position;
  * intent journal written BEFORE an order is sent (append-only JSON lines);
  * reconcile-before-trade: broker positions must equal the journal's expected positions,
    otherwise the core halts and alerts (RTS 6 art. 17(3) as good practice);
  * pre-trade limits: notional cap (1x, counting futures notional ourselves), maximum order value,
    maximum orders per cycle and per day (RTS 6 art. 15(1)(b)-(d), 15(3) as good practice);
  * drawdown stop with kill (cancel all + flatten + disable) and one automatic restart (U-23);
  * alerts collected in a list (a real adapter would send them).
Standard library only. Run the tests: python3 -m unittest test_core.py
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable


class BrokerTimeout(Exception):
    """The broker may or may not have accepted the order (acknowledgement lost)."""


@dataclass
class Order:
    oid: str
    instrument: str
    qty: float
    status: str = "pending"      # pending | filled | cancelled | rejected


@dataclass
class SimBroker:
    """Simulated broker. Fault switches let the tests inject the failures seen in real APIs."""
    cash: float
    multipliers: dict = field(default_factory=dict)   # instrument -> notional per unit (1 for ETF shares)
    positions: dict = field(default_factory=dict)
    orders: dict = field(default_factory=dict)
    fill_immediately: bool = True
    lose_ack_once: bool = False      # accept the order but raise BrokerTimeout
    reject_next: bool = False
    sent: int = 0

    def place(self, oid: str, instrument: str, qty: float, price: float) -> None:
        self.sent += 1
        if self.reject_next:
            self.reject_next = False
            self.orders[oid] = Order(oid, instrument, qty, "rejected")
            return
        self.orders[oid] = Order(oid, instrument, qty)
        if self.fill_immediately:
            self._fill(oid, price)
        if self.lose_ack_once:
            self.lose_ack_once = False
            raise BrokerTimeout(oid)

    def _fill(self, oid: str, price: float) -> None:
        o = self.orders[oid]
        m = self.multipliers.get(o.instrument, 1.0)
        self.positions[o.instrument] = self.positions.get(o.instrument, 0.0) + o.qty
        if m == 1.0:                       # cash instrument: pay the price
            self.cash -= o.qty * price
        o.status = "filled"

    def fill_pending(self, prices: dict) -> None:
        for o in list(self.orders.values()):
            if o.status == "pending":
                self._fill(o.oid, prices[o.instrument])

    def cancel_all(self) -> int:
        n = 0
        for o in self.orders.values():
            if o.status == "pending":
                o.status, n = "cancelled", n + 1
        return n

    def open_orders(self) -> list:
        return [o for o in self.orders.values() if o.status == "pending"]

    def nav(self, prices: dict, futures_pnl: float = 0.0) -> float:
        val = sum(q * prices[i] for i, q in self.positions.items() if self.multipliers.get(i, 1.0) == 1.0)
        return self.cash + val + futures_pnl


@dataclass
class Limits:
    leverage_cap: float = 1.0
    max_order_value: float = 0.5        # fraction of NAV per order
    max_orders_per_cycle: int = 4
    max_orders_per_day: int = 8
    dd_stop: float = 0.20
    max_restarts: int = 1


class Core:
    ACTIVE, STOPPED, HALTED, WAIT_USER = "active", "stopped", "halted", "wait_user"

    def __init__(self, broker: SimBroker, journal: Path, limits: Limits,
                 restart_rule: Callable[[dict], bool] | None = None):
        self.b, self.journal, self.lim = broker, Path(journal), limits
        self.restart_rule = restart_rule or (lambda ctx: False)
        self.state, self.peak, self.restarts = self.ACTIVE, None, 0
        self.expected: dict = {}            # positions the journal says we should hold
        self.alerts: list = []
        self.orders_today, self.seq = 0, 0

    # -- journal ---------------------------------------------------------------------------
    def _log(self, kind: str, **kw) -> None:
        with self.journal.open("a") as f:
            f.write(json.dumps({"kind": kind, **kw}) + "\n")

    def _alert(self, msg: str) -> None:
        self.alerts.append(msg)
        self._log("alert", msg=msg)

    # -- controls --------------------------------------------------------------------------
    def reconcile(self) -> bool:
        """Positions at the broker must equal expected positions plus our pending orders."""
        pending = {}
        for o in self.b.open_orders():
            pending[o.instrument] = pending.get(o.instrument, 0.0) + o.qty
        filled_unknown = {}
        for o in self.b.orders.values():          # adopt fills of orders we journalled
            if o.status == "filled" and o.oid not in self._booked:
                filled_unknown[o.instrument] = filled_unknown.get(o.instrument, 0.0) + o.qty
                self._booked.add(o.oid)
        for i, q in filled_unknown.items():
            self.expected[i] = self.expected.get(i, 0.0) + q
        keys = set(self.expected) | set(self.b.positions)
        bad = {i: (self.expected.get(i, 0.0), self.b.positions.get(i, 0.0)) for i in keys
               if abs(self.expected.get(i, 0.0) - self.b.positions.get(i, 0.0)) > 1e-9}
        if bad:
            self.state = self.HALTED
            self._alert(f"reconciliation mismatch {bad}; trading halted until the user checks")
            return False
        self._pending = pending
        return True

    def notional(self, positions: dict, prices: dict) -> float:
        return sum(abs(q) * prices[i] * self.b.multipliers.get(i, 1.0) for i, q in positions.items())

    def kill(self, prices: dict, reason: str) -> None:
        n = self.b.cancel_all()
        for i, q in list(self.b.positions.items()):
            if abs(q) > 1e-12:
                self._send(i, -q, prices[i], bypass_limits=True)
        self._alert(f"KILL ({reason}): cancelled {n} orders, flattened, strategy disabled")

    # -- orders ----------------------------------------------------------------------------
    _booked: set

    def _send(self, instrument: str, qty: float, price: float, bypass_limits: bool = False) -> None:
        self.seq += 1
        oid = f"c{self.seq}"
        self._log("intent", oid=oid, instrument=instrument, qty=qty, price=price)   # before sending
        try:
            self.b.place(oid, instrument, qty, price)
        except BrokerTimeout:
            self._alert(f"no acknowledgement for {oid}; will reconcile before any new order")
            return
        self.orders_today += 1

    def cycle(self, targets: dict, prices: dict, ctx: dict | None = None) -> str:
        """One decision cycle. targets: instrument -> units. Returns the state after the cycle."""
        if not hasattr(self, "_booked"):
            self._booked = set()
        if self.state in (self.HALTED, self.WAIT_USER):
            return self.state
        if not self.reconcile():
            return self.state
        nav = self.b.nav(prices, (ctx or {}).get("futures_pnl", 0.0))
        self.peak = nav if self.peak is None else max(self.peak, nav)
        if self.state == self.ACTIVE and nav <= (1 - self.lim.dd_stop) * self.peak:
            self.kill(prices, f"drawdown {1 - nav / self.peak:.1%} from peak")
            self.reconcile()
            if self.restarts >= self.lim.max_restarts:
                self.state = self.WAIT_USER
                self._alert("second stop: waiting for the user")
            else:
                self.state = self.STOPPED
            return self.state
        if self.state == self.STOPPED:
            if not self.restart_rule(ctx or {}):
                return self.state
            self.restarts += 1
            self.peak = nav                    # peak reset on restart (U-23)
            self.state = self.ACTIVE
            self._alert(f"automatic restart {self.restarts}")
        # target-position logic
        if self.notional(targets, prices) > self.lim.leverage_cap * nav + 1e-9:
            self._alert("target breaches the notional cap; cycle refused")
            return self.state
        sent = 0
        for i, tgt in targets.items():
            delta = tgt - self.expected.get(i, 0.0) - self._pending.get(i, 0.0)
            if abs(delta) < 1e-12:
                continue
            if abs(delta) * prices[i] * self.b.multipliers.get(i, 1.0) > self.lim.max_order_value * nav:
                self._alert(f"order {i} {delta} above max order value; refused")
                continue
            if sent >= self.lim.max_orders_per_cycle or self.orders_today >= self.lim.max_orders_per_day:
                self._alert("order-count throttle reached; strategy disabled until the user re-enables")
                self.state = self.HALTED
                break
            self._send(i, delta, prices[i])
            sent += 1
        self.reconcile()
        return self.state
