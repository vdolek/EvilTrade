#!/bin/sh
# Downloads the inputs of long_sample_overlay.py into $1 (default ./raw). Raw third-party data is not
# stored in the repository. Accessed 2026-12-14 by run 20261214T0900.
set -e
D=${1:-raw}; mkdir -p "$D"; cd "$D"
F="https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
curl -s -o ff.zip "$F/F-F_Research_Data_Factors_CSV.zip"
curl -s -o glob.zip "$F/Developed_3_Factors_CSV.zip"
curl -s -o intl.zip "$F/F-F_International_Countries.zip"
curl -sL -o ie_data.xls "http://www.econ.yale.edu/~shiller/data/ie_data.xls"   # needs pandas + xlrd
python3 -I -c "import zipfile; [zipfile.ZipFile(z).extractall('.') for z in ('ff.zip','glob.zip','intl.zip')]"
