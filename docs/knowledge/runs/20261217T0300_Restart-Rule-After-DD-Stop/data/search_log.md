# Search log, run 20261217T0300_Restart-Rule-After-DD-Stop

All accessed 2026-12-17 (Europe/Prague). "Used" = cited in the README; "rejected" = not cited, with the reason.

| # | Query or URL | What it returned | Used / rejected, why |
|---|--------------|------------------|----------------------|
| 1 | Data: French library daily factors zip, Developed 3 factors zip (fetch_inputs.sh) | CSV through 2026-10-30 (daily) and 2026-10 (developed) | used [2], [3] |
| 2 | Data: MSCI ACWI NETR EUR end-of-month levels (app2.msci.com endpoint, as run 20261216T1800) | JSON 2000-12 to 2026-11 | used [4] |
| 3 | Data: ECB EXR M.CZK.EUR.SP00.E | CSV monthly averages | used [5] |
| 4 | WebSearch "Klement Assessing stop-loss and re-entry strategies Journal of Trading" | only secondary summaries (CXO Advisory, Stockopedia, CFA blog) | rejected: secondary blog summaries (PROTOCOL 4.1); original paper is a lead not accessed |
| 5 | WebSearch "Grossman Zhou 1993 Optimal investment strategies for controlling drawdowns" | EconPapers, IDEAS records; Klass and Nowicki 2005 | used [7], [8] (abstracts opened with curl) |
| 6 | WebSearch "CPPI cash-lock risk portfolio insurance drawdown" | Gaspar and Sousa (J. Investment Strategies), Mancinelli review | used [9] (abstract); Mancinelli rejected (review in a departmental annals, adds nothing for the decision) |
| 7 | WebSearch (counter-evidence) "stop-loss rule re-entry whipsaw underperform buy-and-hold equity index" | Kaminski-Lo MIT PDF, Thomakos-Yahlomi IMFI 2018, Lund student thesis | Kaminski-Lo: PDF returned an anti-bot HTML page, used the published abstract instead [6]; Thomakos-Yahlomi: page not reachable from the container (lead); Lund thesis rejected (student thesis, single stocks) |
| 8 | curl dspace.mit.edu Kaminski-Lo PDF (with and without browser user agent) | HTML challenge page, not the PDF | not accessible this run (run 20261214T1800 had full text; its reviewed quote is referred to) |
| 9 | curl econpapers RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254 | abstract of the JFM article | used [6] |
| 10 | WebSearch "Lo Remorov Stop-loss strategies with serial correlation ..." | econbiz, MIT DSpace, bibliographic mirrors | econbiz returned an anti-bot page; econpapers handle guess 404; not cited (run 20261214T1800 covered it, reviewed) |
| 11 | WebSearch "Han Zhou Zhu Taming momentum crashes" | forum copy, blogs, econbiz | rejected: forum copy and blogs not allowed; econbiz anti-bot page; topic is stock momentum, not index exposure |
| 12 | WebSearch "Zakamulin moving average market timing out-of-sample real-life" | Springer JAM 2014 (JS challenge), IRF 2018 on EconPapers | used [11] (IRF 2018 abstract); JAM 2014 not accessible |
| 13 | WebSearch (counter-evidence) "drawdown control strategy reduces long-term return ... maximum drawdown constraint cost empirical" | Nystrup, Boyd, Lindström, Madsen (Annals of OR 2019); Yu, Xie, Xu 2014; EDHEC | used [10] (author page abstract, strongest counter-evidence); others rejected (not opened, abstract snippets only) |
| 14 | WebSearch (counter-evidence) "stop-loss and re-entry rules equity index improve returns reduce drawdown evidence" | Thomakos-Yahlomi IMFI 2018, arXiv 1609.00869 (Zambelli, hourly FX), blogs | IMFI page not reachable (curl 000): lead; arXiv rejected (hourly strategy threshold choice, not index re-entry); blogs rejected |
| 15 | French data library factor description page | definition of Rm-Rf universe | used [2] locator |
| 16 | Self-check counter-search: see README Self-check (WebSearch "time-based re-entry after stop-loss improves returns equity index peer-reviewed") | see README | see README |
