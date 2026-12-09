# Research protocol

Rules that every scheduled run follows. The scheduled task prompts repeat the essentials;
this file is the reference when in doubt.

## Daily schedule (Europe/Prague)

| Time  | Run | Output folder |
|-------|-----|---------------|
| 00:00 | Planning: pick 6 topics for the day | `runs/YYYYMMDDT0000_Daily-Plan/` |
| 03:00, 06:00, 09:00, 12:00, 15:00, 18:00 | Deep research on the topic assigned to that slot | `runs/YYYYMMDDTHH00_<Topic-Name>/` |
| 21:00 | Review, fix important issues, update INDEX.md and open-questions.md, Czech summary to the user | `runs/YYYYMMDDT2100_Daily-Review/` |

Each run is a fresh session and commits directly to `master` of `vdolek/EvilTrade`.
`YYYYMMDD` is the calendar date in Europe/Prague and `HH00` is the scheduled slot, even if
the run starts a few minutes late.

## Daily plan format

`runs/YYYYMMDDT0000_Daily-Plan/README.md` contains a table with one row per slot:

| Slot | Folder name | Pillar | Topic / research question | Devil's advocate |
|------|-------------|--------|---------------------------|------------------|
| 03:00 | `YYYYMMDDT0300_Short-Name` | ... | ... | no |

Research runs find their row by slot and use the folder name from the table. At least one
row per day is a devil's-advocate run that tries to disprove a current conclusion in INDEX.md.

## Pillars (rotate)

1. Platforms and fees
2. Markets and products
3. Strategies (rule-based, statistical, ML, LLM)
4. Risk management
5. Backtesting and data
6. CZ regulation and taxes (natural person)
7. Infrastructure

## Research rules

- Trusted sources only: peer-reviewed or working papers (SSRN, NBER, arXiv from known
  authors), regulators (CNB, ESMA, SEC, FCA, Czech Financial Administration), official
  broker and exchange documentation and price lists, Czech law (zakonyprolidi.cz), reputable
  books. No forums, social media, influencers or affiliate "best broker" sites.
- Every claim has a link and a confidence level: **high** (multiple independent strong
  sources or primary source), **medium** (one strong source or consistent indirect
  evidence), **low** (weak or conflicting evidence, or inference).
- Look at each topic from several perspectives and state the strongest counter-arguments.
- Every strategy is compared against buy-and-hold of a broad index ETF after fees,
  spreads, FX costs and Czech taxes, for a 1 000 to 5 000 CZK account and for a larger one.
- No gambling: no martingale, no unhedged leverage as a core strategy, no "get rich" claims.
- Mark prices, fees and legal rules with the date they were checked.

## Run README template

```
# <Title>

- Run: YYYYMMDDTHHMM_Name
- Pillar: ...
- Question: ...
- Devil's advocate: yes/no

## Summary
3 to 7 bullet conclusions, each with confidence.

## Findings
Detailed findings, each claim with [source](link) and (confidence: high/medium/low).

## Counter-arguments and limitations

## Implications for EvilTrade
What this means for the bot and for the benchmark comparison.

## New open questions

## Sources
Numbered list: title, author/publisher, date, link, date accessed.
```

## Who edits what

- Research runs write only their own run folder. They do not edit INDEX.md or
  open-questions.md; they list new questions in their README.
- The planning run writes only the plan folder.
- The review run may fix important errors anywhere, and is the only run that updates
  INDEX.md and open-questions.md.

## Git

Before pushing: `git pull --rebase origin master`, then `git push origin master`. Retry on
network errors. Never force-push.
