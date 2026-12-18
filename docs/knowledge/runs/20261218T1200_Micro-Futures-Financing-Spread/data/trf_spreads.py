"""Summarise Eurex index total return futures (TRF) settlement spreads.

Input: Eurex "TRF Conversion Parameters History" (Equity_Index_TRF_Conversion_Parameters.csv,
from https://www.eurex.com/ex-en/data/trading-files/total-return-futures-conversion-parameters)
and optionally the latest TRF_PARAM_COMPL_<date>.csv. Raw Eurex data is not committed.

SettlSpread is the daily settlement TRF spread in bps a year over the funding rate
(EUR products: EuroSTR; MSCI USD products: the USD funding rate shown in FundingRate).
For each quarterly expiry we take the settlement spread of that contract on the day its
days-to-maturity is closest to 91 (what a quarterly roller locks in for the next quarter),
and on the day the December contract is closest to 365 days (one-year term).
Usage: python3 -I trf_spreads.py <history.csv> [product ...]
"""
import csv, sys, statistics as st, collections

def main(path, products):
    rows = collections.defaultdict(list)   # (prod, expiry) -> [(dtm, date, spread, rate)]
    for r in csv.DictReader(open(path)):
        prod = r['Contract'].split()[0]
        if prod not in products or r['ConversionMode'] != 'COMPLETED' or not r['SettlSpread']:
            continue
        exp = r['ExpSettlDate'][:10]
        if exp[5:7] not in ('03', '06', '09', '12'):
            continue
        rows[(prod, exp)].append((int(r['DaysToMaturity']), r['ProdBusDate'][:10],
                                  float(r['SettlSpread']), float(r['FundingRate'])))
    for prod in products:
        q = []; y = []
        for (p, exp), lst in sorted(rows.items()):
            if p != prod:
                continue
            d = min(lst, key=lambda x: abs(x[0] - 91))
            if abs(d[0] - 91) <= 10:
                q.append((exp, d))
            if exp[5:7] == '12':
                d = min(lst, key=lambda x: abs(x[0] - 365))
                if abs(d[0] - 365) <= 40:
                    y.append((exp, d))
        print(f'\n== {prod}: quarterly roll spread (contract at ~91 days to maturity), bps/yr over funding rate')
        byyear = collections.defaultdict(list)
        for exp, (dtm, date, s, rate) in q:
            byyear[date[:4]].append(s)
            print(f'{date} -> {exp}  dtm {dtm:3d}  spread {s:7.1f}  funding {rate:6.3f}%')
        print('year  n  mean  min  max')
        for yr, v in sorted(byyear.items()):
            print(f'{yr} {len(v)} {st.mean(v):6.1f} {min(v):6.1f} {max(v):6.1f}')
        allv = [d[2] for _, d in q]
        if allv:
            print(f'ALL n={len(allv)} mean {st.mean(allv):.1f} median {st.median(allv):.1f} '
                  f'min {min(allv):.1f} max {max(allv):.1f}')
            last12 = [d[2] for _, d in q][-8:]
            print(f'last 8 quarters mean {st.mean(last12):.1f}')
        print(f'-- {prod}: one-year December contract (~365 days)')
        for exp, (dtm, date, s, rate) in y:
            print(f'{date} -> {exp}  dtm {dtm:3d}  spread {s:7.1f}  funding {rate:6.3f}%')

def daily_front(path, prod='TESX'):
    """Every business day: spread of the nearest quarterly contract with 8 to 100 days left."""
    d = collections.defaultdict(list)
    for r in csv.DictReader(open(path)):
        if not r['Contract'].startswith(prod) or not r['SettlSpread'] or r['ConversionMode'] != 'COMPLETED':
            continue
        if r['ExpSettlDate'][5:7] not in ('03', '06', '09', '12'):
            continue
        dtm = int(r['DaysToMaturity'])
        if 8 <= dtm <= 100:
            d[r['ProdBusDate'][:10]].append((dtm, float(r['SettlSpread'])))
    y = collections.defaultdict(list)
    for k, v in d.items():
        y[k[:4]].append(min(v)[1])
    print(f'\n== {prod}: daily front quarterly (8-100 days left), bps/yr over EuroSTR')
    print('year days mean median p10 p90')
    for k in sorted(y):
        v = sorted(y[k])
        print(k, len(v), round(st.mean(v), 1), round(st.median(v), 1), v[len(v) // 10], v[9 * len(v) // 10])

if __name__ == '__main__':
    daily_front(sys.argv[1])
    main(sys.argv[1], sys.argv[2:] or ['TESX', 'TXXP', 'TMWO'])
