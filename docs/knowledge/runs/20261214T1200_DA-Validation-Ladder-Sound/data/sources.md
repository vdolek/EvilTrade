# Quote archive, run 20261214T1200 (accessed 2026-12-14)

| Row | Source | URL | Locator | Excerpt |
|-----|--------|-----|---------|---------|
| 1 | [1] | https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf | PDF p. 3 | "the most important piece of information missing from virtually all backtests published in academic journals and investment offerings is the number of trials attempted. ... a backtest where the researcher has not controlled for the extent of the search involved in his or her finding is worthless" |
| 1 | [1] | same | PDF p. 10 | "Multiple testing exercises should be carefully planned in advance, so as to avoid running an unnecessarily large number of trials." |
| 2 | [2] | https://www.davidhbailey.com/dhbpapers/backtest-pseudo.pdf | PDF p. 11, Section 3 | "if only 5 years of data are available, no more than 45 independent model configurations should be tried" ; "MinBTL should be considered a necessary, non-sufficient condition to avoid overfitting." |
| 2 | [2] | same | PDF p. 12 | "a backtest which does not report the number of trials N used to identify the selected configuration makes it impossible to assess the risk of overfitting." |
| 6 | [3] | https://ideas.repec.org/a/bla/jfinan/v54y1999i3p953-980.html | Abstract | "For 1921 to 1996, U.S. equities had the highest real return of all countries, at 4.3 percent, versus a median of 0.8 percent for other countries." |
| 7 | [5] | https://www.msci.com/documents/10199/255599/msci-acwi-index-gbp-net.pdf | p. 1 footnote; header "(NOV 30, 2026)" | "The MSCI ACWI Index was launched on Jan 01, 2001. Data prior to the launch date is back-tested test (i.e. calculations of how the index might have performed over that time period had the index existed)." |
| 8 | [6] | https://helpcentre.trading212.com/hc/en-us/articles/360007380937-What-is-the-difference-between-practice-and-real-money-accounts | article body | "Our practice mode provides unlimited free access to our diverse portfolio of instruments. It allows you to practice trading and investing with a virtual fund limit of $50,000." |
| 9 | [7] | https://docs.trading212.com/api | API Environments | "Paper Trading (Demo): https://demo.trading212.com/api/v0 ... You can test your applications extensively in the paper trading environment without risking real funds before moving to live trading." ; "The API described here is enabled and usable only for Invest and Stocks ISA account types." |
| 10 | [8] | https://www.legislation.gov.uk/eur/2017/589/chapter/II/adopted | Art. 9(1) | "An investment firm shall annually perform a self-assessment and validation process and on the basis of that process issue a validation report." |
| 10 | [8] | same | Art. 10 | "an investment firm shall test that its algorithmic trading systems and the procedures and controls referred to in Articles 12 to 18 can withstand increased order flows or market stresses." |
| 10 | [8] | same | Art. 11(1) | "An investment firm shall ensure that any proposed material change to the production environment related to algorithmic trading is preceded by a review of that change by a person designated by senior management of the investment firm." |
| 3 | own | `data/trial_register.md` | table | 26 candidate rules |
| 4, 5 | own | `data/dsr_overlay.txt` | rows US, US 2007+, summary lines | "US vol-matched ... t=+1.69 ... PSR(0)=0.941"; "vol-matched: samples 22, t-stats > 2: 0" |
| 11 | own | `data/switch_windows.txt` | 12-month windows | "0 switches 32.1%" (US), "25.1%" (Developed 2010+) |
| 12 | own | `data/operator_power.txt` | (a), (b) | "1 year of real switches (1.5) 86.4 %"; "12 monthly drills 22.1 %" |
| 13 | own | code of runs 12/1500, 13/0300, 14/0900 | lines in README row 13 | `p = months[i - 1]` ... `sig_idx[p] > sum(... range(i - 10, i)) / 10` |
