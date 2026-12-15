import csv,datetime as dt,sys
def load(n):
    r={}
    for row in csv.DictReader(open(f'./{n}.csv')):
        try: r[dt.datetime.strptime(row['DATE'],'%m/%d/%Y').date()]=float(row[n])
        except: pass
    return r
P,B,S=load('PUT'),load('BXM'),load('SPX')
def stats(d,start,end):
    ks=sorted(k for k in d if start<=k<=end); a,b=d[ks[0]],d[ks[-1]]
    yrs=(ks[-1]-ks[0]).days/365.25; cagr=(b/a)**(1/yrs)-1
    peak=0;mdd=0
    for k in ks:
        v=d[k];peak=max(peak,v);mdd=max(mdd,1-v/peak)
    return ks[0],ks[-1],cagr,mdd
for start in [dt.date(2002,3,22),dt.date(2007,7,2),dt.date(2010,1,4),dt.date(2016,1,4)]:
    end=dt.date(2026,12,14)
    for n,d in [('PUT (total return, incl. T-bill interest)',P),('BXM (total return)',B),('SPX (price only, no dividends)',S)]:
        s,e,c,m=stats(d,start,end); print(f"{start} {n:42s} {s}..{e} CAGR {c*100:6.2f} %  maxDD {m*100:5.1f} %")
    print()
