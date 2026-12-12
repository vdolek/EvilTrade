"""Run 20261212T1800: what does the free Xetra delayed post-trade daily file say about VWCE on one day?

Input: DETR-posttrade-daily-YYYY-MM-DD.json.gz from https://mfs.deutsche-boerse.com/DETR-posttrade
(free under Deutsche Börse's delayed-data terms of use; kept online only until the next business day;
the raw file is not stored in this public repository).
Usage: python3 -I vwce_close_check.py <file.json.gz> [ISIN]
"""
import gzip, json, sys, collections

path = sys.argv[1]
isin = sys.argv[2] if len(sys.argv) > 2 else "IE00BK5BQT80"
rows = [json.loads(l) for l in gzip.open(path, "rt") if isin in l]
rows.sort(key=lambda d: d["tradingDateAndTime"])
print("trades", len(rows), "by tradingSystem", dict(collections.Counter(d["tradingSystem"] for d in rows)))
print("fields", sorted(rows[-1].keys()))
clob = [d for d in rows if d["tradingSystem"] == "CLOB"]
big = max(clob[-20:], key=lambda d: d["quantity"])
print("last CLOB trade (candidate closing auction)", big["tradingDateAndTime"], big["price"], big["quantity"])
last = rows[-1]
print("last trade of the day", last["tradingDateAndTime"], last["price"], last["quantity"], last["tradingSystem"])
q = sum(d["quantity"] for d in rows)
print("volume", q, "VWAP", round(sum(d["price"] * d["quantity"] for d in rows) / q, 4))
print("last trade vs candidate close: %.2f %%" % (100 * (last["price"] / big["price"] - 1)))
