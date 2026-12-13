#!/bin/sh
# Downloads the inputs of delay_backtest.py and turn_of_month.py into $1 (default ./raw).
# Raw MSCI data is NOT stored in the repository (MSCI terms). Accessed 2026-12-13 by run 20261213T1800.
set -e
D=${1:-raw}; mkdir -p "$D"
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph"
curl -s -o "$D/acwi_d_EUR.json"      "$M?currency_symbol=EUR&index_variant=NETR&start_date=19990101&end_date=20261211&data_frequency=DAILY&index_codes=892400"; sleep 3
curl -s -o "$D/acwi_d_STRD_EUR.json" "$M?currency_symbol=EUR&index_variant=STRD&start_date=19970101&end_date=20261211&data_frequency=DAILY&index_codes=892400"; sleep 3
curl -s -o "$D/world_d_EUR.json"     "$M?currency_symbol=EUR&index_variant=NETR&start_date=19970101&end_date=20261211&data_frequency=DAILY&index_codes=990100"
curl -s -o "$D/ecb_czk_d.csv"  "https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A?format=csvdata"
curl -s -o "$D/euribor1m.csv"  "https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA?format=csvdata"
curl -s -o "$D/es_cz.csv"      "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV"
