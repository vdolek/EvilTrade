# EvilTrade

EvilTrade is a private research project on automated trading.

## Phases

1. **Research (finished 2026-12-21).** Result: no automated strategy beats a buy-and-hold index ETF for this investor after costs and Czech tax; see [`docs/knowledge/CONCLUSION.md`](docs/knowledge/CONCLUSION.md). A scheduled series of research runs builds a knowledge base on
   automated trading: platforms and fees, markets and products, strategies (rule-based,
   statistical, ML/AI), risk management, backtesting and data, Czech regulation and taxes,
   and infrastructure. Every finding cites its sources. A buy-and-hold index ETF is the
   benchmark that any strategy has to beat after costs. The research may also conclude that
   active trading does not pay and recommend a different approach.
2. **Trading bot (not pursued).** Dropped by the owner's decision on 2026-12-21 (direction A). Original plan: Based on the conclusions, build and test a bot that trades or
   invests automatically, starting with a small live account.

## Repository layout

```
docs/knowledge/
  CONCLUSION.md       Final report of the research phase (scientific article)
  CONCLUSION.cs.md    Czech translation of the final report
  CONCLUSION.pdf, CONCLUSION.cs.pdf   Both versions typeset as PDF/A
  PROTOCOL.md         Rules for the scheduled research runs (single source of truth)
  DECISIONS.md        User constraints, key decisions and their status
  BENCHMARK.md        Standard benchmark and cost model
  INDEX.md            Living summary of reviewed conclusions
  open-questions.md   Backlog of questions for future runs
  tools/benchmark.py  Cost-model calculator used by the runs
  runs/               One folder per research run
    YYYYMMDDTHHMM_Name/
      README.md       Findings and sources
      data/           Optional supporting data
```

Run folders are named by date (Europe/Prague), scheduled slot and a short title, for example
`20261210T0300_Fee-Comparison`.

## Disclaimer

Nothing in this repository is financial advice. Trading involves risk of loss.

## License

Proprietary, all rights reserved. See [LICENSE.txt](LICENSE.txt).
