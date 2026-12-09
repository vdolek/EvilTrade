# EvilTrade

EvilTrade is a private research project on automated trading.

## Phases

1. **Research (current).** A scheduled series of research runs builds a knowledge base on
   automated trading: platforms and fees, markets and products, strategies (rule-based,
   statistical, ML/AI), risk management, backtesting and data, Czech regulation and taxes,
   and infrastructure. Every finding cites its sources. A buy-and-hold index ETF is the
   benchmark that any strategy has to beat after costs.
2. **Trading bot (later).** Based on the conclusions, build and test a bot that trades
   automatically, starting with a small live account.

## Repository layout

```
docs/knowledge/
  INDEX.md            Living summary of current conclusions
  PROTOCOL.md         Rules and schedule for the research runs
  open-questions.md   Backlog of questions for future runs
  runs/               One folder per research run
    YYYYMMDDTHHMM_Name/
      README.md       Findings and sources
      data/           Optional supporting data
```

Run folders are named by their start time (Europe/Prague) and a short title, for example
`20261210T0300_Fee-Comparison`.

## Disclaimer

Nothing in this repository is financial advice. Trading involves risk of loss.

## License

Proprietary, all rights reserved. See [LICENSE.txt](LICENSE.txt).
