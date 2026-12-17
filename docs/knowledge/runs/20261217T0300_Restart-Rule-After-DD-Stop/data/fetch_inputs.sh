#!/bin/sh
# Downloads the inputs of restart_rules.py into the current directory (not committed: provider
# licences). Accessed 2026-12-17 by run 20261217T0300; sha256 in inputs.sha256.
F="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
curl -sL -o d.zip "$F/F-F_Research_Data_Factors_daily_CSV.zip" && unzip -o -q d.zip
curl -sL -o dev.zip "$F/Developed_3_Factors_CSV.zip" && unzip -o -q dev.zip
curl -s -o acwi_NETR_EUR.json "https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph?currency_symbol=EUR&index_variant=NETR&start_date=19970101&end_date=20261215&data_frequency=END_OF_MONTH&index_codes=892400"
curl -s -o ecb_czk.csv "https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata"
# python3 -I restart_rules.py F-F_Research_Data_Factors_daily.csv Developed_3_Factors.csv acwi_NETR_EUR.json ecb_czk.csv > restart_results.txt
