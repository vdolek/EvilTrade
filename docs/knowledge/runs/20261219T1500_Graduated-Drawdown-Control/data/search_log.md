# Search log, run 20261219T1500_Graduated-Drawdown-Control (2026-12-19)

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | `../../20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh` (French daily, Developed 3 factors, MSCI ACWI NETR EUR, ECB CZK/EUR) | 4 files, sha256 identical to that run's `inputs.sha256` | used: inputs of `graduated.py` [2], [3] |
| 2 | WebSearch "CPPI empirical performance versus buy and hold equity long sample" | Essex WP (Constantinou and Khuman), Baltic J. Econ. Studies 2016, Dutch MSc thesis, Oliva 2023 | Essex and Baltic opened (#7, #8); thesis rejected (student thesis, not a trusted source) |
| 3 | WebSearch "Grossman Zhou 1993 optimal investment strategies controlling drawdowns" | EconPapers record, Klass and Nowicki (2005) | both opened [4], [5] |
| 4 | WebSearch "drawdown control strategy outperforms buy and hold out of sample portfolio insurance time-invariant TIPP" (**opposite answer**) | Nystrup, Boyd, Lindström, Madsen (2019); Lombard Odier white paper; Emerald 2013 risk-based allocation | Nystrup opened in full [6] (author's copy on Stanford page); Lombard Odier rejected (asset-manager marketing); Emerald 2013 not opened (multi-asset optimiser, not an exposure rule on one index) |
| 5 | https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276 | abstract | used [4] |
| 6 | https://ideas.repec.org/a/eee/stapro/v74y2005i3p245-252.html | abstract | used [5] |
| 7 | https://repository.essex.ac.uk/10042/ | abstract | used [8] |
| 8 | https://web.stanford.edu/~boyd/papers/pdf/multiperiod_portfolio_drawdown.pdf | full text (author's personal copy of Annals of OR 282, 2019) | used [6] |
| 9 | https://ideas.repec.org/a/eee/jbfina/v33y2009i2p272-280.html | abstract | used [7] |
| 10 | https://econpapers.repec.org/RePEc:eee:dyncon:v:16:y:1992:i:3-4:p:403-426 (Black and Perold 1992) | record without abstract | rejected: nothing to quote |
| 11 | https://ideas.repec.org/a/spr/finsto/v9y2005i1p49-82.html | 404 | rejected (wrong guess of a handle) |
| 12 | WebSearch "Report of the Presidential Task Force on Market Mechanisms 1988 portfolio insurance ..." | SEC Historical Society PDF, Yale EliScholar | both downloads returned HTML, not the PDF: not accessible (lead) |
| 13 | DirectCase get_law 586/1992 Sb. § 4(1)(u) | refused (plan rate limit) | replaced by zakonyprolidi.cz |
| 14 | https://www.zakonyprolidi.cz/cs/1992-586 | consolidated text, "Aktuální znění 01.08.2026 - 31.12.2026 (verze 157)" | used [9] |
| 15 | WebSearch "Cvitanic Karatzas On portfolio optimization under drawdown constraints abstract" | typeset.io copy, UPenn course copy of Chekhlov et al. | rejected: third-party copies; theory adds nothing beyond [4]; Chekhlov et al. (opened, UPenn copy) is portfolio selection under CDaR, not an exposure rule; not used |
| 16 | WebSearch "portfolio insurance CPPI outperforms buy-and-hold historical returns journal evidence higher return" (**opposite answer**) | Baltic J. Econ. Studies (Khokhlov 2016), SEE Monte Carlo study (hrcak), Dutch thesis | Khokhlov opened [10] as the strongest pro-CPPI item; SEE study not opened (simulation, pro buy and hold anyway) |
| 17 | https://ideas.repec.org/a/bal/journl/2256-074220162320.html | abstract | used [10], capped low (2007-2015 ETF sample, Monte Carlo resampling, single author outside academia) |
| 18 | Self-check re-opens of [4], [6], [7] | see README Self-check | confirmed |
| 19 | WebSearch "drawdown floor strategy long run return cost equity premium lost cash lock-in" (**extra counter-evidence, self-check**) | see README Self-check | see README |
