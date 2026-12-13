#!/bin/sh
# Downloads the inputs of hedge.py, carry.py and sleeve.py into the directory given as $1 (default ./raw).
# Raw MSCI data is not stored in the repository (MSCI terms). Accessed 2026-12-13 by run 20261213T1500.
# Run: sh fetch_data.sh raw && python3 hedge.py raw 0.6 && python3 carry.py raw && python3 sleeve.py raw
# (carry.py and sleeve.py expect hedge.py in the current directory.)
set -e
D=${1:-raw}; mkdir -p "$D"
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph"
for c in CZK EUR USD LOC; do
  curl -s -o "$D/acwi_NETR_$c.json" "$M?currency_symbol=$c&index_variant=NETR&start_date=19970101&end_date=20261211&data_frequency=END_OF_MONTH&index_codes=892400"; sleep 3
done
curl -s -o "$D/euribor1m.csv" "https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA?format=csvdata"
curl -s -o "$D/es_cz.csv" "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV"
curl -sL -o "$D/tb3ms.csv" "https://fred.stlouisfed.org/graph/fredgraph.csv?id=TB3MS"
