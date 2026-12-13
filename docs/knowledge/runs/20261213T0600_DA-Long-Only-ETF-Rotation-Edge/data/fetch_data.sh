#!/bin/sh
# Downloads the inputs of rotation_backtest.py into $1 (default ./raw). Raw MSCI data is not
# stored in the repository (MSCI terms). Accessed 2026-12-13 by run 20261213T0600.
# Codes: 892400 ACWI, 984000 USA, 990500 Europe, 939200 Japan, 991400 Pacific ex Japan,
# 891800 Emerging Markets (identities checked by calendar-year returns, see rotation_backtest.txt).
set -e
D=${1:-raw}; mkdir -p "$D"
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph"
for c in 892400 984000 990500 939200 991400 891800; do
  for ccy in EUR USD; do
    curl -s -o "$D/${c}_${ccy}.json" "$M?currency_symbol=$ccy&index_variant=NETR&start_date=19970101&end_date=20261211&data_frequency=END_OF_MONTH&index_codes=$c"; sleep 4
  done
done
curl -s -o "$D/ecb_czk.csv" "https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata"
curl -s -o "$D/es_cz.csv" "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV"
# The MSCI service sometimes answers 503; re-run if a JSON file holds an error page.
