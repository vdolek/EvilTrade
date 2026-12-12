# Minimal safe architecture for a low-frequency, human-confirmed bot

- Run: 20261212T1200_Minimal-Safe-Bot-Architecture
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-024, Q-023   Decisions: D4, D6
- Research question: What is the minimal safe architecture for a low-frequency, human-confirmed bot on the user's own infrastructure with a public repository: API key scopes and secret handling, the confirmation step, kill switch, monitoring and failure handling?
- Devil's advocate: no
- Length: about 3 000 words of text plus tables and sources; not split because key security, secret handling and failure handling form one design that the plan assigned to a single slot.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Trading 212 API keys can be created with restricted permissions (read-only scopes
     without order placement) and an IP allow-list; the API has no withdrawal endpoint, so a
     leaked key cannot move money out but (with order scope) can trade. IBKR has no
     per-key scopes for the TWS/Client Portal API; protection there rests on the login with
     two-factor authentication, the weekly re-login and account-level settings.
  2. Given run 20261212T0300 (a one-click "approve" flow is likely "Algorithmic Trading" under
     the Trading 212 terms), the minimal safe design at Trading 212 is: end-of-day data in, a
     monthly signal, a notification to the user, the user enters the order, the bot reads
     fills through a read-only key for records. Order-placing keys are then not needed at all,
     which removes most of the security risk.
  3. Secret handling with a public repository: secrets never in code or git history, kept in
     environment variables or a local secret file outside the repository (or an OS secret
     store), `.gitignore` plus GitHub secret scanning and push protection on, rotate on any
     suspicion. Official GitHub and OWASP guidance will say roughly this.
  4. Failure handling: idempotency (the Trading 212 market-order endpoint is not idempotent, so
     check open orders and positions before any retry), a state file, a hard cap on order
     size and orders per month, a kill switch that is a file or flag checked before every
     action plus revoking the key, and a "dead man's switch" heartbeat alert if the monthly job
     did not run. For 12 or fewer actions a year a simple cron job plus e-mail or push
     notification is enough; no high-availability set-up is needed.
- Why this prior: earlier runs (20261211T1200, 20261212T0300, 20261212T0600) found the
  Trading 212 key has an IP restriction option and the IBKR API needs a weekly manual
  re-login; standard secret-management practice is well documented; low frequency makes
  availability nearly irrelevant.
- What would refute or change it: Trading 212 keys turn out to be all-or-nothing (no
  read-only scope), or the API gives withdrawal or transfer rights; IBKR offers a scoped
  read-only API credential (which would make a fully automated design safer than assumed);
  evidence that home servers are a material security risk compared with a managed host for
  this use; or guidance that environment variables are unsafe enough to require a secret
  manager.
- Search plan: Trading 212 help centre and API docs (key permissions, IP restriction,
  revocation, 2FA); IBKR docs (Client Portal Web API / TWS API authentication, read-only API
  setting, IB Key 2FA, trading permissions, order precautionary settings); GitHub docs (secret
  scanning, push protection, removing sensitive data); OWASP Secrets Management Cheat Sheet;
  NIST SP 800-63B / 800-53 or ENISA as background; Google SRE or similar on monitoring and
  heartbeat alerting. Counter-evidence searches: "environment variables secrets insecure"
  (OWASP or vendor guidance against env vars), "Trading 212 API key withdraw" (can a key move
  money), "API key leaked GitHub exploited time" (how fast leaked keys are abused), and IBKR
  "read-only API" to test whether IBKR is safer than assumed.

## TL;DR

Security is not a blocker for the designs still on the table, and the safest design is also the
one the Trading 212 terms allow. Trading 212 keys can be created with only the permissions needed
(read-only is possible), limited to trusted IP addresses and deleted instantly, and the API has no
deposit, withdrawal or transfer operation; the realistic money-loss path is the account login,
which mandatory 2FA covers. The minimal architecture for the "bot informs, user enters the
order" design (run 20261212T0300) is five small parts on the home server: end-of-day data,
a deterministic monthly signal, a notification, a read-only reconciler that writes the tax
records, and an external heartbeat alert; it needs no order-capable key at all. Two parts of the
prior were wrong: OWASP advises against environment variables for secrets where feasible, and
GitHub's free secret scanning has no Trading 212 or IBKR pattern, so the public repository needs
its own pre-commit check and a "revoke first" rule, because leaked secrets are found by scanners
within a median of 20 seconds. A one-click human confirmation is a weak safety control (automation
bias); hard limits and an independent reconciliation of intended against actual orders matter more.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Trading 212 API keys are generated with selected permissions ("you may allow only read-only access (viewing account data) or grant additional permissions such as placing orders") and optional IP restriction to listed IPs or CIDR ranges ("recommended"). | [1], [2] | [1] "How to Generate an API Key?"; [2] "Key Concepts" | primary | high |
| 2 | The Trading 212 API enforces per-key scopes (403 "Scope( orders:execute ) missing for API key"; also orders:read, pies:write, history scopes); its 22 operations cover account summary, history, exports, metadata, orders, pies and positions, and none deposits, withdraws or transfers money. The market-order endpoint "is not idempotent". | [2] | OpenAPI v0 bundle, responses of each operation; market-order description | primary | high |
| 3 | Trading 212 API Terms (12.11.2026): generate keys "with the minimum permissions necessary"; Trading 212 "may treat any instruction authenticated with your Keys as given by you"; on suspected compromise the client must "immediately delete the Keys" and notify info@trading212.com, and "remain[s] responsible for all use of the API made with your Keys until those Keys are deleted". Deletion is instant and permanent; the secret is shown only once. | [3], [1] | [3] cl. 2.1, 2.3, 2.4, p. 2; [1] "How to Revoke Access" | primary | high |
| 4 | 2FA is mandatory at Trading 212, and the trusted device controls withdrawals from a new device. In a 2025 UK ombudsman case a fraudster with the login (2FA not enabled) moved GBP 2 000 out of a Trading 212 account; the investigator found 2FA would have prevented it. The real loss path is the login, not the API. | [4], [16] | [4] "What is 2FA?"; [16] pp. 1 to 2 and "My final decision" | primary (help page), primary-old (single case) | high for the 2FA facts; low for "main loss path" (one case plus own inference) |
| 5 | IBKR's TWS API has an account-side "Read-Only API" setting, enabled by default "as an additional precautionary measure"; it blocks API orders and must be disabled to trade through the API. | [5] | api-settings page; legacy "Initial Setup", "Read Only API" | primary | high |
| 6 | At IBKR "Two Factor Authentication (2FA) is required for all users" and "the API does not support account management", i.e. an API session cannot move money. | [6] | "Supported Two Factor Authentication (2FA)" | primary | high |
| 7 | IBKR applies order precautions to API orders unless the client switches on "Bypass Order Precautions for API orders" (bypassOrderPrecautions: "all order precautions will be bypassed"). | [7] | Order Precautions page; ApiPrecautionsConfig table | primary | high |
| 8 | IBKR offers username-specific IP restrictions for all /iserver trading and market-data endpoints (1 to 2 business days to take effect, all customers); its Pre-Trade Compliance tool can block a user from placing trades, but the same page calls PTC both "available to institutional clients" and "Available to all IBKR customers". | [8] | "IP Restrictions", Option 1; "Pre-Trade Compliance (PTC)" | primary | high for IP restrictions; low for PTC availability (page contradicts itself) |
| 9 | Prior fact reused: unattended IBKR API sessions need a manual re-login once a week (unreviewed, run 20261212T0600_Brokers-Permitting-Automated-Retail). | run 0600 [10] | KF 7 of that run | primary (not re-opened here) | medium (unreviewed) |
| 10 | GitHub secret scanning runs free on public repositories, but the provider pattern list contains no Trading 212 or Interactive Brokers pattern; the only relevant generic pattern is "http_basic_authentication_header" (precision Medium), and availability of capabilities "depends on your plan and your repository's settings". | [9] | "Who can use this feature?"; "Supported generic patterns"; own string search of provider list | primary; own (absence count) | high for the listed facts; medium for "no Trading 212 / IBKR pattern" (absence in rendered page) |
| 11 | OWASP: "Avoid passing secrets through environment variables where feasible" (process listing, child-process inheritance, crash dumps, logs); secrets must never be logged. | [10] | sec. 2.7 and 8.3 | secondary | medium |
| 12 | Leaked secrets in public GitHub commits are found by a scanner within a median of 20 seconds (range 0.5 s to over 4 min); leakage affected over 100 000 repositories; none of the monitored repositories rewrote history, so removal by a later commit does not help. OWASP: exposed keys "should undergo immediate revocation"; history rewriting has its own problems. | [11], [10] | [11] abstract, sec. IV.E and V; [10] sec. 9.2 | peer-reviewed (conference, 2019, old data); secondary | medium |
| 13 | Google SRE: "Every page should be actionable", alert rules should be "simple to understand and represent a clear failure", and black-box monitoring is symptom-oriented ("The system isn't working correctly, right now"). | [12] | ch. 6, "Monitoring Distributed Systems" | secondary (reputable book) | medium |
| 14 | The EU rules for investment firms' algorithms (not binding on a private client) name the reference controls: kill functionality that cancels all unexecuted orders immediately (Art. 12), pre-trade price collars, maximum order value, maximum order volume, message limits (Art. 15(1)), and automatic disabling after a pre-set number of repeated executions until a person re-enables it (Art. 15(3)). | [13] | RTS 6 Art. 12(1), 15(1), 15(3), original as adopted | copy (third-party copy of the EU text) | medium |
| 15 | Knight Capital, 1 Aug 2012: 212 parent orders produced millions of child orders and 4 million executions in about 45 minutes and a loss of more than USD 460 million; 97 warning e-mails were not designed as alerts and were not read; there was no control comparing orders leaving the system with those entering it and no procedure to halt it. | [14] | SEC Release 34-70694, paras. 17, 19, 21 (and para. 1) | primary-old (regulator order, 2013) | medium |
| 16 | Automation bias: people approving the output of an imperfect decision aid make omission and commission errors; it "cannot be prevented by training or instructions". A confirm click is therefore a weak control. | [15] | abstract (Results) | abstract (peer-reviewed review) | medium |
| 17 | Minimal safe architecture for design C at Trading 212 and the extra controls for a fully automated design at IBKR (Analysis 2 and 3). | own, from #1 to #16 | Analysis | own | low |

Every row has its excerpt in `data/sources.md` (row 9 in the quote archive of run 20261212T0600).

## Analysis

### 1. What can actually go wrong, and how bad is it

For this user the threats rank as follows (own assessment, low):

1. **Account takeover through the login** (phishing, password reuse). This is the only path in
   the evidence that moved money out of a Trading 212 account (#4). It is unrelated to the bot.
   Control: 2FA with an authenticator app or trusted device (mandatory, #4), unique password.
2. **Leak of an order-capable API key.** A thief cannot withdraw (#2, #6), but can trade the
   account: buy or sell anything the account may hold, up to the cash and positions, and a
   wrong market order in a thin instrument can lose real money. In the crypto world leaked
   "trade-only" keys were abused this way (3Commas/FTX 2022, found in the self-check search,
   press reports only, not evidence here). Trading 212 treats every keyed instruction as the
   client's own until the key is deleted (#3). Control: do not hold such a key at all (design C),
   or scope it, IP-restrict it, and keep it off the repository.
3. **Leak of a read-only key.** Privacy loss (positions, history) but no trading. Low impact at
   these sizes; still IP-restrict and rotate.
4. **Bot bugs**: duplicate orders (the market endpoint is not idempotent, #2), wrong side or
   size, runaway loops. Knight (#15) is the extreme case of a missing output check and missing
   halt procedure; the same two gaps would hurt a one-person bot, only smaller.
5. **Silent failure**: the monthly job does not run (server down, data source changed, IBKR
   weekly re-login, #9), nobody notices, and a signal is missed. At 12 or fewer actions a year
   this is the most likely failure and costs at most one month of deviation.

Because 1 is outside the bot and 2 to 3 are mostly removed by not holding an order key, the
security cost of the human-in-the-loop design is close to zero. This confirms the prior's main
point (hypothesis 2).

### 2. Minimal architecture for design C ("bot informs, user enters") at Trading 212

Five parts, one scheduled job a day or a month, on the user's home server:

1. **Data in.** End-of-day prices for the ETF or index from a free source (the 18:00 run
   checks which); the Trading 212 API gives no market data. Validate: the last price date is
   the expected trading day, no gap, no jump above a set threshold; otherwise alert and stop.
2. **Signal.** A pure, deterministic function of the stored data (same input, same output),
   with unit tests and a frozen rule version. It writes the signal and its inputs to an
   append-only log.
3. **Notify.** One message per signal change, with the reason. To stay inside "inform" (run
   0300), the message states the signal ("trend rule: move to cash"); the user decides and
   enters the order in the app. No order is pre-built or sent. A reminder follows if the
   position does not change within N trading days (Inbox question of run 0300 on the cost of
   that delay).
4. **Reconcile (read-only key).** Reads positions, orders and transactions with a key that has
   only the read scopes (#1, #2), compares intended and actual state, and writes per-lot tax
   records (CZK conversion per D7). This is the independent output check that Knight lacked
   (#15); here it catches a wrong manual order rather than a bot bug.
5. **Heartbeat.** An external "dead man's switch": the job pings a check that alerts when the
   ping does not arrive by a deadline (black-box, symptom-based, #13). One actionable alert
   type per failure: "no run", "data stale", "intended and actual position differ".

**Secrets.** The read-only key and secret live in a file outside the repository directory,
readable only by the bot's user (or the OS secret store), loaded at start, never printed or
logged (#11). Environment variables are acceptable only as a fallback (OWASP: avoid "where
feasible"); with one process on a private server the difference is small, but logging must mask
the `Authorization` header in any case. The key is IP-restricted to the home IP if it is static
(Trading 212 recommends it, #1); with a dynamic IP, read-only scope alone is the control.

**Public repository.** Code is public, configuration and records are not: a `.gitignore` for
the secret file, state, logs and tax records; a pre-commit secret scanner with a custom rule for
the Trading 212 key format, because GitHub's provider patterns do not cover it (#10); GitHub
secret scanning and push protection switched on as a second net (its generic Basic-auth pattern
may catch a hard-coded header). If a key is ever pushed: **delete it in Trading 212 first**,
then notify Trading 212 as the terms require (#3). Removing it by a later commit does not help
(#12), and this project's rules forbid rewriting history anyway. Positions and trade records
are personal financial data and never go into the public repository (DECISIONS user
constraint).

**Kill switch.** For design C it is trivial: there is no order path to kill. Deleting the
read-only key stops everything (#3).

### 3. Extra controls if a fully automated design is ever used (IBKR, scaled account)

From the RTS 6 reference model (#14), Knight (#15) and the IBKR features (#5 to #8):

- Pre-trade limits in code, checked before every order: one instrument on an allow-list,
  maximum order value (for example the target position plus a margin), maximum orders a month
  (for example 2), limit orders with a price collar around the last close, no short sale.
- Keep IBKR's order precautions on (do not set "Bypass Order Precautions", #7) and set its
  size limits as an independent second layer.
- Idempotency: a client order id per signal; before any retry, read open orders and fills; never
  retry a market order blindly (the Trading 212 lesson, #2, applies to any broker).
- Kill: a flag file checked before each action, plus "cancel all open orders" and switching the
  account back to Read-Only API (#5); automatic disable after a repeated or unexpected execution
  until the user re-enables it (Art. 15(3) model).
- IP restriction per username (#8); the weekly re-login (#9) becomes a monitored event: no
  session on Monday means an alert, not a silent miss.
- A one-click "approve" is **not** counted as a safety control (#16): it adds the duty to look,
  but automation bias makes approvals of a mostly-right system unreliable. Hard limits and
  reconciliation do the real work. (At Trading 212 one-click approval is also likely prohibited,
  run 0300.)

### 4. Where to run it (Q-023)

The user's home server is adequate: at one decision a month, availability needs are tiny, and a
missed run is detected by the heartbeat and fixed by hand within days. A managed cloud host
would add cost without changing the risk profile for design C. The only home-server-specific
risks are a dynamic IP (affects IP-restricted keys) and local disk loss (keep tax records backed
up outside the server). Own inference, low.

### 5. Counter-arguments and limitations

- No study measures security incidents of retail trading bots; the threat ranking is inference
  from one ombudsman case, the terms and general security sources.
- The Trading 212 key permission UI was not inspected (no account in this run); the scope list
  comes from the API reference. Whether a read-only key can also request CSV exports needed for
  tax records is plausible from the scope names but unverified (Inbox).
- RTS 6 was read in a third-party copy of the original text, and it binds investment firms, not
  the user; it serves as a checklist, not a duty.
- The GitHub absence finding depends on the rendered pattern list; a pattern could exist under
  another name. The practical rule (own scanner rule, revoke first) holds either way.
- Benchmark: this run assesses no strategy, so no `benchmark.py` grid was run. The architecture
  adds no cash cost (own server, user constraint; data cost depends on the 18:00 run).

### 6. Deviations from the pre-registration

- Hypothesis 1 (scopes, IP allow-list, no withdrawal at Trading 212; IBKR protection rests on
  login and 2FA): confirmed, and IBKR is somewhat better than assumed (read-only API setting on by
  default, per-username IP restrictions, order precautions).
- Hypothesis 2 (design C needs no order key): confirmed.
- Hypothesis 3 (environment variables plus GitHub scanning are enough): **partly refuted**.
  OWASP advises avoiding environment variables where feasible, and GitHub scanning does not
  know Trading 212 or IBKR keys.
- Hypothesis 4 (idempotency checks, caps, kill flag, heartbeat): confirmed; added that a human
  confirm click is a weak control (#16), which the prior did not anticipate.
- Search plan: EUR-Lex was not reachable (RTS 6 from legislation.gov.uk copy); NIST and ENISA
  were not consulted because OWASP and the broker documents covered the questions.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 scopes and no withdrawal operation | OpenAPI bundle re-fetched at the end of the run, scopes and path list compared | Same 22 operations, same 403 scope texts; a broader string search found "WITHDRAW"/"DEPOSIT"/"TRANSFER" only as transaction-type enum values in history responses, not as operations | Archive and search log wording made precise |
| #3 API Terms cl. 2.1 to 2.4 | API Terms PDF re-read (pdftotext, p. 2) | Word for word as in the archive | None |
| #11 OWASP environment variables | Cheat sheet re-fetched, sec. 2.7 | Word for word | Evidence type set to `secondary` (cap medium), not primary |
| Confidence caps | All rows checked against PROTOCOL 4.3 | #4 split (help page high, single case low); #12 medium (peer-reviewed alone); #14 medium (copy); #16 medium (abstract); #9 medium (unreviewed) | Applied |

Extra counter-evidence searches: (a) "Trading 212 API key compromised unauthorized orders":
no Trading 212 API incident found; one ombudsman decision on a login takeover (added as [16],
supports that the login, not the API, is the money path); (b) "broker API key leaked used for
unauthorized trades": the 3Commas/FTX case (2022, press only) shows that trade-only keys can be
abused through trading; this strengthens "no order key unless needed" and does not change the
conclusion.

## Implications for EvilTrade

- **D4 (platform).** Key security does not change the platform choice. At Trading 212 the
  "inform, user enters" design needs only a read-only, IP-restricted key, so the
  human-in-the-loop path carries almost no security cost. IBKR offers comparable or better
  controls for a future fully automated design (read-only default, IP restrictions, order
  precautions); the weekly re-login is an operational, not a security, cost.
- **D6 (validation).** The kill rules and mechanics checks of the live micro stage should be the
  five monitoring checks above: run happened, data fresh, signal logged, intended equals actual
  position, tax record written. These are measurable at any account size.
- **D5.** Supports simple deterministic rules: a pure signal function is easy to test and
  reconcile; an LLM in the order path would add an unbounded failure mode.
- **Infrastructure pillar (Q-023, Q-024).** Answered at low to medium confidence: home server,
  secrets in a private file, pre-commit scanner with custom rule, revoke-first incident rule,
  external heartbeat.
- Questions for the user: None. (Practical to-dos for when a bot is built: enable 2FA with an
  authenticator app at Trading 212 if not done; create only read-only keys.)

## Open questions

- 2026-12-12 | 20261212T1200_Minimal-Safe-Bot-Architecture | Infrastructure | D6, D4 | P2 | Which exact permission names does the Trading 212 key form offer, and can a key without orders:execute still read positions, transactions and request the CSV exports needed for per-lot tax records? Verify on the demo account before building the reconciler.
- 2026-12-12 | 20261212T1200_Minimal-Safe-Bot-Architecture | Infrastructure | D4 | P3 | Can an individual (non-institutional) IBKR account create a second username with trading blocked (Pre-Trade Compliance or user roles) for read-only API use? IBKR's security page is contradictory on PTC availability.

## Sources

1. Trading 212 Help Centre, "Trading 212 API key". https://helpcentre.trading212.com/hc/en-us/articles/14584770928157-Trading-212-API-key, accessed 2026-12-12, official page.
2. Trading 212, Public API reference v0 and OpenAPI bundle. https://docs.trading212.com/api and https://docs.trading212.com/_bundle/api.json?download, accessed 2026-12-12, official page.
3. Trading 212, API Terms, last updated 12.11.2026. https://www.trading212.com/legal-documentation/API-Terms_EN.pdf, accessed 2026-12-12, full text.
4. Trading 212 Help Centre, "What is Two-Factor Authentication (2FA)?". https://helpcentre.trading212.com/hc/en-us/articles/360012415617, accessed 2026-12-12, official page.
5. Interactive Brokers, TWS API docs, "TWS Configuration For API Use" (https://www.interactivebrokers.com/docs/tws-api/doc/api-settings.md) and legacy "Initial Setup" (https://interactivebrokers.github.io/tws-api/initial_setup.html), accessed 2026-12-12, official page.
6. Interactive Brokers, TWS API docs, "Supported Two Factor Authentication (2FA)". https://interactivebrokers.com/docs/tws-api/doc/notes-limitations/supported-two-factor-authentication-2-fa.md, accessed 2026-12-12, official page.
7. Interactive Brokers, TWS API docs, "Order Precautions" (https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/order-precautions.md) and "ApiPrecautionsConfig" (https://www.interactivebrokers.com/docs/tws-api/protobuf/api-precautions-config.md), accessed 2026-12-12, official page.
8. Interactive Brokers, Web API docs, "Additional Security Features". https://www.interactivebrokers.com/docs/web-api/authentication/additional-security-features.md, accessed 2026-12-12, official page.
9. GitHub Docs, "Supported secret scanning patterns". https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns, accessed 2026-12-12, official page.
10. OWASP Cheat Sheet Series, "Secrets Management Cheat Sheet". https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html, accessed 2026-12-12, full text.
11. Meli M., McNiece M. R., Reaves B., "How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories", NDSS Symposium 2019. https://ndss-symposium.org/wp-content/uploads/2019/02/ndss2019_04B-3_Meli_paper.pdf, accessed 2026-12-12, full text.
12. Beyer B. et al. (eds.), Site Reliability Engineering, O'Reilly/Google, ch. 6 "Monitoring Distributed Systems". https://sre.google/sre-book/monitoring-distributed-systems/, accessed 2026-12-12, full text.
13. Commission Delegated Regulation (EU) 2017/589 (RTS 6), Art. 12 and 15, original as adopted. Third-party copy: https://www.legislation.gov.uk/eur/2017/589/article/12/adopted and https://www.legislation.gov.uk/eur/2017/589/article/15/adopted; original https://eur-lex.europa.eu/eli/reg_del/2017/589/oj (not accessible). Accessed 2026-12-12, third-party copy.
14. U.S. SEC, In the Matter of Knight Capital Americas LLC, Release No. 34-70694, 16 October 2013. https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf, accessed 2026-12-12, full text.
15. Parasuraman R., Manzey D. H., "Complacency and bias in human use of automation: an attentional integration", Human Factors 52(3), 381-410, 2010, doi:10.1177/0018720810376055. https://pubmed.ncbi.nlm.nih.gov/21077562/, accessed 2026-12-12, abstract only.
16. UK Financial Ombudsman Service, final decision DRN-5146064 (Mr P v Trading 212 UK Limited), 2025. https://www.financial-ombudsman.org.uk/decision/DRN-5146064.pdf, accessed 2026-12-12, full text.

Leads not accessed: EUR-Lex original of Regulation 2017/589 (HTTP 202 / WAF challenge); full text
of Parasuraman and Manzey 2010 (TU Berlin repository, not opened); press reports on the 3Commas
API key leak (not trusted sources, used only as context in the Self-check).

## Review note 2026-12-12

Key finding 6: both quotes confirmed ("Two Factor Authentication (2FA) is required for all
users", "the API does not support account management"), but the IBKR page says the latter in the
context of which 2FA methods the API supports. "An API session cannot move money" is an inference
from it, not a statement of the page; the review records the row as partly confirmed and the
inference as low confidence.
