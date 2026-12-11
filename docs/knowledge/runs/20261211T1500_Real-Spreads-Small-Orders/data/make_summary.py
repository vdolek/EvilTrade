"""Break-even sensitivity to the strategy half-spread and per-trade FX (run 20261211T1500).
Run from the repository root: python3 docs/knowledge/runs/20261211T1500_Real-Spreads-Small-Orders/data/make_summary.py"""
import subprocess, json
B = 'docs/knowledge/tools/benchmark.py'
print("Break-even gross return (7 % benchmark scenario, 1 year), cost drag and bps per round trip,")
print("by strategy half-spread and per-trade FX. Benchmark half-spread 0.01 % (VWCE Xetra XLM about 2.2 bps")
print("round trip, Oct 2026). All other parameters: tool defaults (BENCHMARK.md).")
print(f"{'half-spread':>11} {'tradeFX':>8} {'trips':>5} {'drag':>7} {'BE 2000':>8} {'BE 5000':>8} {'BE 50000':>9} {'BE 100000':>10} {'bps/rt 2000':>11}")
for hs in [0.0001, 0.0002, 0.0005, 0.001]:
    for fx in [0, 0.0015]:
        out = json.loads(subprocess.run(['python3', B, '--json', '--round-trips', '2', '12', '50',
              '--half-spread-pct', str(hs), '--trade-fx-pct', str(fx),
              '--bench-half-spread-pct', '0.0001', '--years', '1'],
              capture_output=True, text=True, check=True).stdout)
        rows = out[0]['rows']
        for t in [2, 12, 50]:
            g = {r['account_czk']: r for r in rows if r['round_trips_per_year'] == t}
            r2 = g[2000]
            print(f"{hs*100:>10.2f}% {fx*100:>7.2f}% {t:>5} {r2['active_cost_drag_first_year']*100:>6.2f}% "
                  f"{g[2000]['active_break_even_gross_return']*100:>7.2f}% {g[5000]['active_break_even_gross_return']*100:>7.2f}% "
                  f"{g[50000]['active_break_even_gross_return']*100:>8.2f}% {g[100000]['active_break_even_gross_return']*100:>9.2f}% "
                  f"{r2['break_even_bps_per_round_trip']:>11.1f}")
