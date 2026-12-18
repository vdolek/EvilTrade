"""Shared loader for tilt_test.py and dsr_and_live.py (expects D = data dir)."""
import os, math
def read_block(fname, header_contains="Value Weighted Returns -- Monthly", first=None):
    lines = open(os.path.join(D, fname), encoding="latin-1").read().splitlines()
    out = {}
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
    while i < len(lines):
        p = [x.strip() for x in lines[i].split(",")]
        if len(p) < 2 or not p[0].isdigit() or len(p[0]) != 6:
            break
        out[int(p[0])] = dict(zip(cols, [float(x) / 100 for x in p[1:]]))
        i += 1
    return out


bm = read_block("Europe_6_Portfolios_ME_BE-ME.csv")
op = read_block("Europe_6_Portfolios_ME_OP.csv")
mo = read_block("Europe_6_Portfolios_ME_Prior_12_2.csv")
eu = read_block("Europe_3_Factors.csv", first=",Mkt-RF")
dv = read_block("Developed_3_Factors.csv", first=",Mkt-RF")

print("columns BM:", list(next(iter(bm.values())).keys()))
print("columns OP:", list(next(iter(op.values())).keys()))
print("columns MO:", list(next(iter(mo.values())).keys()))

months = sorted(set(bm) & set(op) & set(mo) & set(eu) & set(dv))
print("sample", months[0], "to", months[-1], len(months), "months")


def col(d, name):
    return {m: d[m][name] for m in months}


V1 = col(bm, "SMALL HiBM")
op_cols = list(next(iter(op.values())).keys())
V2 = col(op, [c for c in op_cols if c.upper().startswith("SMALL") and "HI" in c.upper()][0])
mo_cols = list(next(iter(mo.values())).keys())
V4 = col(mo, [c for c in mo_cols if c.upper().startswith("SMALL") and "HI" in c.upper()][0])
RF = {m: dv[m]["RF"] for m in months}
DEV = {m: dv[m]["Mkt-RF"] + dv[m]["RF"] for m in months}
EUR = {m: eu[m]["Mkt-RF"] + eu[m]["RF"] for m in months}
SMALLMKT = {m: (bm[m]["SMALL LoBM"] + bm[m]["ME1 BM2"] + bm[m]["SMALL HiBM"]) / 3 for m in months}

# V3: 50/50 of V1 and V2, rebalanced at end of June (start of each July)
V3 = {}
w1 = w2 = 0.5
for m in months:
    if m % 100 == 7:
        tot = w1 + w2
        w1, w2 = 0.5 * tot, 0.5 * tot
    tot = w1 + w2
    r = (w1 * (1 + V1[m]) + w2 * (1 + V2[m])) / tot - 1
    w1 *= 1 + V1[m]
    w2 *= 1 + V2[m]
    V3[m] = r

series = {"V1 small value": V1, "V2 small profitab.": V2, "V3 50/50 (primary)": V3,
          "V4 small winners": V4, "Small 1/3 each BM": SMALLMKT,
          "Europe market": EUR, "Developed market": DEV}


