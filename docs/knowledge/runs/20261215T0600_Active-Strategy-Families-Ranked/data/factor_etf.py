import math
d={ 'IWMO momentum':[4.05,31.91,-2.97,27.44,27.90,14.31,-17.87,11.56,29.80,21.23],
 'IWQU quality':[5.03,23.09,-7.31,30.53,14.91,23.20,-19.20,25.72,16.62,15.39],
 'IWVL value':[8.14,22.16,-13.90,19.13,-3.93,20.03,-9.96,19.41,5.25,39.63],
 'MVOL min vol':[7.40,17.36,-2.15,23.16,2.62,14.15,-9.86,7.79,10.80,10.52],
 'SWDA MSCI World':[7.73,22.45,-8.65,27.76,15.95,21.90,-18.03,23.86,18.70,21.16]}
base=None
print("ETF share class NAV, USD, calendar years 2016-2025 (iShares factsheets, Nov 2026)")
for k,v in d.items():
    g=math.prod(1+x/100 for x in v); c=g**(1/len(v))-1
    m=sum(v)/len(v); sd=(sum((x-m)**2 for x in v)/(len(v)-1))**.5
    if base is None and k.startswith('SWDA'): pass
    print(f"{k:18s} CAGR {c*100:6.2f} %  growth x{g:5.2f}  sd(yearly) {sd:5.1f}")
sw=d['SWDA MSCI World']
for k,v in d.items():
    if k.startswith('SWDA'):continue
    wins=sum(1 for a,b in zip(v,sw) if a>b)
    c=math.prod(1+x/100 for x in v)**.1; cs=math.prod(1+x/100 for x in sw)**.1
    print(f"{k:18s} minus SWDA: {(c-cs)*100:+.2f} pts/yr; beats SWDA in {wins}/10 years")
print()
print("Yearly differences vs SWDA and a naive t-statistic (10 calendar years, independent-years assumption)")
for k,v in d.items():
    if k.startswith('SWDA'):continue
    df=[a-b for a,b in zip(v,sw)]; m=sum(df)/10; s=(sum((x-m)**2 for x in df)/9)**.5
    print(f"{k:18s} mean diff {m:+.2f} pts, sd {s:.2f}, t = {m/(s/10**.5):+.2f}")
print()
print("Including 2026 to 30 Nov (YTD as printed): IWMO 2.69 %, SWDA 7.43 %, IWQU 9.80, IWVL 24.53, MVOL 8.81")
ytd={'IWMO momentum':2.69,'IWQU quality':9.80,'IWVL value':24.53,'MVOL min vol':8.81,'SWDA MSCI World':7.43}
n=10+11/12
for k,v in d.items():
    g=math.prod(1+x/100 for x in v)*(1+ytd[k]/100)
    print(f"{k:18s} 2016-Nov 2026 CAGR {(g**(1/n)-1)*100:6.2f} %")
