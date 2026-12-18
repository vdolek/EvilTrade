"""Implied financing spread of CME ES/MES March 2027 futures over a SOFR rate, from 1-minute
Yahoo Finance closes of the future and the S&P 500 index at the same minute.
Args: <yahoo symbol, e.g. ESH27.CME> <expected dividends to expiry as a fraction of the index> <rate>.
ACT/360, continuous compounding; dividends as a lump fraction of the index (own estimate from
SPY distributions, see README). Raw data is not committed."""
import json,math,datetime as dt,sys
def load(s):
    r=json.load(open(f'1m_{s}.json'))['chart']['result'][0]
    return {t:c for t,c in zip(r['timestamp'],r['indicators']['quote'][0]['close']) if c}
S=load('%5EGSPC'); F=load(sys.argv[1]); 
exp=dt.datetime(2027,3,19,14,30,tzinfo=dt.timezone.utc) if 'H27' in sys.argv[1] else dt.datetime(2027,6,18,13,30,tzinfo=dt.timezone.utc)
divq=float(sys.argv[2]); rate=float(sys.argv[3])
byday={}
for t in sorted(set(S)&set(F)):
    d=dt.datetime.fromtimestamp(t,dt.timezone.utc)
    T=(exp-d).total_seconds()/86400/360
    s=S[t]; D=divq*s
    impl=math.log(F[t]/(s-D))/T
    byday.setdefault(d.date(),[]).append((impl-rate)*1e4)
for k,v in byday.items():
    v.sort(); print(k, len(v), 'median %.1f bps  p10 %.1f p90 %.1f'%(v[len(v)//2],v[len(v)//10],v[9*len(v)//10]))
