#!/bin/sh
# Downloads the inputs of czk_stop.py into the current directory (not committed: provider
# licences). Accessed 2026-12-20 by run 20261220T0600; sha256 in inputs.sha256.
set -e
F="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
curl -sL -o d.zip "$F/F-F_Research_Data_Factors_daily_CSV.zip" && unzip -o -q d.zip
curl -sL -o dev.zip "$F/Developed_3_Factors_CSV.zip" && unzip -o -q dev.zip
M="https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph?index_variant=NETR&start_date=19970101&end_date=20261218"
for code in 892400 990100; do
  for cur in CZK USD; do
    curl -s -o "msci_${code}_${cur}_d.json" "$M&currency_symbol=$cur&data_frequency=DAILY&index_codes=$code"
  done
done
curl -s -o msci_892400_CZK_m.json "$M&currency_symbol=CZK&data_frequency=END_OF_MONTH&index_codes=892400"
: > cnb_fx.txt
for y in $(seq 1993 2026); do
  curl -s "https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/rok.txt?rok=$y" >> cnb_fx.txt
done
curl -s -o cnb_repo.txt "https://www.cnb.cz/cs/casto-kladene-dotazy/.galleries/vyvoj_repo_historie.txt"
# python3 -I czk_stop.py . > czk_stop.txt
