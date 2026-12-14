# Usage: python3 -I fx_episodes.py <dir with acwi_CZK.json, acwi_USD.json, acwi_LOC.json>
# MSCI ACWI net, month end, in CZK, USD and local currency; implied currency effect for a CZK holder.
import json, sys, os
d=sys.argv[1]
def load(c):
    j=json.load(open(os.path.join(d,f"acwi_{c}.json")))
    return {x["calc_date"]//100:x["level_eod"] for x in j["indexes"]["INDEX_LEVELS"]}
S={c:load(c) for c in ("CZK","USD","LOC")}
def ret(c,a,b): return S[c][b]/S[c][a]-1
def peak_trough(c,a,b):
    ks=sorted(k for k in S[c] if a<=k<=b); pk=S[c][ks[0]]; mdd=0
    for k in ks:
        pk=max(pk,S[c][k]); mdd=min(mdd,S[c][k]/pk-1)
    return mdd
eps=[("2020 COVID",201912,202003),("2022 calendar",202112,202212),("2022 to trough (Sep)",202112,202209),("2025 tariff shock",202501,202504),("2025 calendar",202412,202512)]
print("episode | ACWI net in USD | in local ccy (~hedged, before carry) | in CZK (unhedged CZK holder) | currency effect CZK vs LOC | max DD CZK | max DD LOC")
for n,a,b in eps:
    if a not in S["CZK"] or b not in S["CZK"]: print(n,"missing"); continue
    u,l,c=ret("USD",a,b),ret("LOC",a,b),ret("CZK",a,b)
    print(f"{n} {a}-{b} | {u*100:.1f} % | {l*100:.1f} % | {c*100:.1f} % | {((1+c)/(1+l)-1)*100:+.1f} pts | {peak_trough('CZK',a,b)*100:.1f} % | {peak_trough('LOC',a,b)*100:.1f} %")
