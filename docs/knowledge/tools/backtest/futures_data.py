"""Free daily data for a futures trend overlay, and synthetic futures returns (Q-138, Q-147).

Run 20261218T0900_Free-Continuous-Futures-Data-Overlay. Evidence type of anything built
with this module: `own` (low). Sources, licences and quality checks: that run's README.

Two parts:

1. ``SOURCES`` and ``fetch()``: a registry of free series with their licence, and a download
   script that writes raw files to a cache **outside the repository** plus a manifest with
   sha256 checksums. Raw files are never committed (PROTOCOL 4.6, 4.7); the Kenneth French
   files in particular may not be redistributed.

       python3 -I docs/knowledge/tools/backtest/futures_data.py fetch ~/.cache/eviltrade
       python3 -I docs/knowledge/tools/backtest/futures_data.py verify ~/.cache/eviltrade MANIFEST.json

2. Return construction (pure functions, unit-tested in ``test_futures_data.py``):
   * ``held_contract_returns``: returns of a strategy that holds the *next* contract and rolls
     when the front contract expires, from two generic series (contract 1 and contract 2, as
     EIA publishes them); roll days are explicit and can carry a roll cost.
   * ``crude_last_trade_dates``: NYMEX WTI expiry rule as EIA states it (weekend-only
     calendar: exchange holidays are not modelled; ``detect_roll_days`` cross-checks).
   * ``back_adjust``: a ratio back-adjusted continuous price from held-contract returns.
   * ``synthetic_future_excess``: excess return of a future built from a spot/price index and a
     carry rate (cost-of-carry: equity = price return + dividend yield - funding rate; FX =
     spot return + foreign rate - domestic rate; gold = spot return - funding rate + lease).
   * ``bond_future_excess_from_yield``: constant-maturity par-bond return from yields
     (Swinkels 2019, Data 4(3):91, eqs. 1-3) minus the funding rate.

The output of the constructors is an unfunded excess-return series. To feed the harness use
``excess_to_tr_index(excess, cash)``: a total-return index on which
``BacktestConfig(funded=False, price_is_total_return=True)`` charges the cash rate back.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import time
import urllib.request
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd


# --------------------------------------------------------------------------------------------
# 1. Registry and download
# --------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Source:
    key: str
    market: str
    url: str
    publisher: str
    licence: str           # as read in run 20261218T0900 (see its README, Key findings)
    commit_raw: bool       # may raw values be committed to the public repository?
    note: str = ""


SOURCES: dict[str, Source] = {s.key: s for s in [
    # Crude: real NYMEX contract prices, but EIA stopped publishing them on 2024-04-05.
    Source("eia_cl1", "crude", "https://www.eia.gov/dnav/pet/hist_xls/RCLC1d.xls", "US EIA",
           "US government, public domain; acknowledge EIA", True,
           "NYMEX WTI contract 1, daily, 1983-04-04 to 2024-04-05 (discontinued)"),
    Source("eia_cl2", "crude", "https://www.eia.gov/dnav/pet/hist_xls/RCLC2d.xls", "US EIA",
           "US government, public domain; acknowledge EIA", True,
           "NYMEX WTI contract 2, daily, 1985-01-02 to 2024-04-05 (discontinued)"),
    Source("eia_cl3", "crude", "https://www.eia.gov/dnav/pet/hist_xls/RCLC3d.xls", "US EIA",
           "US government, public domain; acknowledge EIA", True,
           "NYMEX WTI contract 3, daily, 1983-03-30 to 2024-04-05 (discontinued); roll cross-check"),
    Source("eia_wti_spot", "crude", "https://www.eia.gov/dnav/pet/hist_xls/RWTCd.xls", "US EIA",
           "US government, public domain; acknowledge EIA", True,
           "Cushing WTI spot, daily, 1986-01-02 to date (spot, not a futures return)"),
    # US rates and FX: Federal Reserve Board H.15 / H.10 series, served by FRED.
    Source("us10y", "bond_us", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10",
           "Federal Reserve Board H.15 via FRED", "Board data public domain; cite the Board",
           True, "10-year Treasury constant maturity yield, daily from 1962-01-02"),
    Source("us3m", "cash_usd", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DTB3",
           "Federal Reserve Board H.15 via FRED", "Board data public domain; cite the Board",
           True, "3-month T-bill, secondary market, discount basis, daily from 1954"),
    Source("eurusd_fed", "fx", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU",
           "Federal Reserve Board H.10 via FRED", "Board data public domain; cite the Board",
           True, "USD per EUR, noon New York, daily from 1999-01-04"),
    # Euro area: ESCB statistics, free reuse with source quoted and values unmodified.
    Source("eurusd_ecb", "fx",
           "https://data-api.ecb.europa.eu/service/data/EXR/D.USD.EUR.SP00.A?format=csvdata",
           "ECB", "ESCB reuse policy: free, quote source, do not modify", False,
           "ECB reference rate USD per EUR, 14:15 CET, daily from 1999-01-04"),
    Source("euribor3m", "cash_eur",
           "https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR3MD_.HSTA?format=csvdata",
           "ECB", "ESCB reuse policy: free, quote source, do not modify", False,
           "Euribor 3-month, monthly average, from 1994-01 (synthetic before 1999)"),
    Source("estr", "cash_eur",
           "https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT?format=csvdata",
           "ECB", "ESCB reuse policy: free, quote source, do not modify", False,
           "euro short-term rate, daily from 2019-10-01"),
    Source("swinkels_bonds", "bond_intl", "https://ndownloader.figshare.com/files/38737083",
           "L. Swinkels, Erasmus University (figshare, doi 10.25397/eur.8152748)", "CC BY", True,
           "monthly 10-year government bond returns from yields: US 1947, DE 1972, FR 1987, UK 1970, "
           "JP 1974, AU, CA, NO, SE; .ods (needs odfpy); last row 2022-12 in the copy of 2026-12-18"),
    Source("bund10y_d", "bond_de",
           "https://api.statistiken.bundesbank.de/rest/data/BBSIS/D.I.ZAR.ZI.EUR.S1311.B.A604.R10XX.R.A.A._Z._Z.A?format=csv&lang=en",
           "Deutsche Bundesbank", "ESCB reuse policy: free, quote source, do not modify", False,
           "10-year Bund yield from the term structure, daily, values from 1997-08"),
    Source("bund10y_m", "bond_de",
           "https://api.statistiken.bundesbank.de/rest/data/BBSIS/M.I.ZAR.ZI.EUR.S1311.B.A604.R10XX.R.A.A._Z._Z.A?format=csv&lang=en",
           "Deutsche Bundesbank", "ESCB reuse policy: free, quote source, do not modify", False,
           "same, monthly, from 1972-09"),
    Source("usddem", "fx",
           "https://api.statistiken.bundesbank.de/rest/data/BBEX3/D.USD.DEM.AA.AC.000?format=csv&lang=en",
           "Deutsche Bundesbank", "ESCB reuse policy: free, quote source, do not modify", False,
           "DEM per USD, Frankfurt fixing, daily, up to 1998-12-30"),
    # Equity: Kenneth French data library (academic use, no redistribution in any form).
    Source("ff_us_daily", "equity_us",
           "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_daily_CSV.zip",
           "Kenneth R. French data library", "use as academics would; NO redistribution", False,
           "US Mkt-RF and RF, daily from 1926-07-01, percent"),
    Source("ff_europe_daily", "equity_eu",
           "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Europe_3_Factors_Daily_CSV.zip",
           "Kenneth R. French data library", "use as academics would; NO redistribution", False,
           "Developed Europe Mkt-RF in USD over the US T-bill, daily from 1990-07-02"),
    # Gold: no free licence-clean daily series found; World Bank monthly AVERAGE is the fallback.
    Source("wb_cmo_monthly", "gold",
           "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx",
           "World Bank (Pink Sheet)", "CC BY 4.0 plus World Bank dataset terms", True,
           "gold and WTI monthly AVERAGES of daily prices from 1960 (smoothed, see README); "
           "the URL changes with each monthly release"),
]}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(cache_dir: str | Path, keys: list[str] | None = None, retries: int = 3,
          timeout: int = 120) -> dict:
    """Download the registry's files into ``cache_dir`` (keep it outside the repository) and
    return a manifest {key: {url, file, bytes, sha256, fetched_utc}}. Failures are recorded,
    not raised, so one dead host does not stop the rest."""
    cache = Path(cache_dir).expanduser()
    cache.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for key in keys or list(SOURCES):
        src = SOURCES[key]
        suffix = {".xls": ".xls", "xlsx": ".xlsx", ".zip": ".zip"}.get(src.url[-4:], ".csv")
        if key == "swinkels_bonds":
            suffix = ".ods"
        out = cache / f"{key}{suffix}"
        err = None
        for i in range(retries):
            try:
                req = urllib.request.Request(src.url, headers={"User-Agent": "research-script"})
                with urllib.request.urlopen(req, timeout=timeout) as r, open(out, "wb") as f:
                    f.write(r.read())
                if out.stat().st_size > 0:
                    err = None
                    break
            except Exception as e:  # noqa: BLE001 - record, try curl, retry
                err = repr(e)
                # some hosts (FRED in run 20261218T0900) drop Python's client but serve curl
                if shutil.which("curl") and subprocess.run(
                        ["curl", "-sfL", "-m", str(timeout), "-o", str(out), src.url]).returncode == 0 \
                        and out.exists() and out.stat().st_size > 0:
                    err = None
                    break
                time.sleep(2 * (i + 1))
        entry = {"url": src.url, "file": out.name,
                 "fetched_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        if err is None and out.exists():
            entry.update(bytes=out.stat().st_size, sha256=_sha256(out))
        else:
            entry["error"] = err
        manifest[key] = entry
    return manifest


def verify(cache_dir: str | Path, manifest: dict) -> dict[str, bool]:
    """Compare cached files with a manifest's sha256 (data files may be revised upstream;
    a mismatch means 'the data changed', which a run must report)."""
    cache = Path(cache_dir).expanduser()
    return {k: (cache / v["file"]).exists() and _sha256(cache / v["file"]) == v.get("sha256")
            for k, v in manifest.items() if "sha256" in v}


# --------------------------------------------------------------------------------------------
# Parsers (return a float Series indexed by date; units as published)
# --------------------------------------------------------------------------------------------

def read_eia_xls(path: str | Path) -> pd.Series:
    """EIA 'hist_xls' daily file, sheet 'Data 1' (needs the xlrd package)."""
    df = pd.read_excel(path, sheet_name="Data 1", skiprows=2)
    df.columns = ["date", "value"]
    df = df.dropna()
    return pd.Series(df["value"].astype(float).values, index=pd.DatetimeIndex(df["date"]),
                     name=Path(path).stem).sort_index()


def read_fred_csv(path: str | Path) -> pd.Series:
    df = pd.read_csv(path)
    s = pd.to_numeric(df.iloc[:, 1], errors="coerce")   # '.' marks a missing day
    return pd.Series(s.values, index=pd.DatetimeIndex(df.iloc[:, 0]), name=Path(path).stem).dropna()


def read_ecb_csv(path: str | Path) -> pd.Series:
    df = pd.read_csv(path)
    idx = pd.PeriodIndex(df["TIME_PERIOD"], freq="M").to_timestamp(how="end").normalize() \
        if len(str(df["TIME_PERIOD"].iloc[0])) == 7 else pd.DatetimeIndex(df["TIME_PERIOD"])
    return pd.Series(df["OBS_VALUE"].astype(float).values, index=idx, name=Path(path).stem).dropna()


def read_bundesbank_csv(path: str | Path) -> pd.Series:
    """Bundesbank SDMX csv: metadata rows, then 'date,value,flags'; '.' = no value."""
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            parts = line.rstrip("\n").split(",")
            if parts and parts[0][:4].isdigit() and len(parts) > 1 and parts[1] not in (".", ""):
                rows.append((parts[0], float(parts[1])))
    d, v = zip(*rows)
    if len(d[0]) == 7:
        idx = pd.PeriodIndex(list(d), freq="M").to_timestamp(how="end").normalize()
    else:
        idx = pd.DatetimeIndex(list(d))
    return pd.Series(v, index=idx, name=Path(path).stem)


def read_french_daily(path: str | Path) -> pd.DataFrame:
    """Kenneth French daily factor csv (inside the zip). Returns decimals, not percent."""
    import io
    import zipfile
    p = Path(path)
    text = zipfile.ZipFile(p).read(zipfile.ZipFile(p).namelist()[0]).decode("latin-1") \
        if p.suffix == ".zip" else p.read_text(encoding="latin-1")
    rows = [ln for ln in text.splitlines() if ln.strip()[:8].isdigit() and len(ln.split(",")[0].strip()) == 8]
    header = next(ln for ln in text.splitlines() if "Mkt-RF" in ln)
    df = pd.read_csv(io.StringIO(header + "\n" + "\n".join(rows)), skipinitialspace=True)
    df.columns = ["date"] + [c.strip() for c in df.columns[1:]]
    df.index = pd.to_datetime(df.pop("date").astype(str).str.strip(), format="%Y%m%d")
    df = df.astype(float).replace(-99.99, np.nan) / 100.0
    return df


# --------------------------------------------------------------------------------------------
# 2. Rolls and continuous series
# --------------------------------------------------------------------------------------------

def crude_last_trade_dates(start: str, end: str, holidays=None) -> pd.DatetimeIndex:
    """NYMEX WTI last trading day per EIA's definition: 'the third business day prior to the
    25th calendar day of the month preceding the delivery month. If the 25th calendar day of
    the month is a non-business day, trading ceases on the third business day prior to the
    business day preceding the 25th calendar day.' One date per calendar month (the month in
    which the contract expires). ``holidays``: optional list of exchange holidays; without it
    only weekends are non-business days (run 20261218T0900 measured how much US federal
    holidays change: see its data/overlay_data_check.txt)."""
    hol = pd.DatetimeIndex(holidays) if holidays is not None else pd.DatetimeIndex([])
    out = []
    for m in pd.period_range(start, end, freq="M"):
        d25 = pd.Timestamp(m.year, m.month, 25)
        bdays = pd.bdate_range(d25 - pd.Timedelta(days=20), d25)
        bdays = bdays[~bdays.isin(hol)]
        anchor = d25 if d25 in bdays else bdays[bdays < d25][-1]
        before = bdays[bdays < anchor]
        out.append(before[-3])
    return pd.DatetimeIndex(out)


def roll_days_after(last_trade: pd.DatetimeIndex, index: pd.DatetimeIndex) -> pd.Series:
    """Boolean Series on ``index``: True on the first observation after each last trading
    day, i.e. the day on which the generic 'contract 1' becomes the former 'contract 2'."""
    flags = pd.Series(False, index=index)
    pos = index.searchsorted(last_trade, side="right")
    pos = pos[(pos > 0) & (pos < len(index))]
    flags.iloc[np.unique(pos)] = True
    return flags


def detect_roll_days(near: pd.Series, far: pd.Series, third: pd.Series | None = None,
                     day_window: tuple[int, int] = (1, 31)) -> pd.Series:
    """Empirical roll days without a calendar, at most one per calendar month. Score of day t:
    |c1_t - c2_{t-1}| - |c1_t - c1_{t-1}| (plus the same for c2 against c3 when ``third`` is
    given); a negative score means today's contract 1 looks like yesterday's contract 2. In each
    month the day (within ``day_window`` of day-of-month) with the lowest negative score is
    flagged. Use it to cross-check ``roll_days_after`` (holidays), not as the roll rule: when
    the c1-c2 spread is tiny the score is noise."""
    cols = {"c1": near, "c2": far} | ({"c3": third} if third is not None else {})
    df = pd.concat(cols, axis=1).dropna()
    score = (df.c1 - df.c2.shift(1)).abs() - (df.c1 - df.c1.shift(1)).abs()
    if third is not None:
        score = score + (df.c2 - df.c3.shift(1)).abs() - (df.c2 - df.c2.shift(1)).abs()
    score = score[(score.index.day >= day_window[0]) & (score.index.day <= day_window[1])].dropna()
    flags = pd.Series(False, index=df.index)
    best = score.groupby(score.index.to_period("M")).idxmin()
    best = [d for d in best if score[d] < 0]
    flags[best] = True
    return flags


def held_contract_returns(near: pd.Series, far: pd.Series, roll_flags: pd.Series,
                          roll_cost: float = 0.0) -> pd.Series:
    """Daily returns of holding the generic *contract 2* (``far``) and rolling into the new
    contract 2 when the front contract expires. On a roll day (flag True) yesterday's
    contract 2 is today's contract 1, so the day's return is near_t / far_{t-1} - 1 and the
    roll trade (sell old, buy new contract 2) costs ``roll_cost`` (fraction of notional,
    both legs together). Holding contract 2 avoids the delivery month and expiry-day
    distortions of contract 1 (e.g. the negative WTI contract 1 settlement of 2020-04-20)."""
    df = pd.concat([near, far, roll_flags.reindex(near.index).fillna(False)], axis=1,
                   keys=["c1", "c2", "roll"]).dropna(subset=["c1", "c2"])
    roll = df["roll"].astype(bool)
    r = df.c2 / df.c2.shift(1) - 1.0
    r[roll] = df.c1[roll] / df.c2.shift(1)[roll] - 1.0 - roll_cost
    return r.iloc[1:].rename("held_c2")


def back_adjust(returns: pd.Series, last_price: float = 1.0) -> pd.Series:
    """Ratio back-adjusted continuous price whose last value equals ``last_price``. Ratio
    adjustment keeps percentage returns exact and prices positive (difference adjustment can
    turn old prices negative)."""
    level = (1.0 + returns.fillna(0.0)).cumprod()
    return level / level.iloc[-1] * last_price


# --------------------------------------------------------------------------------------------
# 3. Synthetic futures excess returns (cost of carry)
# --------------------------------------------------------------------------------------------

def _per_period(rate_annual_pct: pd.Series, index: pd.DatetimeIndex, ppy: float) -> pd.Series:
    """Annual percentage rate (as published) -> simple per-period decimal, aligned with a
    one-period lag (the rate known at the start of the period earns over it)."""
    r = rate_annual_pct.reindex(index.union(rate_annual_pct.index)).ffill().reindex(index)
    return (r / 100.0 / ppy).shift(1)


def synthetic_future_excess(price: pd.Series, carry_annual_pct: pd.Series, ppy: float = 252.0
                            ) -> pd.Series:
    """Excess return of a fully collateralised future from the underlying price and the
    annual carry (in percent): F = S * exp((funding - income) * tau) implies
    dF/F = dS/S - (funding - income) dt, so pass carry = income - funding, e.g.
      * equity index (price index): dividend yield - funding rate (or use a total-return
        index with carry = -funding);
      * long EUR future in USD terms (price = USD per EUR): EUR rate - USD rate;
      * gold: lease rate - USD rate (lease rate about 0 for most of the sample)."""
    ret = price.pct_change()
    return (ret + _per_period(carry_annual_pct, price.index, ppy)).iloc[1:].rename("synthetic_excess")


def par_bond_duration(y: np.ndarray | float, m: float) -> np.ndarray | float:
    """Swinkels (2019) eq. 1: modified duration of a par bond, semi-annual coupons, y decimal."""
    return 1.0 / y * (1.0 - 1.0 / (1.0 + 0.5 * y) ** (2 * m))


def par_bond_convexity(y: np.ndarray | float, m: float) -> np.ndarray | float:
    """Swinkels (2019) eq. 2 (standard par-bond convexity)."""
    return 2.0 / y ** 2 * (1.0 - 1.0 / (1.0 + 0.5 * y) ** (2 * m)) \
        - 2.0 * m / (y * (1.0 + 0.5 * y) ** (2 * m + 1))


def bond_total_return_from_yield(yield_pct: pd.Series, maturity: float = 10.0,
                                 ppy: float = 252.0) -> pd.Series:
    """Swinkels (2019) eq. 3 on any frequency: R_t = carry(Y_{t-1}) - D*(dY) + 0.5*C*(dY)^2,
    with carry = (1+Y_{t-1})^(1/ppy) - 1 and D, C evaluated at Y_{t-1} (known at the start of
    the period, no look-ahead). A constant-maturity bond, not the cheapest-to-deliver of a
    bond future; see the run README for the size of that difference."""
    y = (yield_pct / 100.0).dropna()
    y0 = y.shift(1)
    dy = y - y0
    carry = (1.0 + y0) ** (1.0 / ppy) - 1.0
    # eqs. 1-2 divide by the yield; near zero (Bund 2016-2021) evaluate D and C at +/-1e-4
    # (both are smooth there: D -> M, C -> about 105 for M = 10)
    yd = y0.where(y0.abs() >= 1e-4, np.where(y0 < 0, -1e-4, 1e-4)).where(y0.notna())
    r = carry - par_bond_duration(yd, maturity) * dy + 0.5 * par_bond_convexity(yd, maturity) * dy ** 2
    return r.iloc[1:].rename("bond_tr")


def bond_future_excess_from_yield(yield_pct: pd.Series, funding_annual_pct: pd.Series,
                                  maturity: float = 10.0, ppy: float = 252.0) -> pd.Series:
    tr = bond_total_return_from_yield(yield_pct, maturity, ppy)
    return (tr - _per_period(funding_annual_pct, tr.index, ppy).fillna(0.0)).rename("bond_excess")


def excess_to_tr_index(excess: pd.Series, cash_annual_pct: pd.Series, ppy: float = 252.0,
                       start: float = 100.0) -> pd.Series:
    """Total-return index = cash + excess, for the harness with funded=False and
    price_is_total_return=True (the harness then charges the cash rate back)."""
    cash = _per_period(cash_annual_pct, excess.index, ppy).fillna(0.0)
    return start * (1.0 + excess.fillna(0.0) + cash).cumprod()


def quality_report(s: pd.Series, freq: str = "B", spike: float = 0.15) -> dict:
    """Coverage, gaps against a weekday calendar, stale runs and spikes for a price/yield
    series (diagnostic only; holidays count as gaps)."""
    s = s.dropna()
    if freq == "B":
        cal = pd.bdate_range(s.index[0], s.index[-1])
        missing = cal.difference(s.index)
        gaps = pd.Series(cal.isin(s.index), index=cal)
        run = (~gaps).astype(int).groupby(gaps.cumsum()).sum()
        longest = int(run.max()) if len(run) else 0
    else:
        missing, longest = pd.DatetimeIndex([]), 0
    rel = s.pct_change().abs()
    stale = int((s.diff() == 0).astype(int).groupby((s.diff() != 0).cumsum()).sum().max() or 0)
    return {"first": str(s.index[0].date()), "last": str(s.index[-1].date()), "obs": int(len(s)),
            "weekdays_missing": int(len(missing)), "longest_gap_weekdays": longest,
            "longest_unchanged_run": stale, "abs_change_over_spike": int((rel > spike).sum()),
            "min": float(s.min()), "max": float(s.max())}


def _main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[0] == "fetch":
        m = fetch(argv[1], argv[2:] or None)
        print(json.dumps(m, indent=1))
        return 0 if all("sha256" in v for v in m.values()) else 1
    if len(argv) == 3 and argv[0] == "verify":
        res = verify(argv[1], json.loads(Path(argv[2]).read_text()))
        print(json.dumps(res, indent=1))
        return 0 if all(res.values()) else 1
    if argv and argv[0] == "sources":
        print(json.dumps({k: asdict(v) for k, v in SOURCES.items()}, indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
