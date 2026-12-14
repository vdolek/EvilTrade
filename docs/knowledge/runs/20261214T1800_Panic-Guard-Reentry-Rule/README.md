# Panic guard: does a pre-committed re-entry rule remove the cost of a panic sale?

- Run: 20261214T1800_Panic-Guard-Reentry-Rule
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-077   Decisions: D1, D6
- Research question: Does a pre-committed re-entry rule (after any manual sale the bot schedules re-entry after N months or on the 10-month SMA signal) remove most of the cost of a panic sale at near-zero expected cost, on long data and after Czech tax?
- Devil's advocate: no
- Plan: today's plan row for 18:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).
- Context note: the plan was written at 00:00, before two user statements recorded later today in
  project memory and the open-questions Inbox (both not yet in DECISIONS.md): the user's answer to
  U-11 ("would not sell in a crash, would rather buy more") and the 2026-12-14 direction change
  (the bot is meant for active strategies that beat buy and hold; the real account may not be
  lost). Both lower the value of a panic guard for the passive holding. The run keeps the planned
  question (PROTOCOL 6.1) but also asks the transferable question for the new direction: does a
  drawdown stop with a pre-committed re-entry rule (a kill switch for an active strategy account)
  help or hurt, according to the stop-loss literature?

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  (1) On long data (US from 1926, developed and single countries from 1975/1990) a panic sale at a
  25 % to 45 % drawdown followed by a **fixed re-entry after 6 to 12 months** or **on the 10-month
  SMA turning up** costs, on average across episodes, roughly 0 to 1 point a year over the
  following decade, versus about 2 to 5 points for "wait until the old peak" and 4+ points for
  "never return". So a re-entry rule removes most (about 70 % to 100 %) of the expected cost of a
  panic sale. The spread across episodes is wide: in 1929 to 1932 and 2008 a 6-month fixed
  re-entry re-enters too early and can be worse than staying out; in V-shaped crashes (1987, 2020)
  any delay costs several points of the rebound.
  (2) SMA re-entry is more robust across episodes than a fixed date (it waits out long bears and
  re-enters within months of a V-shaped bottom) but whipsaws.
  (3) The guard's own expected cost is near zero because it only acts after a sale the user made
  anyway; its real cost is design and operator attention.
  (4) Czech tax: at the user's sizes (up to 100 000 CZK) a single panic sale usually stays under
  the 100 000 CZK gross-proceeds exemption, so the tax effect is small; above it, selling lots
  held under 3 years taxes gains (often none at a drawdown) and re-entry restarts the 3-year clock,
  which matters only if the investor sells again within 3 years.
  (5) Behavioural literature: commitment devices (Thaler and Benartzi SMarT, Ashraf, Karlan and
  Yin) work for saving; there is little direct evidence on re-entry commitments after a sale.
  (6) Stop-loss literature (Kaminski and Lo): a stop-loss with re-entry adds value only when
  returns have momentum/serial correlation or regime switching; for a random walk it lowers the
  expected return. For an active strategy account, a drawdown kill switch is therefore mainly a
  risk control, not a return enhancer, and its re-entry rule must be fixed in advance.
- Why this prior: run 20261213T1200 (reviewed) found on MSCI ACWI in CZK 2000 to 2026 that a
  panic sale with re-entry after 6 to 12 months was mostly beneficial while "wait for the old
  price" or "never" cost a median 2 to 6 points a year; Elkind et al. (2022) found 30.9 % of
  panic sellers never return and selling helps only in rapidly falling markets; long-sample trend
  evidence (run 20261214T0900, unreviewed) shows SMA rules help in slow deep bears.
- What would refute or change it: (a) on long data the fixed or SMA re-entry rule leaves a median
  cost of 2 points a year or more after a panic sale (then the guard does not remove "most" of the
  cost); (b) the result depends on one or two episodes (1929, 2000-2009) and reverses in others;
  (c) peer-reviewed evidence that commitments to re-enter are not kept (people override them) or
  that reminders do not change investor behaviour; (d) Czech tax makes the sale plus re-entry
  materially costlier at 50 000 to 100 000 CZK than assumed.
- Search plan: own simulation on Kenneth French data (US market 1926+, developed 1990+,
  international countries 1975+), reusing run 20261214T0900's data fetch; peer-reviewed papers on
  stop-loss rules with re-entry (Kaminski and Lo 2014; Lo and Remorov 2017), panic selling
  (Elkind et al. 2022), commitment devices (Thaler and Benartzi 2004; Ashraf, Karlan and Yin
  2006; Beshears et al.), investor re-entry after crises (Hoffmann, Post and Pennings 2013;
  Giglio et al. 2021), reminders and nudges in investing; Czech Income Tax Act s. 4(1)(w)/(x)
  (current numbering), s. 10 on zakonyprolidi.cz. Key terms: "stop-loss rules re-entry", "panic
  selling re-entry", "commitment device investment", "reminders investor behavior", "investors
  return to stock market after crisis". Opposite-answer searches: "stop-loss rules reduce
  returns", "commitment devices fail / not kept", "reminders no effect investment", "time out of
  market cost missing best days".
