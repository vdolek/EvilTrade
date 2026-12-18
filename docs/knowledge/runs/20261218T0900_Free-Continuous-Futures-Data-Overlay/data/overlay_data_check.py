"""Own data checks for the overlay markets (run 20261218T0900). Evidence type: own (low).

Usage (cache filled by futures_data.py fetch):
    python3 -I overlay_data_check.py <cache_dir> <repo>/docs/knowledge/tools/backtest > overlay_data_check.txt

Prints only derived statistics (no raw values), so the output may be committed.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

cache = Path(sys.argv[1]).expanduser()
sys.path.insert(0, sys.argv[2])
import futures_data as fd  # noqa: E402


def ann(r, ppy):
    r = r.dropna()
    return {"cagr_pct": round(((1 + r).prod() ** (ppy / len(r)) - 1) * 100, 2),
            "vol_pct": round(r.std() * np.sqrt(ppy) * 100, 2), "n": int(len(r))}


def to_month(r):
    return (1 + r).groupby(r.index.to_period("M")).prod() - 1


out = {}

# ---------------- 1. Crude: EIA contract 1 / 2, held contract 2 vs spot -----------------------
c1 = fd.read_eia_xls(cache / "eia_cl1.xls")
c2 = fd.read_eia_xls(cache / "eia_cl2.xls")
spot = fd.read_eia_xls(cache / "eia_wti_spot.xls")
out["quality_crude"] = {k: fd.quality_report(s) for k, s in
                        {"cl1": c1, "cl2": c2, "wti_spot": spot}.items()}
common = c1.index.intersection(c2.index)
c1, c2 = c1[common], c2[common]
cal = fd.roll_days_after(fd.crude_last_trade_dates("1985-01", "2024-04"), common)
c3 = fd.read_eia_xls(cache / "eia_cl3.xls").reindex(common)
det = fd.detect_roll_days(c1, c2, c3).reindex(common).fillna(False)
cal_d, det_d = common[cal.values], common[det.values]
pos = {d: i for i, d in enumerate(common)}
offs = []
for d in cal_d:
    same_month = [x for x in det_d if x.to_period("M") == d.to_period("M")]
    offs.append(None if not same_month else pos[same_month[0]] - pos[d])
offs = pd.Series(offs, dtype="float")
out["crude_roll_days"] = {
    "calendar_rolls": int(cal.sum()), "detected_rolls": int(det.sum()),
    "same_day": int((offs == 0).sum()), "within_1_obs": int((offs.abs() <= 1).sum()),
    "off_by_more": int((offs.abs() > 1).sum()), "no_detection_in_month": int(offs.isna().sum()),
    "note": "detector uses c1,c2,c3 prices only; misses happen when spreads are tiny"}
dfc = pd.concat({"c1": c1, "c2": c2, "c3": c3}, axis=1).dropna()
sc = ((dfc.c1 - dfc.c2.shift(1)).abs() - (dfc.c1 - dfc.c1.shift(1)).abs()
      + (dfc.c2 - dfc.c3.shift(1)).abs() - (dfc.c2 - dfc.c2.shift(1)).abs())
local = []
for d in cal_d:
    if d not in sc.index:
        continue
    i = sc.index.get_loc(d)
    win = sc.iloc[max(i - 3, 1): i + 4]
    local.append(int(win.idxmin() == d and sc.iloc[i] < 0))
out["crude_roll_days"]["calendar_day_is_best_in_pm3_window"] = f"{sum(local)} of {len(local)}"
spread = ((c2 - c1).abs() / c1.abs()).reindex(cal_d).values
wide = pd.Series(spread > 0.015)
out["crude_roll_days"]["months_with_c1c2_spread_over_1.5pct"] = int(wide.sum())
out["crude_roll_days"]["of_which_same_day"] = int(((offs == 0) & wide).sum())
out["crude_roll_days"]["of_which_within_1_obs"] = int(((offs.abs() <= 1) & wide).sum())
held = fd.held_contract_returns(c1, c2, cal)
from pandas.tseries.holiday import USFederalHolidayCalendar  # proxy for NYMEX holidays
hol = USFederalHolidayCalendar().holidays("1985-01-01", "2024-12-31")
cal_h = fd.roll_days_after(fd.crude_last_trade_dates("1985-01", "2024-04", holidays=hol), common)
held_h = fd.held_contract_returns(c1, c2, cal_h)
out["crude_roll_days"]["roll_days_changed_by_us_federal_holidays"] = int((cal != cal_h).sum() // 2)
out["crude_roll_days"]["cagr_diff_holiday_vs_weekend_calendar_1990_2024m03_pp"] = round(
    (ann(to_month(held_h["1990-01-01":"2024-03-31"]), 12)["cagr_pct"]
     - ann(to_month(held["1990-01-01":"2024-03-31"]), 12)["cagr_pct"]), 2)
held_cost = fd.held_contract_returns(c1, c2, cal, roll_cost=0.0004)  # assumption, see README
naive_c2 = c2.pct_change().iloc[1:]
sp = spot.reindex(common).dropna()
spot_r = sp.pct_change().iloc[1:]
w = slice("1990-01-01", "2024-03-31")
m_held, m_spot, m_naive = to_month(held[w]), to_month(spot_r[w]), to_month(naive_c2[w])
m_held_c = to_month(held_cost[w])
out["crude_1990_2024m03"] = {
    "held_c2_roll_adjusted": ann(m_held, 12), "held_c2_with_4bp_roll_cost": ann(m_held_c, 12),
    "wti_spot_price": ann(m_spot, 12), "naive_unadjusted_c2_splice": ann(m_naive, 12),
    "monthly_corr_held_vs_spot": round(float(m_held.corr(m_spot)), 3),
    "monthly_te_held_vs_spot_pct": round(float((m_held - m_spot).std() * np.sqrt(12) * 100), 2),
    "sign_agreement_12m_trend": None}
# does a 12-month trend signal agree between real (held) and spot-proxy series?
lvl_h, lvl_s = (1 + m_held).cumprod(), (1 + m_spot).cumprod()
sig_h, sig_s = np.sign(lvl_h / lvl_h.shift(12) - 1).dropna(), np.sign(lvl_s / lvl_s.shift(12) - 1).dropna()
out["crude_1990_2024m03"]["sign_agreement_12m_trend"] = round(float((sig_h == sig_s).mean()), 3)
# 2020-04-20: contract 1 settled negative; held contract 2 return that day
out["crude_2020_04_20"] = {"c1": float(c1.get(pd.Timestamp("2020-04-20"))),
                           "held_c2_return_pct": round(float(held.get(pd.Timestamp("2020-04-20"))) * 100, 2)}

# ---------------- 2. Bonds: US 10y (H.15) and Bund 10y (Bundesbank) ---------------------------
us10 = fd.read_fred_csv(cache / "us10y.csv")
us3m = fd.read_fred_csv(cache / "us3m.csv")
out["quality_rates"] = {"us10y": fd.quality_report(us10), "us3m": fd.quality_report(us3m)}
# monthly end-of-month version, as in Swinkels (2019), and daily version
us10_m = us10.groupby(us10.index.to_period("M")).last()
us10_m.index = us10_m.index.to_timestamp(how="end").normalize()
tr_m = fd.bond_total_return_from_yield(us10_m, 10, ppy=12)
tr_d = fd.bond_total_return_from_yield(us10, 10, ppy=252)
out["us10y_total_return"] = {
    "monthly_1962_2018": ann(tr_m["1962-02":"2018-12"], 12),
    "daily_compounded_1962_2018": ann(to_month(tr_d["1962-02":"2018-12"]), 12),
    "swinkels_table1_1962_2018_avg_pct": "6.76 (arithmetic annualised mean, see sources.md)",
    "monthly_arith_mean_x12_1962_2018_pct": round(float(tr_m["1962-02":"2018-12"].mean() * 12 * 100), 2),
    "monthly_1990_2026": ann(tr_m["1990-01":"2026-11"], 12)}
ex_us = fd.bond_future_excess_from_yield(us10, us3m, 10, ppy=252)
out["us10y_excess_over_tbill_1990_2026"] = ann(to_month(ex_us["1990-01-01":"2026-11-30"]), 12)

try:
    sw = pd.read_excel(cache / "swinkels_bonds.ods", engine="odf", sheet_name=None, header=None)
    u = sw["Original_US_1962"].iloc[1:, [0, 1, 4]]
    u.columns = ["d", "y", "R"]
    u.index = pd.DatetimeIndex(u.d)
    yv = u.y.astype(float) / 100

    def _price(c, yy, M):
        n = 2 * M
        t = np.arange(1, int(np.ceil(n - 1e-9)) + 1) - (np.ceil(n) - n)
        cf = np.full(len(t), c / 2 * 100)
        cf[-1] += 100
        return (cf / (1 + yy / 2) ** t).sum()
    exact = pd.Series([_price(a, b, 10 - 1 / 12) / 100 - 1 for a, b in zip(yv.values[:-1], yv.values[1:])],
                      index=yv.index[1:])
    mine_m = fd.bond_total_return_from_yield(u.y.astype(float), 10, ppy=12)
    swr = u.R.astype(float).iloc[1:]
    out["us10y_formula_check_arith_mean_pct_pa"] = {
        w: {"exact_repricing": round(exact[a:b].mean() * 1200, 2), "this_module": round(mine_m[a:b].mean() * 1200, 2),
            "swinkels_sheet": round(swr[a:b].mean() * 1200, 2)} for w, (a, b) in
        {"1962_2018": ("1962", "2018"), "1990_2022": ("1990", "2022")}.items()}
    out["us10y_formula_check_te_vs_exact_pp"] = {
        "this_module": round(float((mine_m - exact).std() * np.sqrt(12) * 100), 3),
        "swinkels_sheet": round(float((swr - exact).std() * np.sqrt(12) * 100), 3)}
except Exception as e:  # odfpy missing or file absent
    out["us10y_formula_check"] = repr(e)

b_d = fd.read_bundesbank_csv(cache / "bund10y_d.csv")
b_m = fd.read_bundesbank_csv(cache / "bund10y_m.csv")
out["quality_bund"] = {"daily": fd.quality_report(b_d), "monthly_first_last": [str(b_m.index[0].date()), str(b_m.index[-1].date()), len(b_m)]}
bund_tr_m = fd.bond_total_return_from_yield(b_m, 10, ppy=12)
out["bund10y_total_return_monthly_1990_2026"] = ann(bund_tr_m["1990-01":"2026-11"], 12)
# negative yields: Swinkels formulas divide by y; check how many days are <= 0
bund_tr_d = fd.bond_total_return_from_yield(b_d, 10, ppy=252)
out["bund10y_daily_vs_monthly_1998_2026m11"] = {
    "daily_compounded": ann(to_month(bund_tr_d["1998-01-01":"2026-11-30"]), 12),
    "monthly": ann(bund_tr_m["1998-01":"2026-11"], 12),
    "corr_monthly": round(float(to_month(bund_tr_d["1998-01-01":"2026-11-30"]).corr(
        bund_tr_m["1998-01":"2026-11"].set_axis(bund_tr_m["1998-01":"2026-11"].index.to_period("M")))), 4)}
out["bund_nonpositive_yield_days"] = int((b_d <= 0).sum())
out["bund_near_zero_yield_days_abs_lt_0p05"] = int((b_d.abs() < 0.05).sum())

# ---------------- 3. FX: EUR/USD spot + Euribor 3m - T-bill -----------------------------------
eur_fed = fd.read_fred_csv(cache / "eurusd_fed.csv")
eur_ecb = fd.read_ecb_csv(cache / "eurusd_ecb.csv")
dem = fd.read_bundesbank_csv(cache / "usddem.csv")
eurib = fd.read_ecb_csv(cache / "euribor3m.csv")
out["quality_fx"] = {"eurusd_fed": fd.quality_report(eur_fed), "eurusd_ecb": fd.quality_report(eur_ecb),
                     "usddem": fd.quality_report(dem["1989-01-01":]), "euribor3m_first_last":
                     [str(eurib.index[0].date()), str(eurib.index[-1].date()), len(eurib)]}
both = pd.concat([eur_fed, eur_ecb], axis=1, keys=["fed", "ecb"]).dropna()
d = (both.fed / both.ecb - 1)
out["eurusd_fed_vs_ecb"] = {"days": int(len(both)), "median_abs_diff_bp": round(float(d.abs().median() * 1e4), 1),
                            "p99_abs_diff_bp": round(float(d.abs().quantile(0.99) * 1e4), 1),
                            "daily_return_corr": round(float(both.fed.pct_change().corr(both.ecb.pct_change())), 4),
                            "note": "noon New York vs 14:15 CET: a timing difference, not an error"}
# splice: DEM per USD before 1999 -> USD per EUR using the fixed 1.95583 DEM/EUR conversion rate
pre = (1.95583 / dem["1990-01-01":"1998-12-31"])
eurusd = pd.concat([pre, eur_ecb["1999-01-04":]]).sort_index()
eurusd = eurusd[~eurusd.index.duplicated()]
carry = (eurib.reindex(eurusd.index.union(eurib.index)).ffill().reindex(eurusd.index)
         - us3m.reindex(eurusd.index.union(us3m.index)).ffill().reindex(eurusd.index))
fx_ex = fd.synthetic_future_excess(eurusd, carry, ppy=252)
fx_spot = eurusd.pct_change().iloc[1:]
out["eur_future_synthetic_1994_2026"] = {"spot_only": ann(to_month(fx_spot["1994-02-01":"2026-11-30"]), 12),
                                         "spot_plus_carry": ann(to_month(fx_ex["1994-02-01":"2026-11-30"].dropna()), 12),
                                         "mean_carry_pct_pa": round(float(carry["1994-02-01":].mean()), 2)}

# ---------------- 4. Equity: French Mkt-RF ---------------------------------------------------
us = fd.read_french_daily(cache / "ff_us_daily.zip")
eu = fd.read_french_daily(cache / "ff_europe_daily.zip")
out["quality_equity"] = {"us_first_last": [str(us.index[0].date()), str(us.index[-1].date()), len(us)],
                         "eu_first_last": [str(eu.index[0].date()), str(eu.index[-1].date()), len(eu)],
                         "eu_missing_values": int(eu.isna().sum().sum())}
out["equity_excess_1990m07_2026m10"] = {"us_mkt_rf": ann(to_month(us["Mkt-RF"]["1990-07-01":]), 12),
                                        "europe_mkt_rf_usd": ann(to_month(eu["Mkt-RF"]["1990-07-01":]), 12)}
# Europe local-currency proxy: remove the EUR/USD future excess return (approximation)
eu_m = to_month(eu["Mkt-RF"]["1994-02-01":"2026-10-31"])
fx_m = to_month(fx_ex["1994-02-01":"2026-10-31"].dropna())
loc = ((1 + eu_m) / (1 + fx_m.reindex(eu_m.index).fillna(0)) - 1)
out["europe_local_proxy_1994_2026m10"] = {"usd_excess": ann(eu_m, 12), "local_approx": ann(loc, 12),
                                          "corr_usd_vs_local": round(float(eu_m.corr(loc)), 3)}

# ---------------- 5. Gold: World Bank monthly averages ---------------------------------------
x = pd.read_excel(cache / "wb_cmo_monthly.xlsx", sheet_name="Monthly Prices", header=None)
hdr = x.iloc[4].tolist()
g = x.iloc[6:, [0, hdr.index("Gold")]].dropna()
g.index = pd.PeriodIndex([s.replace("M", "-") for s in g.iloc[:, 0]], freq="M").to_timestamp(how="end").normalize()
gold = pd.to_numeric(g.iloc[:, 1], errors="coerce").dropna()
gr = gold.pct_change()["1990-01":]
out["gold_wb_monthly_average"] = {"first_last": [str(gold.index[0].date()), str(gold.index[-1].date())],
                                  "1990_2026": ann(gr.dropna(), 12),
                                  "lag1_autocorr_returns": round(float(gr.autocorr(1)), 3),
                                  "note": "averages of daily prices: expect lag-1 autocorrelation near 0.25 "
                                          "and volatility about 0.82x of end-of-month (Working 1960 result, "
                                          "not verified in this run); use only for monthly or slower signals "
                                          "with a one-month execution lag"}
# compare with the WB WTI monthly average vs EIA spot month-end, to size the averaging effect
wti_wb = x.iloc[6:, [0, hdr.index("Crude oil, WTI")]].dropna()
wti_wb.index = pd.PeriodIndex([s.replace("M", "-") for s in wti_wb.iloc[:, 0]], freq="M").to_timestamp(how="end").normalize()
wti_avg_r = pd.to_numeric(wti_wb.iloc[:, 1], errors="coerce").pct_change()["1990-01":"2024-03"]
spot_me = spot.groupby(spot.index.to_period("M")).last()
spot_me.index = spot_me.index.to_timestamp(how="end").normalize()
spot_me_r = spot_me.pct_change()["1990-01":"2024-03"]
out["averaging_effect_wti"] = {"wb_avg_vol_pct": ann(wti_avg_r.dropna(), 12)["vol_pct"],
                               "eia_month_end_vol_pct": ann(spot_me_r.dropna(), 12)["vol_pct"],
                               "wb_avg_lag1_autocorr": round(float(wti_avg_r.autocorr(1)), 3),
                               "eia_month_end_lag1_autocorr": round(float(spot_me_r.autocorr(1)), 3)}

print(json.dumps(out, indent=1, default=str))
