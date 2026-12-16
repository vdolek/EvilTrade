# Quote archive, run 20261216T1500_IBKR-Autonomous-Bot-Operations

All accessed 2026-12-16 (Europe/Prague afternoon). IBKR documentation pages were read as the raw
Markdown that IBKR serves at the page URL + `.md` (rendered with a headless browser because plain
HTTP clients get 403); PDFs were converted with pdftotext. Excerpts are short and verbatim.

**[1] IBKR TWS API, Daily & Weekly Reauthentication** - https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/daily-weekly-reauthentication
- "For API users, it is recommended to choose \"Never lock Trader Workstation\" and \"Auto restart\"."
- "The weekly authentication cycle starts on every Monday. If you receive `Login failed = Soft token=0 received instead of expected permanent ...`, this means you need to manually login again to complete the weekly reauthentication task."

**[2] IBKR TWS API, Pacing Limitations** - https://www.interactivebrokers.com/docs/tws-api/doc/pacing-limitations
- "By default, all users maintain 100 market data lines. Therefore, users have a pacing limitation of (100/2)= **50 requests per second**."
- "If the pacing limits are broken 3 times, the API session will terminate"

**[3] IBKR TWS API, Supported Two Factor Authentication (2FA)** - https://www.interactivebrokers.com/docs/tws-api/doc/notes-limitations/supported-two-factor-authentication-2-fa
- "Two Factor Authentication (2FA) is required for all users at Interactive Brokers."
- Supported: "IB Key", "Handy Key (Smart Phone applications)", "SMS / Text Messages", "Digital Security Card+ (DSC+)".

**[4] IBKR TWS API, Market Data Limitations** - https://www.interactivebrokers.com/docs/tws-api/doc/md/market-data-limitations
- "Unless requesting [Delayed Watchlist Data], a paid data subscription is required to receive market data through the API."
- Under "Pacing Violations for Small Bars (30 secs or less)": "Making identical historical data requests within 15 seconds." ... "Making more than 60 requests within any ten minute period."
- "Expired futures data older than two years counting from the future's expiration date." (listed as unavailable)

**[5] IBKR Market Data, Requirements & Support** - https://www.interactivebrokers.com/docs/market-data/requirements
- "Level 1 market data subscriptions provide: live watchlist data, tick-by-tick data, historical bar data, historical tick data."
- "Opened IB Account (Demo accounts cannot subscribe to data)." "Clients should have \$500 USD in their account in addition to the cost of all market data subscriptions."
- "Market data subscriptions are **not** pro-rated."

**[6] IBKR Market Data, FAQ** - https://www.interactivebrokers.com/docs/market-data/faq
- "you may not \"*post the Data to a shared drive or deliver, ingest, add or upload the Data into any other system accessible by any third party*\" (API Supplement, Section 2.1.4)"
- "Historical data pacing is more restrictive, and this allowance does not increase with your market data lines. Historical requests that exceed the pacing limits are rejected, not delayed."

**[7] IBKR Market Data, Market Data & Users** - https://www.interactivebrokers.com/docs/market-data/market-data-users
- "individuals can create a limited-permission user which has restricted access from the standard. This would allow somebody like a developer to build out an implementation with the live account without having withdrawal access, or direct trading access."
- "Each Live user can share data with one (1) Paper account." "Market data cannot be shared while using the WEB API."

**[8] IBKR Web API, Authentication Introduction** - https://www.interactivebrokers.com/docs/web-api/authentication/introduction
- Client Portal Gateway: "Supported Account Types" "Individual Accounts".
- OAuth 1.0a and OAuth 2.0 "Supported Account Types": Advisor, Broker & FCM, Proprietary Trading Group, Hedge and Mutual Fund, Institutional Hedge Fund Investors (and Third Party Software Developers for 1.0a); individuals not listed.

**[9] IBKR Web API, Limitations of the Client Portal Gateway** - https://www.interactivebrokers.com/docs/web-api/authentication/cpgw/limitations-of-the-client-portal-gateway
- "Users must log in through the browser on the same machine as Client Portal Gateway in order to authenticate."

**[10] IBKR Web API, Authentication FAQ** - https://www.interactivebrokers.com/docs/web-api/authentication/faq
- "A session can remain authenticated for up to 24 hours, resetting at midnight for New York, U.S.; Zug, Switzerland; or Hong Kong time depending on your nearest connection."
- "Sessions will time out after approximately 6 minutes without sending new requests or maintaining the /tickle endpoint at least every 5 minutes."

**[11] IBKR TWS API, Next Valid ID** - https://www.interactivebrokers.com/docs/tws-api/doc/next-valid-id
- "The order ID sequence persists between sessions. If you restart your application without resetting, the next valid ID continues from where it left off."

**[12] IBKR TWS API reference, Order** - https://www.interactivebrokers.com/docs/tws-api/ref/order
- "`orderRef` | `string` | The order reference. Intended for institutional customers only"

**[13] IBKR TWS API, Execution Details** - https://www.interactivebrokers.com/docs/tws-api/doc/order-management/execution-details
- "By default, only those executions occurring since midnight for that particular account will be delivered. ... The IB Gateway is limited to only executions from the current trading day since midnight."

**[14] IBKR TWS API, Open Orders / Completed Orders / Master Client ID** - https://www.interactivebrokers.com/docs/tws-api/doc/order-management/open-orders ; .../completed-orders ; .../master-client-id
- Open Orders: "Orders submitted via the TWS API will always be bound to the client application (i.e. client Id) they were submitted from meaning only the submitting client will be able to modify the placed order."
- Completed Orders: "`EClient.reqCompletedOrders` allows users to request all orders for the given day that are no longer modifiable."
- Master Client ID: "Connecting without using the Master Client ID will mean only trades on the connected Client ID will be returning from calls to the openOrder or execDetails functions."

**[15] IBKR TWS API, Cancel Order** - https://www.interactivebrokers.com/docs/tws-api/doc/orders/cancel-order
- "`EClient.reqGlobalCancel` will cancel all open orders, regardless of how they were originally placed."

**[16] IBKR TWS API, Intelligent Order Resubmission** - https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/intelligent-order-resubmission
- "**Maintain and resubmit orders when connection is restored**, is enabled by default. When this setting is checked, all orders received while connectivity is lost will be saved and automatically resubmitted when connectivity is restored. Please note, if the Trader Workstation is closed during this time, the orders are deleted regardless of the setting."

**[17] IBKR TWS API, Broken API socket connection** - https://www.interactivebrokers.com/docs/tws-api/doc/connectivity/broken-api-socket-connection
- "Once a connection fails for any reason, the EWrapper.connectionClosed function will be called. This function can be used to build reconnection logic or affirm a system disconnect."

**[18] IBKR TWS API, Account Summary** - https://www.interactivebrokers.com/docs/tws-api/doc/accounts/summary
- "GrossPositionValue | The sum of the absolute value of all stock and equity option positions"
- "Leverage | GrossPositionValue / NetLiquidation"
- "NetLiquidation | The basis for determining the price of the assets in your account. Total cash value + stock value + options value + bond value"

**[19] IBKR TWS API, TWS API Limitations** - https://www.interactivebrokers.com/docs/tws-api/doc/notes-limitations/tws-api-limitations
- "There is no logic within the API other than to ensure the integrity of the exchanged messages. Validation and checks for requests occur within TWS and our servers."
- "Please be aware that the Paper Trading Environment relies on more simulated technologies than the Live trading environment. As a result, certain behavior such as order execution may vary"

**[20] IBKR TWS API, Delayed Market Data** - https://www.interactivebrokers.com/docs/tws-api/doc/md/delayed-data
- "Interactive Brokers provides 15-minute delayed market data for US Network exchanges, which includes NYSE and NASDAQ listed stocks."
- "Free, delayed data is 15 – 20 minutes delayed."

**[21] IBKR Flex Web Service, Introduction and Access Token** - https://www.interactivebrokers.com/docs/web-api/flex-web-service/introduction ; .../client-portal-configuration/enable-and-create-access-token
- "The Flex Web Service offers access to the same Flex Query reports that you'd otherwise retrieve manually from within Client Portal."
- "A token can be specified to remain active anywhere between 6 hours and 1 year. Generating a new token also allows users to restrict which IPs can make flex web service requests."

**[22] IBKR Knowledge Base, "Will liquidation be delayed while I deposit funds in my account?"** - https://ibkb.interactivebrokers.com/article/289 (undated live page)
- "In the case of a margin violation/deficit, the account in deficit is immediately subject to liquidation. Automated liquidations are accomplished with market orders, and any/all positions in the account can be liquidated."

**[23] IBKR Ireland, Futures Close Out** - https://www.interactivebrokers.ie/en/trading/futures-close-out.php
- "A close-out period is a set duration of time preceding the expiration date of a contract during which IBKR may, without additional prior notification, liquidate the position in the expiring contract."
- "The account holder is responsible for being aware of the close-out deadline for each product."

**[24] Clark, C. (2012), How to keep markets safe in the era of high-speed trading, Chicago Fed Letter No. 303** - https://www.chicagofed.org/-/media/publications/chicago-fed-letter/2012/cfloctober2012-303-pdf.pdf (page 3, middle column)
- "out-of-control algorithms were more common than anticipated prior to the study and that there were no clear patterns as to their cause. Two of the four clearing BDs/FCMs, two-thirds of proprietary trading firms, and every exchange interviewed had experienced one or more errant algorithms."
- "One exchange said it could detect an out-of-control algorithm if it had a significant price impact, but not if an algorithm slowly added up positions over time"
- Controls listed: "A \"kill switch\" that could stop trading at one or more levels;" ... "Profit-and-loss limits that restrict the dollar value that can be lost."

**[25] SEC, In the Matter of Knight Capital Americas LLC, Release No. 34-70694 (16 Oct 2013)** - https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf
- para. 16: "this server continuously sent child orders, in rapid sequence, for each incoming parent order without regard to the number of share executions Knight had already received from trading centers."
- para. 17: "resulting in 4 million executions in 154 stocks for more than 397 million shares in approximately 45 minutes." ... "Knight realized a $460 million loss on these positions."
- para. 15: "one of Knight's technicians did not copy the new code to one of the eight SMARS computer servers. Knight did not have a second technician review this deployment"

**[26] FCA, Multi-firm review of algorithmic trading controls: high-level observations (published 21/08/2025)** - https://www.fca.org.uk/publications/multi-firm-reviews/algorithmic-trading-controls-high-level-observations
- "Many firms carry out pre-trade controls at an internal server level. This meant that orders could not leave the firm's internal gateway if a pre-trade control was breached."
- "Simulation testing carried out by some firms lacked sophistication or did not appear to consider a wide range of market scenarios."
