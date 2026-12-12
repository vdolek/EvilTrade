# Minimal safe architecture for a low-frequency, human-confirmed bot

- Run: 20261212T1200_Minimal-Safe-Bot-Architecture
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-024, Q-023   Decisions: D4, D6
- Research question: What is the minimal safe architecture for a low-frequency, human-confirmed bot on the user's own infrastructure with a public repository: API key scopes and secret handling, the confirmation step, kill switch, monitoring and failure handling?
- Devil's advocate: no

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
