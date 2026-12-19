# Quote archive, run 20261219T1500_Graduated-Drawdown-Control

All accessed 2026-12-19. Own-calculation rows quote the output line of `graduated.txt`, `grid.txt` or `projection.txt`.

**[1] Own calculation** (`graduated.py` → `graduated.txt`)
- #1 / #2 / #3 / #4 (10-year windows; columns: median ratio | p10 | share ≥1 | worst DD | p5 DD | share DD<−20 % | share DD<−25 % | mean exposure | units traded/yr | share ending locked):
  - US daily in-sample: `R2-1 | 0.830 | 0.517 | 16.3% | -44.9% | ... | 0.27 | 77.0%`; `G3 | 0.712 | 0.565 | ... | -21.4% |`; `G5 | 0.823 | 0.681 | 20.2% | -23.2% | -22.9% | 22.8% | 0.0% | 0.64 | 1.53 | 13.2%`; `G5-1 | 0.820 | 0.733 | 17.1% | -31.8% | -30.2% | 51.1% | 26.3% | 0.70 | 1.75 | 13.0%`; `G10-1 | 0.916 | 0.731 | 23.9% | -34.4% |`
  - US daily hold-out: `R2-1 | 0.500 | 0.367 |`; `G3 | 0.516 | 0.475 | 0.0% | -16.3% |`; `G5 | 0.450 | 0.412 | 0.0% | -21.0% | ... | 1.67 | 41.5%`; `G5-1 | 0.593 | 0.555 | 0.0% | -21.9% | ... | 2.33 | 2.4%`; `G10-1 | 0.728 | 0.612 | 0.0% | -27.2% |`
  - Developed monthly: `R2-1 | 0.712 | 0.532 | 9.1% | -43.8% |`; `G3 | 0.717 | ... | -18.6% |`; `G5 | 0.761 | 0.644 | 12.6% | -20.0% | ... | 0.69 | 14.2%`; `G5-1 | 0.910 | 0.678 | 30.0% | -29.5% | ... | 0.89 | 8.8%`; `G10-1 | 0.847 | 0.689 | 14.2% | -35.0% |`
  - MSCI ACWI net in CZK monthly: `R2-1 | 0.999 | 0.999 | 43.8% | -30.9% | ... | 0.11 | 9.4%`; `G3 | 0.754 | ... | -17.4% |`; `G5 | 0.858 | 0.797 | 41.7% | -19.5% | ... | 0.72 | 0.0%`; `G5-1 | 0.867 | 0.797 | 44.8% | -20.6% | ... | 0.77 | 0.0%`; `G10-1 | 0.943 | 0.869 | 46.9% | -24.0% |`
  - US monthly rebalancing check: `G3 | 0.695 | 0.542 | 12.8% | -19.9% |`; `G5 | 0.804 | 0.551 | 13.5% | -29.2% |`
  - G10 (pure ratchet) share ending locked: 27.1 % / 41.5 % / 51.1 % / 0.0 % (US in-sample / hold-out / developed / ACWI CZK).
- #5 Full path US daily 2016-01-04 to 2026-10-30: `BH | 14.75% | -34.2%`; `R2-1 | 3.92% | -27.5% | 0.37 | 0.28 | True | 0.342`; `G3 | 7.46% | -16.3%`; `G5 | 6.29% | -21.0%`; `G5-1 | 9.15% | -21.9% | 0.78 | 2.34 | False | 0.582`; `G10-1 | 10.65% | -27.2% | 0.86 | 0.96 | False | 0.674`.
- #6 After Czech tax, US daily 2010-01-04 to 2026-10-30: `BH | 14.10% | 14.09% | 0.000 | 1.000`; `R2-1 | 6.31% | 6.27% | 0.007 | 0.303`; `G5-1 | 8.24% | 7.02% | 0.394 | 0.341`; `G10-1 | 7.98% | 7.54% | 0.208 | 0.370`.
  MSCI ACWI CZK 2001-01-31 to 2026-11-30: `BH | 5.08% | 5.07% | 0.000 | 1.000`; `R2-1 | 1.65% | 1.65% | 0.000 | 0.423`; `G5-1 | 5.95% | 5.28% | 0.407 | 1.052`; `G10-1 | 6.74% | 6.52% | 0.230 | 1.427`.
  MSCI ACWI CZK 2010-01-31 to 2026-11-30: `BH | 11.18% | 11.17% | 0.000 | 1.000`; `R2-1 | 11.18% | 11.17% | 0.000 | 1.000`; `G5-1 | 9.08% | 8.27% | 0.363 | 0.639`; `G10-1 | 10.06% | 9.98% | 0.055 | 0.833`.
- #15 `grid.txt`, 7 % scenario, 3 years, 500 000 CZK, 1 trip a year: `500000 1 608002.41 6.74% 0.04% 8.09% 809.1 8.62%`. `projection.txt`: `500000 10 5.5% 1 783392 4.59% 966791 6.82% -183399`.

**[2]** Kenneth R. French Data Library (F-F Research Data Factors daily; Developed 3 Factors monthly), sha256 `f163a4c7…dab1`, `d8da08a7…be98a30` (identical to run 20261217T0300 `inputs.sha256`). Last daily row `20261030`.

**[3]** MSCI ACWI NETR EUR end-of-month levels (index code 892400) and ECB EXR M.CZK.EUR.SP00.E, sha256 `cd19d013…bdf`, `0d6cba5b…d70` (identical to run 20261217T0300).

**[4]** Grossman and Zhou (1993), https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276, Abstract:
> "the optimal policy involves an investment in risky assets at time t in proportion to the “surplus”Wt ‐ αMt." ... "It can be shown that at Wt=Mt, αMt is expected to grow at a faster rate than Wt, and therefore the investment in the risky asset can be expected to fall."

**[5]** Klass and Nowicki (2005), https://ideas.repec.org/a/eee/stapro/v74y2005i3p245-252.html, Abstract:
> "In this paper we show that the strategy proposed in Grossman and Zhou does not retain its optimal long-run growth property when generalized to the discrete-time setting."

**[6]** Nystrup, Boyd, Lindström and Madsen (2019), Annals of Operations Research 282:245–271, author's copy https://web.stanford.edu/~boyd/papers/pdf/multiperiod_portfolio_drawdown.pdf
- Section 2.4 (journal p. 251, PDF p. 7): "If the drawdown gets too close to the limit, it can be impossible to escape it (depending on the risk-free rate). The lower the drawdown limit D max and initial risk-aversion parameter γ0 , the larger the risk of getting trapped at the limit. In practice, a portfolio manager that gets trapped at a drawdown limit will need to contact the client or the board to get a new limit—or a dismissal."
- Section 4.4 (journal p. 266, PDF p. 22): "Drawdown control simply leads to a higher average risk aversion." ... "Drawdown control is more sensitive to the allocation-update frequency, since optimal drawdown control requires continuous trading. Yet, daily allocation updates are sufficient for it to work for reasonable values of γ0 and D max ."
- Abstract: "By adjusting the risk aversion based on realized drawdown, it successfully controls drawdowns with little or no sacrifice of mean–variance efficiency. Using leverage it is possible to further increase the return without increasing the maximum drawdown."

**[7]** Annaert, Van Osselaer and Verstraete (2009), Journal of Banking & Finance 33(2) 272-280, https://ideas.repec.org/a/eee/jbfina/v33y2009i2p272-280.html, Abstract:
> "We find that, even though a buy-and-hold strategy generates higher average excess returns, it does not stochastically dominate the portfolio insurance strategies, nor vice versa." ... "daily-rebalanced synthetic put and CPPI strategies dominate their counterparts with less frequent rebalancing."

**[8]** Constantinou and Khuman (2009), Essex Finance Discussion Paper 09-03, https://repository.essex.ac.uk/10042/, Abstract:
> "The CPPI’s performance against these simple strategies is found to be inferior in the majority of cases and deteriorates further with the inclusion of management fees and costs. Moreover, under various risk adjusted performance ratios the CPPI is dominated by the simple gapless (buy-and-hold) strategy."

**[9]** Act No. 586/1992 Coll. (Income Tax Act), § 4(1)(u), https://www.zakonyprolidi.cz/cs/1992-586, "Aktuální znění 01.08.2026 - 31.12.2026 (verze 157)":
> "u) příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru při jeho úplatném převodu dobu 3 let"

**[10]** Khokhlov (2016), Baltic Journal of Economic Studies 2(3), https://ideas.repec.org/a/bal/journl/2256-074220162320.html, Abstract:
> "Results of the portfolio dynamics research show outperformance of CPPI over other strategies on holding periods over 36 months, and on shorter time horizons CPPI and constant weights strategies clearly dominate over buyand-hold strategy." (sample: "actual market prices in 2007-2015 for the ETFs")

**[11]** Cherny and Obłój (2013), Finance and Stochastics 17(4) 771-800, https://ideas.repec.org/a/spr/finsto/v17y2013i4p771-800.html, Abstract (self-check search):
> "We solve the problem by showing that it is in fact equivalent to an unconstrained problem with a suitably modified utility function."
