# Quote archive: 20261211T1200_Trading212-API-In-Practice

Short exact excerpts behind each Key findings row. All accessed 2026-12-11. Line breaks of the
PDFs are joined; nothing else is changed.

## [1] Trading 212, "API Terms" (UK Ltd, Markets Ltd, EU GmbH, AU Pty Ltd), last updated 12.11.2026
URL: https://www.trading212.com/legal-documentation/API-Terms_EN.pdf (sha256 12a47904fda882e464957ebb521da0fe22f7acbb5851691d5ac38d36fd5d55c9)

- Row 1, clause 4.2(a), p. 4: "You are expressly prohibited from using our API for Algorithmic Trading purposes or for providing any commercial services, such as agent, brokerage, and/or asset management services, regardless of whether such services are legally authorised;"
- Row 2, clause 11 "Definitions", p. 10: "Algorithmic Trading means any kind of trading in Instruments where a computer algorithm automatically determines individual parameters of Orders, such as whether to initiate the Order, the timing of execution, price or quantity of the Order, or how to manage the Order after its submission, with limited to no human intervention;"
- Row 4, clause 6.2, p. 6: "We provide you with access to our API solely for your personal use (and not for managing assets of a third party in any capacity) and only for testing purposes, subject to these API Terms."
- Row 4, clause 6.1, p. 6: "a limited, non-exclusive, revocable, non-transferable, and non-sublicensable licence to access and use our API for testing purposes."
- Row 5, clause 9.1, p. 9: "We reserve the right, to unilaterally and with immediate effect, suspend or terminate all or any part of the API functionality, or your access to, and use of our API, to change the nature, composition or availability of our API, or to vary the limits we set on the trading you may conduct through our API. We can do this at any time, without reason or notice to you."
- Row 5, clause 1.3, p. 1: "Our API is currently in beta testing and may not perform as expected or meet your requirements."
- Row 12, clause 3.4, p. 3: "all Orders placed via our API will be processed by Trading 212’s Systematic Internaliser, as defined in our Order Execution Policy."
- Row 12, clause 1.4, p. 2: "placing Orders through our API may carry risks of lower liquidity, higher volatility and wider spreads."
- Row 13, clause 7.1(b), p. 8: "You will not receive real-time information on Market Data;"
- Row 15 (context), clause 3.3, p. 3: "You will have access to information relating to your Investments, Pies, your Invest Account and/or your Stocks ISA Account in read-only mode through the API."
- Clause 6.6, p. 7: "The use of any high-speed or automated mass data entry system with our API is only permitted in accordance with the rate limits notified by us from time to time."

## [2] Trading 212 Markets Ltd, "Invest Terms" (Cyprus entity), last updated 07.08.2026
URL: https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf (sha256 a5a7106e6d91d2c3be04efc66e85d6028a0c53a298dcc1ed8db51eaf8e507e91)

- Row 3, clause 5.1, p. 7: "You are expressly prohibited from making use of our Share Dealing Services for Algorithmic Trading purposes or for providing any commercial services, such as agent, brokerage and/or asset management services, regardless of the fact that such services may be legally authorised. We reserve the right to unilaterally close any such Invest Account that we become aware of, and we shall not be liable for any losses, damages, costs, or expenses arising from our actions under this clause."
- Row 2, "Definitions", p. 59: "Algorithmic Trading means any kind of trading in Instruments where a computer algorithm automatically determines individual parameters of Orders, such as whether to initiate the Order, the timing of execution, price or quantity of the Order, or how to manage the Order after its submission, with limited to no human intervention;"
- Row 7, clause 4.8, p. 6: "During the opening of your Invest Account, you select a Primary Currency. The currencies available to be set as Primary Currency will be visible on the Website and differ based on your country of residency. [...] Once confirmed, your Invest Account’s Primary Currency cannot be changed."
- Row 11, clause 12.11, p. 24: "Trading 212 may temporarily or permanently, at any time and at its sole reasonable discretion, place restrictions and other limits on the minimum and/or maximum size of any Order or Position in any Investment."

## [3] Trading 212 Public API documentation, general information (v0)
URL: https://docs.trading212.com/api

- Row 6, "General Information": "This API is currently in beta and is under active development."; "The API described here is enabled and usable only for Invest and Stocks ISA account types."
- Row 6, "API Limitations": "Order execution: Orders can be executed only in the primary account currency"; "Multi-currency: Multi-currency accounts are not currently supported through the API."
- Row 10, "Function-Specific Limits": "there is a maximum of 50 pending orders allowed per ticker, per account."; "All rate limits are applied on a per-account basis, regardless of which API key is used or which IP address the request originates from."

## [4] Trading 212 Public API reference, operation pages
URLs: https://docs.trading212.com/api/orders/placemarketorder, .../placelimitorder, .../placestoporder, .../placestoporder_1, .../orders, https://docs.trading212.com/api/accounts/getaccountsummary, https://docs.trading212.com/api/positions/getpositions, https://docs.trading212.com/api/instruments/instruments, https://docs.trading212.com/api/pies-(deprecated)

- Row 9 (market order): "Important: In this beta version, this endpoint is not idempotent . Sending the same request multiple times may result in duplicate orders. Rate limit: 50 req / 1m0s"
- Row 9 (order schema): "Placing orders by value is not currently supported via the API"; "The API currently only supports placing orders by QUANTITY."; time validity "Enum: "DAY" "GOOD_TILL_CANCEL""
- Row 10: limit order "Rate limit: 1 req / 2s"; stop order "Rate limit: 1 req / 2s"; stop-limit order "Rate limit: 1 req / 2s"; get pending orders "Rate limit: 1 req / 5s"; account summary "Rate limit: 1 req / 5s"; positions "Rate limit: 1 req / 1s"; instruments "Rate limit: 1 req / 50s"
- Row 14 (Pies): "Deprecation notice: The current state of the Pies API, while still operational, won't be further supported and updated."

## [5] Trading 212 Help Centre, "Trading 212 API key" (updated 2026-12-10)
URL: https://helpcentre.trading212.com/hc/en-us/articles/14584770928157-Trading-212-API-key

- Row 9: "You can place Market Orders via the Trading 212 API for live accounts. You can place Limit, Stop and Stop Limit orders via the Trading 212 API for live accounts."
- Background: "Restrict access to trusted IPs (recommended) : limits access only to the IPs or CIDR ranges you provide."

## [6] Trading 212 Help Centre, account currency articles
URLs: https://helpcentre.trading212.com/hc/en-us/articles/360007308078 (updated 2026-12-02); https://helpcentre.trading212.com/hc/en-us/articles/11700242769565 (updated 2026-12-05); https://helpcentre.trading212.com/hc/en-us/articles/360008603397; https://helpcentre.trading212.com/hc/en-us/articles/11669719976093

- Row 7: "Can I change my account's primary currency? No. Once you create an account, its base currency cannot be changed."
- Row 7: "During account creation, you will see a list of all available base currencies. Currencies may vary based on your geolocation."
- Row 7: "Can I have two accounts on the platform? No. It is not allowed to have two separate accounts on our platform."
- Row 7: "We support GBP, USD, EUR, CHF, DKK, NOK, PLN, SEK, CZK, RON, HUF, CAD, AUD. [...] The available currencies may differ depending on your country of residence."

## [7] Trading 212 Help Centre, "What are the supported countries?" (updated 2026-12-10)
URL: https://helpcentre.trading212.com/hc/en-us/articles/12933782261917

- Row 8: "Based on your country of residence, your newly created account would be under one of our four entities." Czech Republic is listed under "Trading 212 Markets Ltd."
- Row 8 (page footer): "Trading 212 Markets Ltd. is authorised and regulated by the Cyprus Securities and Exchange Commission ( License number 398/21 )."

## [8] (merged into [7])

## [9] Trading 212 Help Centre, "Can I trade with fractional shares?" (updated 2026-11-30)
URL: https://helpcentre.trading212.com/hc/en-us/articles/9511997937437

- Row 11: "Fractional Market, Limit, Stop and Stop Limit orders are all supported."; "When placing a Limit, Stop or Stop-Limit order for fractional shares, you will only be able to set it by number of shares."; precision table row "100 to below 1,000 | 4" (maximum decimal places).
- Row 12: "We guarantee the best execution for you by executing all fractional share orders internally and matching the price for whole shares on the reference exchange. No spread is applied."

## [10] Trading 212 Help Centre, AutoInvest and Pies articles
URLs: https://helpcentre.trading212.com/hc/en-us/articles/360014192518 (updated 2026-10-12); https://helpcentre.trading212.com/hc/en-us/articles/30668804460061 (updated 2026-11-30); https://helpcentre.trading212.com/hc/en-us/articles/30661163244317 (updated 2026-12-10); https://helpcentre.trading212.com/hc/en-us/articles/34159237080861 (updated 2026-12-03)

- Row 15: "For now, AutoInvest places orders at 07:00 AM (GMT) in your local time zone."
- Row 15: "Free funds: If you are registered under Trading 212 UK Ltd, Trading 212 Markets Ltd., Trading 212 EU, or Trading 212 AU Pty Ltd., you can use your account’s available free funds by selecting Free funds as your payment method."
- Row 15: "All orders in Pies are placed in your account’s primary currency."; "Pies & AutoInvest: Currently, Pies support only your account's primary currency. If a Pie contains assets denominated in a different currency, an automatic conversion will take place and the standard FX fee will apply."

## [11] Trading 212 Markets Ltd, "Pies and AutoInvest Terms", last updated 02.12.2026
URL: https://www.trading212.com/legal-documentation/cy/invest/Pies-and-AutoInvest-Terms_EN.pdf (sha256 d6c3662499e2b61cf9df4abd0cfdbded70621d81f6b7814e9d596af7021bc527)

- Row 15, clause 4.1, p. 6: "AutoInvest enables you to set up recurring investments on a schedule chosen by you."
- Row 15, clause 4.2, p. 6: "AutoInvest is an execution-only service; Trading 212 does not exercise any discretion over the timing, selection or allocation of your investments under AutoInvest."
- Row 15, clause 4.10, p. 7: "Each recurring investment is directed to a single Financial Instrument chosen by you."
- Clause 3.9, p. 5: "Pies do not support limit orders or stop orders."

## [12] Trading 212 Markets Ltd, "Order Execution Policy", last updated 08.10.2026
URL: https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf (sha256 ccc4ca55a5bc8ba748e20362dcfd0e965b0674a49992d1d7e4e5e556e193456b)

- Row 12, clause 10.3, p. 4: "When Orders are being executed through Trading 212’s Systematic Internaliser , this means that Trading 212 facilitates the execution of client orders by executing them from its own inventory, rather than routing them to external venues."
- Row 12, clause 11.2: indicative venues "(a) Trading 212 Markets Limited (Systematic Internaliser) (b) Trading 212 Markets (Ireland) Limited (Systematic Internaliser) (c) Interactive Brokers Ireland Limited (d) J.P. Morgan SE"
