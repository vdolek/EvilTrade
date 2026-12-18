# Quote archive, run 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools

Accessed 2026-12-18 unless stated. Short excerpts only (fair quotation).

**[1] Interactive Brokers Ireland, "Interest Rates"**, https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, official page.
- Rates table ("Rate Paid: IBKR Pro"): "EUR 0 ≤ 10,000 0% > 10,000 2.058% (BM - 0.5% )"; "CZK 0 ≤ 250,000 0% > 250,000 1.876% (BM - 2% )".
- "Accounts with NAV of less than USD 100,000 (or equivalent) receive interest at rates proportional to the size of the account. For example, an account with a NAV of USD 50,000 earns credit interest at a rate equal to one-half the rate paid by IBKR to accounts with a NAV of USD 100,000 or more."
- "Positions in both segments contribute towards the NAV; however, the interest is payable only on the uninvested cash in the securities segment."
- Calculations, step 4: "No interest will be paid on excess funds in the commodities segment ( AdjustmentCashCommodities )."
- EUR comparison: "NAV = €80,000 Cash = €20,000 0.843%"; "NAV = €320,000 Cash = €80,000 1.576%"; "Rates as of December 11, 2026."

**[2] Interactive Brokers Ireland, "Margin Requirements"**, https://www.interactivebrokers.ie/en/trading/margin-futures-fops.php, official page.
- "To account for this difference, Interactive Brokers may apply a Margin Financing Charge. This is a monthly charge in the currency of the traded contract that accrues on overnight margin balances for those contracts. If you have sufficient cash to cover the margin balance: Rate = Currency’s credit interest rate minus the effective rate Interactive Brokers earns on margin and liquidity buffer deposits"

**[3] Interactive Brokers FAQ, "Cash sweeps"**, https://www.interactivebrokers.com/support/faq/content/cash-sweeps-1112354345, official page (undated).
- "While the regulations allow for the custody of fully-paid securities positions in the commodities segment as margin collateral, Interactive Brokers (IBKR) does not do so ... cash remains the only asset eligible to be transferred between the two"

**[4] ECB, €STR (EST.B.EU000A2X2A25.WT)**, https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT?lastNObservations=5&format=csvdata, official data.
- "2026-12-16 2.443" (also 2.443 on 10, 14, 15 Dec; 2.442 on 11 Dec).

**[5] ECB euro reference rates, daily**, https://data-api.ecb.europa.eu/service/data/EXR/D.CZK+USD.EUR.SP00.A?lastNObservations=2&format=csvdata, official data.
- "CZK 2026-12-17 24.495"; "USD 2026-12-17 1.0711".

**[6] Zákon č. 586/1992 Sb., o daních z příjmů**, https://www.zakonyprolidi.cz/cs/1992-586, "Aktuální znění 01.08.2026 - 31.12.2026 (verze 157)", full text.
- § 4 odst. 1 písm. u): "příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru při jeho úplatném převodu dobu 3 let"
- § 10 odst. 1 písm. b): "příjmy z úplatného převodu 1. nemovité věci, 2. cenného papíru a 3. jiné věci"
- § 10 odst. 4: "Jsou-li výdaje spojené s jednotlivým druhem příjmu uvedeným v odstavci 1 vyšší než příjem, k rozdílu se nepřihlíží."
- § 16 odst. 1: "Sazba daně činí a) 15 % pro část základu daně do 36násobku průměrné mzdy a b) 23 % pro část základu daně přesahující 36násobek průměrné mzdy."

**[7] Montréal Exchange, "Guide to the SXF roll"** (2019), https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf, full text, p. 2 "Fair value".
- "the holder of a futures contract plus a cash position should have the same P&L than the holder of the corresponding basket of stocks (replicating the index) using the same amount of cash. Unlike the holder of the basket of stocks the holder of a long future position does not receives the stock dividends over the holding period. But, the holder of the future receives interest on its equivalent cash position."

**[own] Own calculations** (no excerpt; files in this folder): `restart_harness.py` / `restart_harness.txt` (rows 9, 10), `reproject.py` / `reproject.txt` (rows 11 to 13), `grid.txt`, `project_held_future.txt`, `tools/backtest/test_accounts.py` (row 8), `tools/benchmark.py` diff (row 14).
