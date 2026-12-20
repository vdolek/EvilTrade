"""Own calculations from regulator figures (run 20261220T1800). Inputs copied from data/sources.md."""
# SEBI, Profitability of Individual Traders in the EDS (FY25-FY26), Chart 20 and section 6.18
algo_loss, nonalgo_loss = 51728, 118396      # INR crore, gross P&L of individuals, "FY25-FY26"
algo_share_traders = 0.15                    # "only 15% of 84.2 lakh traders used algo" (FY26)
share_loss = algo_loss / (algo_loss + nonalgo_loss)
ratio = (share_loss / algo_share_traders) / ((1 - share_loss) / (1 - algo_share_traders))
print(f"SEBI: algo-flagged individuals' share of individuals' gross loss = {share_loss:.1%}")
print(f"SEBI: gross loss per algo-flagged individual vs per non-algo individual = {ratio:.2f}x "
      "(assumes the FY26 headcount split also holds for the chart period; flag includes broker auto square-off)")
# ASIC REP 828, Table 11 and p. 18 (FY 24 = 1 July 2023 to 30 June 2024)
for name, n, loss in [("algorithmic trading", 8873, 0.6222), ("copy trading", 26243, 0.6653),
                      ("all retail (Appendix 2)", None, 0.6842)]:
    print(f"ASIC {name}: loss-making {loss:.2%}, not loss-making {1-loss:.2%}" + (f", clients {n}" if n else ""))
# Suhonen et al. 2017: median SR backtest 1.20, live 0.31
print(f"Suhonen: ratio of median live to median backtest Sharpe = {0.31/1.20:.2f} (haircut {1-0.31/1.20:.0%}; paper reports median per-strategy haircut 73%)")
