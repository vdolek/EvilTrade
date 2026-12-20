"""X1 (pre-registered in run 20261220T1200): the M1 rule (equal mix of ME2 PRIOR5 and ME3 PRIOR5,
value-weighted, monthly) applied to French North America, Japan and Asia Pacific ex Japan
25 Size x Prior(12-2) portfolios, gross USD, vs Developed market; net = minus 1.7 pp a year.
Usage: python3 -I x1_cross_region.py <dir with French CSVs>"""
import sys, os, math
D = sys.argv[1]
HAIRCUT = 1.7 / 100 / 12  # per month, base costs of run 20261219T0600

def read_block(fname, header_contains="Average Value Weighted Returns -- Monthly", first=None):
    lines = open(os.path.join(D, fname), encoding="latin-1").read().splitlines()
    i = 0
    if first is None:
        while header_contains not in lines[i]:
            i += 1
        i += 1
    else:
        while not lines[i].startswith(first):
            i += 1
    cols = [c.strip() for c in lines[i].split(",")[1:]]
    i += 1
    out = {}
    while i < len(lines):
        p = [x.strip() for x in lines[i].split(",")]
        if len(p) < 2 or not p[0].isdigit() or len(p[0]) != 6:
            break
        out[int(p[0])] = dict(zip(cols, [float(x) / 100 for x in p[1:]]))
        i += 1
    return out

dv = read_block("Developed_3_Factors.csv", first=",Mkt-RF")
DEV = {m: dv[m]["Mkt-RF"] + dv[m]["RF"] for m in dv}
regions = {"North America": "North_America", "Japan": "Japan", "Asia Pacific ex Japan": "Asia_Pacific_ex_Japan"}
act, own = {}, {}
for name, f in regions.items():
    p = read_block(f + "_25_Portfolios_ME_Prior_12_2.csv")
    fac = read_block(f + "_3_Factors.csv", first=",Mkt-RF")
    ms = sorted(set(p) & set(DEV) & set(fac))
    for m in ms:
        assert p[m]["ME2 PRIOR5"] > -0.99 and p[m]["ME3 PRIOR5"] > -0.99, (name, m)
    s = {m: 0.5 * (p[m]["ME2 PRIOR5"] + p[m]["ME3 PRIOR5"]) for m in ms}
    act[name] = {m: math.log1p(s[m]) - math.log1p(DEV[m]) for m in ms}
    own[name] = {m: math.log1p(s[m]) - math.log1p(fac[m]["Mkt-RF"] + fac[m]["RF"]) for m in ms}

def summ(d, ms, haircut=0.0):
    x = [d[m] - haircut for m in ms]
    n = len(x); mu = sum(x) / n
    sd = math.sqrt(sum((v - mu) ** 2 for v in x) / (n - 1))
    return mu * 12 * 100, mu / (sd / math.sqrt(n)), sd * math.sqrt(12) * 100, n

common = sorted(set.intersection(*[set(a) for a in act.values()]))
pooled = {m: sum(act[r][m] for r in act) / 3 for m in common}
periods = {"Full": common, "2010-01 onward": [m for m in common if m >= 201001],
           "Pre-2010": [m for m in common if m < 201001], "2017 onward": [m for m in common if m >= 201701]}
print("common sample", common[0], "to", common[-1])
for pn, ms in periods.items():
    print(f"\n=== {pn}: {ms[0]}..{ms[-1]} ({len(ms)} months) ===")
    for r in act:
        g = summ(act[r], ms); n_ = summ(act[r], ms, HAIRCUT); o = summ(own[r], ms)
        print(f"{r:22s} vs Developed gross {g[0]:+6.2f} pp/yr t={g[1]:+5.2f} TE={g[2]:5.2f} | net {n_[0]:+6.2f} t={n_[1]:+5.2f} | vs own market gross {o[0]:+6.2f} t={o[1]:+5.2f}")
    g = summ(pooled, ms); n_ = summ(pooled, ms, HAIRCUT)
    print(f"{'POOLED (equal weight)':22s} vs Developed gross {g[0]:+6.2f} pp/yr t={g[1]:+5.2f} TE={g[2]:5.2f} | net {n_[0]:+6.2f} t={n_[1]:+5.2f}")
# verdict per pre-registration
full_net = summ(pooled, periods["Full"], HAIRCUT); ho_net = summ(pooled, periods["2010-01 onward"], HAIRCUT)
pos_regions = sum(summ(act[r], periods["2010-01 onward"], HAIRCUT)[0] > 0 for r in act)
print(f"\nVerdict inputs: pooled net full {full_net[0]:+.2f} t={full_net[1]:+.2f}; pooled net 2010+ {ho_net[0]:+.2f}; regions net positive 2010+: {pos_regions}/3")
if full_net[0] > 0 and full_net[1] >= 2 and ho_net[0] > 0 and pos_regions >= 2:
    print("VERDICT: success (edge general)")
elif ho_net[0] <= 0 or full_net[1] < 1:
    print("VERDICT: failure")
else:
    print("VERDICT: inconclusive")
