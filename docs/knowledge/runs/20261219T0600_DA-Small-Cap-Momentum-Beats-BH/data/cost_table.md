# Cost table for a 25-name European small/mid momentum book at IBKR Ireland (run 20261219T0600)

All values per trade side (one buy or one sell), as a share of order value. Own assembly (evidence
type `own`) from the sources in the README; every input has its quote in `sources.md`.

| Input | Value | Source / derivation |
|-------|-------|---------------------|
| Quoted spread, STOXX 600 small caps (mean cap about EUR 3.85 bn), 2018 | 9.43 bps full (control group); 12.95 bps where the tick size rose | [S2] Table 6 |
| Price impact of a EUR 10 000 market order (vs mid), same stocks | 6.69 bps (control), 8.52 bps (tick up) | [S2] Table 6 |
| Bid-ask spread, EU stocks > EUR 500 m cap, H1 2019 | 4.9 to 18.5 bps (full) | [S3] p. 336 |
| Bid-ask spread, EU stocks < EUR 500 m cap, H1 2019 | 84.2 to 138.9 bps (full) | [S3] p. 336 |
| French portfolios used | ME2 winners avg firm size USD 1 811 m, ME3 winners USD 4 612 m (2026-10); ME1 (bottom) USD 202 m | French file "Average Firm Size" block |
| **Half-spread + impact, chosen** | optimistic 0.07 %, base 0.10 %, pessimistic 0.25 % | optimistic = [S2] EUR 10k impact for STOXX 600 small caps; base = upper end of [S3] > EUR 500 m band (18.5/2) rounded up for names just below STOXX 600 and stressed days; pessimistic = run 20261218T1800's assumption (fits names around or below EUR 500 m, [S3]) |
| IBKR Ireland commission (Tiered, ≤ EUR 50 m a month) | 0.05 %, minimum EUR 1.25 per order | [S4] |
| Order size with 25 names (EUR/CZK 24.495, `futures_account.EURCZK`) | EUR 408 / 816 / 1 633 at 250 000 / 500 000 / 1 000 000 CZK | own |
| Effective commission | 0.306 % / 0.153 % / 0.077 % | max(0.05 %, 1.25 / order) |
| Exchange and clearing fees | 0.01 % | assumption (IBKR Tiered passes them through; not itemised in this run), low |
| FTT / stamp duty on buys | UK 0.5 % (SDRT), France 0.4 % (> EUR 1 bn cap), Spain 0.2 % (> EUR 1 bn), Italy about 0.1 % | [S5], [S6]; Spain/Italy from search snippets only, not opened (assumption) |
| FTT averaged per side, full European universe | 0.10 % | assumed weights: UK 25 %, France > 1 bn 10 %, Spain/Italy 5 % → about 0.175 % per buy → 0.09 % per side, rounded up; 0 for the optimistic universe without UK, FR, ES, IT, IE names |
| **Fee per side used** (`--fee-pct`) | OPT: 0.0031 / 0.0016 / 0.00086; BASE and PESS: 0.0041 / 0.0026 / 0.00186 | commission + 0.01 % (+ 0.10 % FTT in BASE/PESS) |
| Round trips per year of the whole book | OPT 2, BASE 3, PESS 4 | [S7] Table 6: momentum with a 10 %/20 % buy/hold spread turns over 18.8 % a month (≈ 2.3 a year); plain momentum 34.5 % a month (≈ 4.1 a year), Table 3 |
| FX | `--trade-fx-pct 0` | orders paid from an EUR balance; deposit conversion in `--fx-pct` default |
| Tax | 15 %, `--active-small-sales-exemption 0`, no 3-year test for the book | U-14; positions rarely held 3 years |
