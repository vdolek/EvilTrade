#!/bin/sh
# Downloads the inputs of tsmom_vs_equity.py into the current directory (not committed:
# provider licences). Accessed 2026-12-16. sha256 of the files used by run 20261216T0900 are
# in inputs.sha256.
curl -sL -o tsmom.xlsx "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx"
curl -sL -o dev.zip "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Developed_3_Factors_CSV.zip" && unzip -o -q dev.zip
curl -sL -o us.zip "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip" && unzip -o -q us.zip
