#!/bin/sh
# Downloads the inputs of global_trend_backtest.py into the directory given as $1 (default ./raw).
# Raw MSCI data is not stored in the repository (MSCI terms). Accessed 2026-12-12 by run 20261212T1500.
set -e
D=${1:-raw}; mkdir -p "$D"
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph"
for spec in "892400 acwi" "990100 world"; do
  set -- $spec
  for v in NETR STRD; do
    curl -s -o "$D/${2}_${v}_EUR.json" "$M?currency_symbol=EUR&index_variant=$v&start_date=19970101&end_date=20261211&data_frequency=END_OF_MONTH&index_codes=$1"; sleep 4
  done
done
curl -s -o "$D/acwi_NETR_USD.json" "$M?currency_symbol=USD&index_variant=NETR&start_date=19970101&end_date=20261211&data_frequency=END_OF_MONTH&index_codes=892400"
curl -s -o "$D/ecb_czk.csv" "https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata"
curl -s -o "$D/ecb_usd.csv" "https://data-api.ecb.europa.eu/service/data/EXR/M.USD.EUR.SP00.E?format=csvdata"
curl -s -o "$D/euribor1m.csv" "https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA?format=csvdata"
curl -s -o "$D/es_cz.csv" "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV"
# The MSCI service sometimes answers 503; re-run if a JSON file holds an error page.
