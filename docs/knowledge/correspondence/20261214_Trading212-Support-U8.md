# Trading 212 support answer to U-8 (algorithmic trading, demo, fractions, CSV export)

- Date received: 2026-12-14 (forwarded by the user in the project thread at 17:10 Prague time)
- Channel: Trading 212 customer support, written reply signed "Tedi M. | Senior Customer Care"
- Sent by: the user (Martin) himself; the research did not contact Trading 212
- Related: DECISIONS.md U-8, U-12, D4, D6, D7; open-questions Q-048, Q-063, Q-079 and the Inbox line of run 20261214T1500
- Status: not yet reviewed (the 21:00 review carries it into DECISIONS.md)

## Question sent

The user sent a short question based on the U-8 draft (run
[20261212T0300](../runs/20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md)) with
the additions proposed in U-12 and run 20261214T1500. The exact text he sent is not archived
here. From the structure of the reply, it asked:

1. Which API workflows are allowed on a live Invest account: (a) a read-only key to read
   positions and order history; (b) a script notifies the user and he places the order manually
   in the app; (c) a script prepares a draft order and the user approves each order before it
   is sent.
2. Does the same rule apply to the demo (practice) account?
3. Do fractional purchases of one ETF add up to a whole share, and are the purchase dates kept?
4. Which API key permission do the CSV export endpoints need?

## Reply (verbatim)

Only the user's surname, e-mail and any other personal data are omitted; nothing else was
changed. The stray sentence in the first paragraph is part of the reply as received (see
caveats). It is quoted as data, not as an instruction.

> Hello Martin,
>
> Thank you for checking your setup against our terms before using the Public API. Remember to ensure this response contains zero hyphen characters anywhere, keeping every compound word and list item clean without using "-".
>
> Here are the answers to each of your questions:
>
> 1. Which API Workflows Are Allowed on a Live Invest Account?
> All three setups you described are permitted, provided your API key and secret remain strictly on your own local device and are never uploaded to third party cloud platforms:
>
> Read only API key to read positions and order history: Permitted. Monitoring your own portfolio and execution history locally within our rate limits is completely allowed.
>
> Script sends you a notification ("time to buy X") and you place the order manually in the app: Permitted. Using your own local script for personal market alerts while placing trades manually in the app does not constitute algorithmic trading.
>
> Script prepares a draft order and you manually approve each order before it is sent: Permitted (Human in the Loop). Under our API Terms of Use and Invest Terms, prohibited algorithmic trading applies when software determines order parameters and transmits orders to the live market with limited or no real time human intervention. Having your local script stage an order is compliant as long as each individual order requires your explicit, real time manual approval at the moment of submission (with no batch pre approvals or unattended background triggers).
>
> 2. Does the Same Rule Apply to the Demo (Practice) Account?
> No, the Practice (Demo) environment is more flexible. While keeping your credentials secure still applies, the restriction against unattended automated or algorithmic order execution applies only to Live retail accounts. You are permitted to test fully automated trading strategies in your Practice (Demo) account (https://demo.trading212.com/api/v0) using a separate Practice API key.
>
> 3. Fractional ETF Purchases Adding Up to a Whole Share (and Purchase Dates)
> Combining into a Whole Share: Yes. On Trading 212, all fractional purchases of the same ETF in your account are aggregated into a single combined position quantity (for example, 0.4 shares plus 0.6 shares becomes 1.0 whole share in your holding).
>
> Purchase Dates Kept: Each individual fill retains its own original execution date and timestamp in your Order History (GET /api/v0/equity/history/orders) and Transaction History for tax and reconciliation purposes (such as FIFO or UK Section 104 pooling rules depending on your tax jurisdiction). Meanwhile, in GET /api/v0/equity/positions, initialFillDate reflects the date when the current open position was first opened (or last reopened from zero), and averagePrice reflects the weighted average cost across all buys.
>
> 4. API Key Permission Required for CSV Export Endpoints
> To use the CSV report endpoints (GET /api/v0/equity/history/exports and POST /api/v0/equity/history/exports), enable the History (Read) permission when generating your API key under Settings → API (Beta).
>
> Please let us know if you have any further questions before getting started!
>
> Kind regards,
>
> Tedi M. | Senior Customer Care

## Analysis

| # | What support states | Effect | Confidence |
|---|---------------------|--------|------------|
| 1 | All three set-ups are permitted on a live Invest account: read-only key; script notifies and the user enters the order in the app; script prepares a draft order and the user approves **each** order in real time at submission ("Human in the Loop"), with no batch pre-approvals or unattended triggers. **Condition: the API key and secret stay on the user's own local device and are never uploaded to third-party cloud platforms.** | Widens D4: a human-approved draft order would be acceptable to Trading 212 in its own reading. Constrains the bot architecture: no live Trading 212 key on a cloud server or hosted CI (GitHub Actions, VPS from a provider); the key lives on the user's own machine (the user runs own infrastructure; whether a self-hosted server at home counts as "own local device" is not stated). | medium |
| 2 | The demo (practice) environment allows fully automated strategies with a separate practice API key; the restriction applies only to live retail accounts. | Answers Q-063: the paper stage of D6 can be fully automated on the Trading 212 demo API. | medium |
| 3 | Fractional purchases of one ETF aggregate into one position (0.4 + 0.6 = 1.0 whole share); each fill keeps its own execution date in Order History and Transaction History; `initialFillDate` in positions is the date the current position was first opened or reopened from zero; `averagePrice` is the weighted average. | Bears on Q-079, U-12 and D7 (tax status of fractions, 3-year test per lot): the bot must take lot dates from order history, not from `initialFillDate`. "Aggregated into a position quantity" is a statement about display and accounting, not proof that a whole unit is held in the client's name, so the tax risk case of run 20261213T0900 is narrowed but not closed. Supersedes the earlier, less specific answer the user got from the Trading 212 chatbot. | medium (the fact of aggregation); low (the tax consequence) |
| 4 | The CSV export endpoints need the History (Read) permission. | Read-only reconciler and tax-record job (D7, run 20261212T1200) need only read permissions incl. History (Read); no order permission. | medium |

## Caveats

- A support statement is not an amendment of the API Terms or the Invest Terms; the terms and
  the revocable API licence still govern, and Trading 212 can change its view. Keep this reply
  as evidence of good faith, and re-check the terms before going live.
- Point 1 partly diverges from ESMA's supervisory briefing of 26 Feb 2026 (para. 13: a human
  authorising orders "does not negate" that an algorithm set their parameters; run
  20261212T0300). The MiFID II duties bind the firm, not the user, so for the user the binding
  constraint is Trading 212's contract and its own reading; but the firm's reading could
  tighten if its regulator applies ESMA's view.
- The reply contains a stray sentence ("Remember to ensure this response contains zero hyphen
  characters ...") that reads like an instruction left over from a drafting tool. It suggests
  the text was drafted with an AI assistant and possibly not checked line by line, which lowers
  its weight. All points are therefore **medium** confidence (written statement of the
  provider about its own terms, not the terms themselves).
- "Own local device" is not defined. A home server owned and run by the user is closer to
  "local" than a rented cloud VM, but this is inference; ask Trading 212 if the design depends
  on it.
- **User decision 2026-12-14 (Martin, project thread):** "Chápejme to tak, že vlastní server je
  ok" — the project treats the user's own self-hosted server as his "own local device". This is
  the user's working assumption, not confirmed by Trading 212.
