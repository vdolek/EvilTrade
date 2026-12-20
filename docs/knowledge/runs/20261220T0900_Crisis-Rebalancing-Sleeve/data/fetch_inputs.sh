#!/bin/sh
# Downloads the inputs of sleeve.py and m90_check.py into the current directory (not committed:
# provider licences). Accessed 2026-12-20 by run 20261220T0900; sha256 in inputs.sha256 (identical
# to run 20261220T0600 for the shared files).
set -e
F="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
curl -sL -o d.zip "$F/F-F_Research_Data_Factors_daily_CSV.zip" && unzip -o -q d.zip
curl -sL -o dev.zip "$F/Developed_3_Factors_CSV.zip" && unzip -o -q dev.zip
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph?index_variant=NETR&start_date=19970101&end_date=20261218"
curl -s -o msci_892400_CZK_m.json "$M&currency_symbol=CZK&data_frequency=END_OF_MONTH&index_codes=892400"
curl -s -o cnb_repo.txt "https://www.cnb.cz/cs/casto-kladene-dotazy/.galleries/vyvoj_repo_historie.txt"
# python3 -I sleeve.py . > sleeve.txt ; python3 -I m90_check.py . > m90_check.txt
