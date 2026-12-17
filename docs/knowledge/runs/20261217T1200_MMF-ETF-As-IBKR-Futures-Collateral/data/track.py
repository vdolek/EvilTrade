import json,csv,datetime as dt,sys
j=json.load(open(sys.argv[1]))['chart']['result'][0]
ts=j['timestamp']; cl=j['indicators']['quote'][0]['close']
px={dt.datetime.utcfromtimestamp(t).date():c for t,c in zip(ts,cl) if c}
est={}
for r in csv.DictReader(open(sys.argv[2])):
    est[dt.date.fromisoformat(r['TIME_PERIOD'])]=float(r['OBS_VALUE'])
days=sorted(px); last=days[-1]
def estr_growth(a,b):
    # compound estr act/360 over calendar days, rate of previous published business day
    g=1.0; d=a; ks=sorted(est); r=None
    while d<b:
        if d in est: r=est[d]
        if r is None:
            prev=[k for k in ks if k<=d]; r=est[prev[-1]]
        g*=1+r/100/360; d+=dt.timedelta(days=1)
    return g
print("last price date",last,px[last])
for yrs in (1,2,3,5):
    a=min(days,key=lambda x:abs((x-(last-dt.timedelta(days=365*yrs))).days))
    if a<min(est): continue
    etf=px[last]/px[a]; g=estr_growth(a,last); n=(last-a).days/365.25
    ea=etf**(1/n)-1; ga=g**(1/n)-1
    print(f"{a}..{last} years={n:.2f} XEON p.a.={ea*100:.3f}% ESTR compounded p.a.={ga*100:.3f}% diff={100*(ea-ga):+.3f} pts")
