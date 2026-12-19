import tempfile, unittest
from pathlib import Path
from core import Core, Limits, SimBroker

P = {"ETF": 100.0}


def make(cash=100_000.0, **lim):
    d = tempfile.mkdtemp()
    b = SimBroker(cash=cash)
    return b, Core(b, Path(d) / "journal.jsonl", Limits(**lim))


class TestCore(unittest.TestCase):
    def test_target_position_reaches_target_once(self):
        b, c = make()
        c.cycle({"ETF": 400}, P)
        c.cycle({"ETF": 400}, P)
        self.assertEqual(b.positions["ETF"], 400)
        self.assertEqual(b.sent, 1)

    def test_lost_ack_does_not_duplicate(self):
        b, c = make()
        b.lose_ack_once = True              # broker filled, but we never heard back
        c.cycle({"ETF": 400}, P)
        c.cycle({"ETF": 400}, P)            # a naive bot would buy 400 again
        self.assertEqual(b.positions["ETF"], 400)
        self.assertEqual(b.sent, 1)

    def test_pending_order_counts(self):
        b, c = make()
        b.fill_immediately = False
        c.cycle({"ETF": 400}, P)
        c.cycle({"ETF": 400}, P)
        self.assertEqual(b.sent, 1)
        b.fill_pending(P)
        c.cycle({"ETF": 400}, P)
        self.assertEqual(b.positions["ETF"], 400)

    def test_notional_cap_refuses_leverage(self):
        b, c = make()
        c.cycle({"ETF": 1500}, P)           # 150 000 > 1x of 100 000
        self.assertEqual(b.sent, 0)
        self.assertIn("notional cap", c.alerts[-1])

    def test_futures_notional_counted(self):
        b, c = make(max_order_value=5.0)
        b.multipliers["FUT"] = 10.0         # contract notional = 10 x price
        c.cycle({"FUT": 2}, {"FUT": 6000.0})  # 120 000 notional > 100 000 equity
        self.assertEqual(b.sent, 0)

    def test_external_position_halts(self):
        b, c = make()
        c.cycle({"ETF": 100}, P)
        b.positions["ETF"] += 50             # manual trade or unknown order
        self.assertEqual(c.cycle({"ETF": 100}, P), Core.HALTED)
        self.assertIn("mismatch", c.alerts[-1])

    def test_drawdown_kill_and_one_restart(self):
        b, c = make(max_order_value=1.0)
        c.restart_rule = lambda ctx: ctx.get("above_sma", False)
        c.cycle({"ETF": 900}, P)
        st = c.cycle({"ETF": 900}, {"ETF": 75.0})          # NAV 77 500, -22.5 %
        self.assertEqual(st, Core.STOPPED)
        self.assertEqual(b.positions["ETF"], 0)
        self.assertEqual(c.cycle({"ETF": 900}, {"ETF": 75.0}), Core.STOPPED)
        c.cycle({"ETF": 900}, {"ETF": 76.0}, {"above_sma": True})   # restart, peak reset
        self.assertEqual(c.state, Core.ACTIVE)
        self.assertGreater(b.positions["ETF"], 0)
        st = c.cycle({"ETF": 0}, {"ETF": 55.0})             # second stop
        self.assertEqual(st, Core.WAIT_USER)
        self.assertEqual(c.cycle({"ETF": 900}, P, {"above_sma": True}), Core.WAIT_USER)

    def test_order_throttle(self):
        b, c = make(max_orders_per_cycle=1, max_order_value=1.0)
        prices = {"A": 10.0, "B": 10.0}
        c.cycle({"A": 100, "B": 100}, prices)
        self.assertEqual(b.sent, 1)
        self.assertEqual(c.state, Core.HALTED)

    def test_max_order_value(self):
        b, c = make(max_order_value=0.2)
        c.cycle({"ETF": 400}, P)            # 40 % of NAV in one order
        self.assertEqual(b.sent, 0)

    def test_intent_written_before_send(self):
        b, c = make()
        b.lose_ack_once = True
        c.cycle({"ETF": 10}, P)
        lines = c.journal.read_text().splitlines()
        self.assertIn('"kind": "intent"', lines[0])

    def test_rejected_order_retried_next_cycle(self):
        b, c = make()
        b.reject_next = True
        c.cycle({"ETF": 10}, P)
        self.assertEqual(b.positions.get("ETF", 0), 0)
        c.cycle({"ETF": 10}, P)
        self.assertEqual(b.positions["ETF"], 10)


if __name__ == "__main__":
    unittest.main()
