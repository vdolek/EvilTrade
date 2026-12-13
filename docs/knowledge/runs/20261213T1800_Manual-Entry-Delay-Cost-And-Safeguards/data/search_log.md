# Search log, run 20261213T1800

All accesses on 2026-12-13 (Prague). "curl" = raw page or PDF fetched and read as text (pdftotext
or tag-stripped HTML); numbers and quotes come only from those raw texts.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | MSCI indexmaster service, ACWI 892400 NETR EUR, `data_frequency=DAILY` (curl) | 6 771 daily levels 2000-12-29 to 2026-12-11 | used [1]: daily index for the delay backtest |
| 2 | Same, ACWI STRD EUR daily from 1997 | 7 292 levels from 1998-12-31 | used [1]: splice before 2001 (price + average daily dividend gap) |
| 3 | Same, MSCI World 990100 NETR EUR daily | 6 771 levels from 2000-12-29 | used [1]: robustness index |
| 4 | ECB data API EXR D.CZK.EUR.SP00.A; FM Euribor 1M; Eurostat irt_st_m CZ 1M (curl) | daily FX, monthly rates | used [2], [3]: CZK conversion and cash legs |
| 5 | WebSearch "McConnell Xu Equity returns at the turn of the month FAJ" | FAJ 2008 record; CFA page paywalled; core.ac.uk and Purdue copies behind a Cloudflare challenge | used [4] via ideas.repec.org abstract page (curl) |
| 6 | WebSearch "Sicherman Loewenstein Seppi Utkus Financial Attention RFS ostrich" | RFS 2016; NBER conference PDF failed (proxy closed the tunnel) | used [5] via EconPapers abstract (curl) and CMU press release (curl, figure cross-check only) |
| 7 | WebSearch "Karlan ... Getting to the top of mind reminders" | Management Science 2016; NBER PDF 403 | used [6] via EconPapers abstract (curl); Kellogg page has no numbers |
| 8 | WebSearch "rebalance timing luck Hoffstein Faber Braun trend following" | Newfound research page, blog (Cloudflare), practitioner blogs | used [7] (Newfound research page, abstracts, curl); practitioner blogs (piinghel, nitingupta2, advisoranalyst) rejected: not trusted sources |
| 9 | WebSearch "Clare Seaton Smith Thomas Breaking into the blackbox ..." | City Research Online accepted manuscript | used [8] (full text, curl + pdftotext); Scribd copy rejected |
| 10 | WebSearch (counter-evidence) "moving average timing rule execution lag delay days performance sensitivity peer-reviewed" | Glabadanidis 2015 book chapter (no access), an Erasmus master thesis, Zakamulin SSRN, Ilomäki et al. | rejected: thesis is not a trusted source; chapter and SSRN not accessible (SSRN 403 from this container); listed as leads |
| 11 | WebSearch (counter-evidence) "trend following signal implementation delay cost time-series momentum execution lag days returns decay" | Moskowitz, Ooi, Pedersen JFE (persistence 1 to 12 months); impact-decay and theses | no study quantifying a 1 to 5 day lag found; ideas.repec page for MOP 2012 returned an error page (curl), lead only |
| 12 | WebSearch "turn-of-the-month effect international evidence recent decades" | Kunkel et al. 2003, Sharma and Narayan 2014, theses | Sharma and Narayan abstract opened (curl), rejected (firm-level, NYSE, no magnitude); replaced by own check on ACWI data (`turn_of_month.py`) |
| 13 | WebSearch "Trading 212 help centre price alerts" | official help-centre article; dailystar.com.lb and community posts | used [9] (official page, curl); third-party guides and community rejected |
| 14 | WebSearch "Trading 212 market order placed outside market hours executed when market opens" | community posts, a UK blog, Trading 212 Order Execution Policy PDF | used [10] (policy PDF 08.10.2026, curl); community and blog rejected; help-centre order-types article not found (article 360007011838 returned "page doesn't exist") |
| 15 | WebSearch "Ancker 2017 alert fatigue BMC" | BMC article (client challenge), PubMed | used [11] via PubMed E-utilities abstract (curl); secondary for this domain (medicine) |
| 16 | Own calculation `delay_backtest.py` (ACWI EUR, ACWI CZK, World EUR) | see `delay_*.txt` | used; trial count below |
| 17 | Own calculation `turn_of_month.py` | `turn_of_month.txt` | used |
| 18 | `tools/benchmark.py --grid`, `--project` | `grid_overlay_app_orders.txt`, `projection_overlay_manual_delay.txt` | used |
| 19 | Self-check counter-evidence search: "investors fail to execute planned trades inattention delay cost retail investor inertia evidence" | inertia literature (Madrian and Shea QJE 2001, institutional inaction papers, NYSE survey quoted in a thesis) | used [12] (ideas.repec abstract, curl); HHS page had no abstract text; others not opened. Nothing found showing large costs of a few days of delay for monthly rules |

## Trial count (for Q-055)

Rules 2 (SMA10, TSMOM12) × lags 7 (0, 1, 2, 3, 5, 10, 21) × data variants 3 (ACWI EUR, ACWI
CZK, World EUR) × periods 5 = 210 reported cells, plus 3 daily-rule bands × 5 periods × 3
variants. Nothing was tuned; all variants are reported in `data/`. With about 40 effective
independent tests (lags and rules, periods overlap), a |t| of about 3 is needed before any single
cell is read as more than noise.
