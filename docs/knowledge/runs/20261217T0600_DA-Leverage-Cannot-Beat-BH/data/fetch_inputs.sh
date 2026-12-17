#!/bin/sh
# Downloads the inputs of leverage_equal_risk.py into the current directory (not committed:
# provider licences). Accessed 2026-12-17 by run 20261217T0600; sha256 in inputs.sha256.
F="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
curl -sL -o us.zip "$F/F-F_Research_Data_Factors_CSV.zip" && unzip -o -q us.zip
curl -sL -o dev.zip "$F/Developed_3_Factors_CSV.zip" && unzip -o -q dev.zip
curl -sL -o tsmom.xlsx "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx"
curl -sL -o gs10.csv "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS10"
# Base case:        python3 -I leverage_equal_risk.py F-F_Research_Data_Factors.csv Developed_3_Factors.csv gs10.csv tsmom.xlsx 0.003 0
# Sensitivities:    ... 0 0   |   ... 0.006 0   |   ... 0.003 0.02  (cash at IBKR below USD 100 000 NAV)
