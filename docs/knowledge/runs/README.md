# Research runs

One folder per run, named `YYYYMMDDTHHMM_Name`: the date in Europe/Prague, the scheduled slot
and a short title, for example `20261210T0300_Fee-Comparison`.

Each folder contains:

- `README.md`: the findings, with a source, a locator and a confidence level for every claim.
  Its `Status` line shows where the run is: `in progress`, `complete` (waiting for review),
  `reviewed` or `failed`.
- `data/` (optional): supporting data, calculations or charts.

The rules and templates are in [../PROTOCOL.md](../PROTOCOL.md).
