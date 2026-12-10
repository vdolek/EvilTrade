# Decisions

What the research has to decide, what the user has already decided, and what is still waiting
for the user. The 21:00 review run keeps this file up to date. The 00:00 planning run uses it
to choose topics.

_Last updated: 2026-12-09 (initial version, no research yet)._

## User constraints

Stated by the user (Martin). Runs treat these as fixed. Only record here what the user
actually said, with the date.

| Date | Constraint |
|------|------------|
| 2026-12-09 | Natural person (FO), tax resident in the Czech Republic. |
| 2026-12-09 | Test capital 1 000 to 5 000 CZK, to check that the approach works before risking more. |
| 2026-12-09 | If the bot earns trust, the account grows to about 50 000 CZK, at most 100 000 CZK. |
| 2026-12-09 | Markets and products are open; the user wants advice. |
| 2026-12-09 | Horizon: leans intraday "for the dynamics", but the research decides. |
| 2026-12-09 | Long-term viability. No gambling. |
| 2026-12-09 | The research must give the most realistic answer. It may conclude that active trading does not pay for this user, and may recommend a different strategy, including automated passive or low-frequency investing. |
| 2026-12-09 | Open goals: pick a platform where fees do not eat the account; decide between a purely analytical algorithm, AI, or a combination. |
| 2026-12-09 | The repository stays public for now. Nothing secret or personal goes into it. |
| 2026-12-10 | Among the other goals, the research must give the knowledge to estimate approximately the return over time for different strategies and different starting account sizes (see `BENCHMARK.md`, "Return over time"). |

## Key decisions

Status: `open` (no leading option), `tentative` (leading option, evidence still thin),
`decided` (evidence at least medium and stable, or the user decided).

| ID | Decision | Status | Leading option | Confidence | Supporting runs |
|----|----------|--------|----------------|------------|-----------------|
| D1 | Go / no-go: active trading bot, or automated passive / low-frequency investing, or nothing | open | | | |
| D2 | Market and product (shares, ETFs, futures, CFDs, FX, crypto, ...) | open | | | |
| D3 | Horizon (intraday, swing, position, passive) | open | | | |
| D4 | Platform / broker, for the test account and for the scaled account | open | | | |
| D5 | Strategy type: rule-based, statistical, ML, LLM, or a hybrid | open | | | |
| D6 | Validation protocol: what the 1 000 to 5 000 CZK test has to show, kill criteria, when to scale | open | | | |
| D7 | Tax and legal setup for a Czech natural person | open | | | |

## Questions for the user

Decisions that only the user can make. The review run adds them and repeats the open ones in
the daily summary. Answers are recorded with their date.

| ID | Asked | Question | Answer |
|----|-------|----------|--------|
| | | _None yet._ | |

## End-of-research criteria

The review run recommends ending the research phase (see PROTOCOL.md, weekly checkpoint) when
all of these hold:

1. D1 to D7 are each `tentative` or `decided` with at least medium confidence.
2. Every leading option has survived at least one devil's-advocate run.
3. Two consecutive days of runs did not change any leading option.
4. No open P1 question remains in `open-questions.md`.
5. The "Return over time" table in `BENCHMARK.md` has a row, with at least low confidence, for
   the leading option of D1 and for every strategy still under consideration.

The user decides whether the phase actually ends.
