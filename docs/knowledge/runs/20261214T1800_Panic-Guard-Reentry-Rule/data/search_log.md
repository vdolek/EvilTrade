# Search log, run 20261214T1800_Panic-Guard-Reentry-Rule

All accesses on 2026-12-14 (Europe/Prague evening). "Used" = cited in Key findings or Analysis.

| # | Query or URL | Returned | Decision |
|---|--------------|----------|----------|
| 1 | Repository: runs 20261213T1200 (README, data/panic_vs_overlay.txt), 20261214T0900 (fetch_data.sh, long_sample_overlay.py), DECISIONS.md, open-questions.md Inbox | Prior panic backtest on MSCI ACWI in CZK; long-sample data pipeline; user's direction change and U-11 answer (Inbox / project memory) | Used as starting point; reviewed run 13/1200 cited as such, unreviewed 14/0900 only for data pipeline |
| 2 | fetch_data.sh of run 20261214T0900 -> Kenneth French Data Library (F-F_Research_Data_Factors, Developed_3_Factors, F-F_International_Countries) | US 1926-07..2026-10, developed 1990-07.., 21 countries 1975.. (Malaysia ends 2001) | Used: input of own simulation [3] |
| 3 | WebSearch "Kaminski Lo When do stop-loss rules stop losses Journal of Financial Markets" | EconPapers record, DSpace@MIT handle 1721.1/114876 | Used: opened DSpace PDF (via REST bitstream; the old /bitstream/ URL returns HTML) [4] |
| 4 | WebSearch "Thaler Benartzi Save More Tomorrow JPE 2004 pdf" | EconPapers record with abstract; no free full text | Used: abstract only [7] |
| 5 | WebSearch "Hoffmann Post Pennings Individual investor perceptions ... JBF" | EconPapers, Netspar WP, typeset.io copy | Used: EconPapers abstract [9]; third-party copies rejected |
| 6 | DSpace@MIT handle 1721.1/141712 (Elkind et al. 2022) | Authors' accepted manuscript PDF | Used [5] (re-opened; first used by run 13/1200) |
| 7 | WebSearch "Lo Remorov Stop-loss strategies with serial correlation, regime switching, and transaction costs dspace" | JFM 2017 record (paywalled), DSpace 1721.1/107017, CXO Advisory, bohrium | DSpace item turned out to be Remorov's MIT PhD thesis (2016) containing the paper's chapter: used [6]. CXO Advisory and bohrium rejected (not allowed / aggregator) |
| 8 | WebSearch "Ashraf Karlan Yin Tying Odysseus to the Mast ... pdf" | EconPapers record with abstract; Scribd copy | Used abstract [8]; Scribd rejected (unverified third-party copy) |
| 9 | WebSearch "Karlan McConnell Mullainathan Zinman Getting to the Top of Mind reminders" | EconPapers NBER w16205, Management Science 62(12) 2016 | Used abstract [10] |
| 10 | zakonyprolidi.cz/cs/1992-586 (Income Tax Act, consolidated version 01.08.2026 - 31.12.2026, version 157) | Raw HTML, s. 4(1)(t) and (u) read | Used [2] |
| 11 | Counter-evidence: WebSearch "commitment device demand low or people avoid commitment savings ... Beshears early withdrawal penalty" | Beshears et al. experiment (more demand for stricter accounts); UCD WP 19/21 (overdemand of commitment in the lab) | Not opened in full; recorded as leads. The UCD result (people overestimate their demand for commitment) is a mild counter-argument mentioned in Analysis without a Key findings row |
| 12 | Counter-evidence: WebSearch "investors who sold stocks 2008 crisis returned to stock market later evidence ..." | Motley Fool, KSL news (Fidelity figures second-hand), NBER w22209 (Hoopes et al., who sells), Richmond Fed summary | Motley Fool, KSL rejected (not allowed / second-hand). NBER w22209 is about who sells, not re-entry: lead only |
| 13 | tools/benchmark.py --grid --round-trips 1; --project --strategy-returns 0.07 0.06 0.022 --round-trips 1 | data/benchmark_runs.txt | Used |
| 14 | Self-check counter-evidence: WebSearch "missing best days market timing re-entry cost after crash peer-reviewed" | see README Self-check | Recorded in Self-check |
