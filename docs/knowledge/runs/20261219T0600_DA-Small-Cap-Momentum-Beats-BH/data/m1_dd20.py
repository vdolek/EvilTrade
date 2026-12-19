"""Count 20 % drawdown-from-peak hits in the hold-out 2010-01.. (after a hit the peak resets to the
current value, i.e. a crude 'stop and restart at once'), for M1 and the Developed market, monthly data.
Usage: python3 -I m1_dd20.py <dir with French CSVs>"""
import sys, os, io, contextlib
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "m1_test.py")).read().split("def stats")[0]
ns = {"__name__": "lib"}
sys.argv = [sys.argv[0], sys.argv[1]]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
for name, s in (("M1", ns["M1"]), ("Developed", ns["DEV"])):
    ms = [m for m in ns["months"] if m >= 201001]
    v = peak = 1.0; hits = []
    for m in ms:
        v *= 1 + s[m]; peak = max(peak, v)
        if v / peak - 1 <= -0.20:
            hits.append(m); peak = v
    print(name, "20 % hits:", len(hits), hits)
