# Quote archive

**Backfilled on 2026-12-10 after the run** (the run itself did not store a quote archive). Each
source below was re-opened on the afternoon of 2026-12-10 (Prague time). Excerpts were read
from raw text: PDFs via pdftotext, pages via curl or, for JavaScript pages, the rendered page
text in headless Chromium (tabs and FAQ items opened where needed). They show what the source
said on the backfill date, not necessarily at the time of the run (09:00 CET); fee pages change.
The run's findings were not changed. Sources that could not be re-opened are marked. Source
numbers match the Sources list in the README. "[...]" marks an omission. Table cells are
separated by " | " where the page text ran them together.

## [1] Interactive Brokers Ireland, "Commissions: Stocks, ETFs, Warrants"
URL: https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php
Accessed: 2026-12-10 (backfill), Europe tab opened
- Germany table (row 1), columns Tiered | Fixed - IB SmartRouting | Fixed - Direct Routing | (SWB) | (GETTEX): "≤ 50,000,000 | 0.05% of Trade Value | 0.05% of Trade Value | 0.10% of Trade Value | 0.12% of Trade Value | 0.05% of Trade Value" / "Minimum per order (shares) | EUR 1.25 | EUR 3.00 | EUR 4.00 | EUR 6.00 | EUR 3.00" / "Minimum per order (fractional shares) | EUR 1.25 | EUR 1.25" / "Maximum per order (shares) | EUR 29.00 | None | None | None | None"; then "Third Party Fees: Exchange Fees, Clearing Fees, Regulatory Fees".
- United States table (row 2), columns Tiered | Fixed: "≤ 300,000 | USD 0.0035 | USD 0.005" / "Minimum per order (shares) | USD 0.35 | USD 1.00" / "Maximum per order | 1% of Trade Value | 1% of Trade Value"; "Third Party Fees: Regulatory Fees, Exchange Fees, Clearing Fees, Pass-Through Fees".

## [2] Interactive Brokers Ireland, "Commissions Spot Currencies"
URL: https://www.interactivebrokers.ie/en/pricing/commissions-spot-currencies.php
Accessed: 2026-12-10 (backfill)
- Table (row 3): "≤ 1,000,000,000 | 0.20 basis point * Trade Value" / "Minimum per order | Tier I - USD 2.00 | Tier II - USD 1.50 | Tier III - USD 1.25 | Tier IV - USD 1.00"
- Notes (row 3): "For currency trades executed under the auto currency conversion service, IB will typically add or subtract (at its discretion) 0.03% to the exchange rate that would otherwise apply."

## [3] Interactive Brokers, "IBKR API"
URL: https://www.interactivebrokers.com/en/trading/ib-api.php
Accessed: 2026-12-10 (backfill)
- (row 4): "Automate algorithmic trading strategies, advanced programmatic investing or trading systems."
- "Our API Offerings" (row 4): "Web API Our modern REST API offers access to our largest breadth of capabilities. [...] WebSocket streaming for real time capabilities [...]"
- (row 4): "Our trading oriented API allows you to develop applications in C++, C#, Java, Python, ActiveX, RTD or DDE." / "IBKR's FIX connection lets institutions create trading systems [...]"
- Site menu on the same page (row 4): "Paper Trading Try IBKR risk-free with simulated funds." (no separate "Paper Trading" section was found in the page body in the backfill).

## [4] LYNX (CZ), "Poplatky"
URL: https://www.lynxbroker.cz/poplatky/
Accessed: 2026-12-10 (backfill), FAQ items opened
- "Akcie" box (row 5): "Evropské akcie (Tradegate | TGATE) (v EUR) 1,00 EUR + 0,15 % z hodnoty transakce Maximum: 99,00 EUR" / "US akcie (Nasdaq | NDAX) (v USD) 0,01 USD za akcii Minimum: 5,00 USD Maximum: 2 % z hodnoty transakce"
- FAQ "Jak jsou mé peníze chráněny?" (row 5): "LYNX je partnerem společnosti Interactive Brokers Ireland („IBIE“). [...] Pokud si otevřete účet skrze LYNX, otevřete si tím účet u IBIE."
- FAQ (row 5): "Pro otevření investičního účtu není stanoven žádný minimální vklad."

## [5] XTB, "Tabulka poplatků a provizí XTB ze dne 20. října 2026" (PDF)
URL: https://www.xtb.com/cz/soubory/tabulkapoplatkuaprovizi20102026.pdf
Accessed: 2026-12-10 (backfill)
- Section 1, OMI (row 6): "Poplatek platný před dosažením obratu 100 000 EUR [...] 0%, minimálně 0 EUR | 0.2%, minimálně 10 EUR | 0,5%" (the last cell is the currency-conversion fee).
- Section 2 (row 6): "Poplatek za převod měny při převodu prostředků mezi peněžními účty v různých měnách [...] 0,8 % z hodnoty převodu provedeného o víkendech a svátcích z účtu v CZK"
- Footnote (row 6): "Pouze pokud jsou následující dvě podmínky splněny, tak je účtován měsíční poplatek ve výši 10 EUR: a) v posledních 365 dnech nedošlo k otevření nebo uzavření pozice na účtu Zákazníka, a b) během posledních 90 dnů nebyl na účet proveden žádný vklad peněžních prostředků."

## [6] XTB help centre (CY), "Does XTB offer investment automation tools?"
URL: https://www.xtb.com/cy/help-center/our-platforms-6-3/does-xtb-offer-investment-automation-tools
Accessed: 2026-12-10 (backfill)
- (row 7): "Automated strategies (Expert Advisors) We do not provide automated trading strategies (Expert Advisors). API API access is no longer available. The service was discontinued on March 14, 2025. [...] Copy trading We currently do not offer copy trading."

## [7] Trading 212 Help Centre, "What are the fees in the Invest, ISAs, and SIPP?"
URL: https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs
Accessed: 2026-12-10 (backfill)
- (row 8): "The only fee Trading 212 can charge your Invest, ISAs, and SIPP is the FX Fee. FX fee: 0.15% Trading commission: Free Custody Fee: Free"

## [8] Trading 212 Help Centre, "What is the FX fee? (Invest & Stocks ISA)"
URL: https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA
Accessed: 2026-12-10 (backfill)
- (row 9): "When executing an order with an instrument in a different currency, the value of the trade will be converted to the stock's currency using the spot exchange rate + 0.15% FX fee."
- (row 9): "If you buy or sell instruments in a pie that are in another currency, you will still pay the 0.15% fee."

## [9] Trading 212 Help Centre, "What are the fees for funding my account?"
URL: https://helpcentre.trading212.com/hc/en-us/articles/360007139838
Accessed: 2026-12-10 (backfill)
- (row 8): "Funding your account via Card payments, Google Pay, Apple Pay, OpenBankingPL or Klarna (formerly known as Sofort), is fee-free until you have deposited 2,000 GBP/EUR in total. Once the limit is reached, a fee of 0,7% will apply."

## [10] Trading 212 Help Centre, "Is there an inactivity fee?"
URL: https://helpcentre.trading212.com/hc/en-us/articles/360007303418-Is-there-an-inactivity-fee
Accessed: 2026-12-10 (backfill)
- (row 8): "No. There are no inactivity fees associated with your Trading 212 account."

## [11] Trading 212 Public API documentation
URLs: https://docs.trading212.com/api ; orders section now at https://docs.trading212.com/api/orders
(the run's URL https://docs.trading212.com/api/equity-orders returned "404 No page at this address" in the backfill)
Accessed: 2026-12-10 (backfill)
- General Information (row 10): "This API is currently in beta and is under active development." / "The API described here is enabled and usable only for Invest and Stocks ISA account types."
- API Environments (row 10): "Paper Trading (Demo): https://demo.trading212.com/api/v0 Live Trading (Real Money): https://live.trading212.com/api/v0"
- Function-Specific Limits (row 10): "there is a maximum of 50 pending orders allowed per ticker, per account."
- Orders section (row 10): "POST /api/v0/equity/orders/limit POST /api/v0/equity/orders/market POST /api/v0/equity/orders/stop POST /api/v0/equity/orders/stop_limit"
- Orders section, "⚠️ Order Limitations" (relevant to row 9, see discrepancies): "Orders can be executed only in the main account currency"

## [12] DEGIRO (CZ), "Poplatky"
URL: https://www.degiro.cz/poplatky
Accessed: 2026-12-10 (backfill)
- Overview (row 11): "Akcie ZA OBCHOD USA KOMISE €1 + MANIPULAČNÍ €1 [...] ETFs ZA OBCHOD Základní výběr KOMISE €0 + MANIPULAČNÍ €1 Globální KOMISE €2 + MANIPULAČNÍ €1"
- (row 11): "Platí manipulační poplatek ve výši 1 EUR pro všechny produkty s výjimkou Tradegate (Akcie) a Opcí a Futures (kromě OMX Nordics)."

## [13] DEGIRO, "Přehled poplatků" (PDF) and [14] DEGIRO, "Klientská smlouva" (PDF)
URLs: https://www.degiro.cz/data/pdf/cs/Prehled_poplatku.pdf ; https://www.degiro.cz/data/pdf/cs/Client_Agreement.pdf
Accessed: 2026-12-10 (backfill) — **not accessible**: both URLs returned an HTML page titled
"DEGIRO – Location warning" instead of the PDF from the backfill environment. No excerpts for
the PDF parts of row 11 (XETRA "€ 3.90", AutoFX "0.25%", "€ 2.50 za kalendářní rok") or for row 12.

## [15] Fio banka, "Ceník základních služeb" (PDF)
URL: https://www.fio.cz/docs/cz/C_zaklad_261209.pdf
Accessed: 2026-12-10 (backfill)
- Part I (E) XETRA (row 13): "Poplatek za obchod v objemu do 1400 EUR včetně € 3,95 Poplatek za obchod v objemu od 1400,01 EUR do 3000 EUR včetně € 4,95 Poplatek za obchod v objemu nad 3000 EUR 0,15 % z objemu, min. € 6,95"
- Part I (C) USA (row 13): "Obchod do 100 kusů včetně $ 7,95 Obchod nad 100 kusů $ 9,95"
- Part I (A) BCPP (row 13): "Akční zvýhodněná sazba Poplatek za obchod 0,35 % z objemu obchodu, min. 40 Kč / max. 1.190 Kč" and footnote "Standardní poplatková sazba bez akční slevy je 0,40 % z objemu obchodu, min. 40 Kč / max. 1.190 Kč."

## [16] Fio banka, "Devizové konverze"
URL: https://www.fio.cz/akcie-investice/dalsi-sluzby-fio/devizove-konverze
Accessed: 2026-12-10 (backfill), "Kurzovní lístek platný od: 09:00"
- EUR row (row 14), columns Měna | Množství | Nakupujeme | Prodáváme | Kurz ČNB | Vůči kurzu ECB nákup | prodej: "EUR EMU 1 23,73745 25,18055 24,45000 -2.92617% +2.97536%" (same figures as in the run, same day).
- (row 14): "[...] provádět konverzi za aktuální a výhodnější kurzy [...] a to pro objemy nad 10 tis. USD (a ekvivalent v jiných měnách)."

## [17] Saxo (CZ), "Ceník akcií"
URL: https://www.home.saxo/cs-cz/rates-and-conditions/stocks/commissions
Accessed: 2026-12-10 (backfill), rendered page
- "Poplatky za úschovu" (row 15): "Poplatek za úschovu p.a. Classic účet | Platinum účet | VIP účet Akcie a ETF/ETC 0.15 % | 0.12 % | 0,09 %"
- DPH (row 15): "Poplatky za úschovu jsou službou podléhající DPH [...] Pro fyzické osoby Bydliště v EU: Bude uplatněna dánská DPH ve výši 25 %."
- Commission tables did load in the backfill, e.g. "NASDAQ 0,08% (min. 1 USD)" and "Prague Stock Exchange 0,25% (min. 75 CZK)" for Classic (the run could not read them).

## [18] Saxo developer portal
URL: https://www.developer.saxo/
Accessed: 2026-12-10 (backfill)
- (row 15): "SaxoOpenAPI Access Saxo's complete trading engine from a single API Modern REST API combined with streaming updates, secured by SAML2/OAuth 2.0"

## [19] Kraken, "Fee Schedule" and "Kraken Pro fees"
URLs: https://www.kraken.com/features/fee-schedule ; https://www.kraken.com/pro/fees (served in Czech)
Accessed: 2026-12-10 (backfill)
- Kraken Pro table (row 16), columns Úroveň | Spot objem za 30 dní (USD) | [...] | Spot tvůrce | Spot příjemce: "1 $0+ [...] 0.40% 0.80%" / "2 $2.5K+ [...] 0.30% 0.60%"
- Fee schedule, "Poplatky Kraken" (row 16): "Kraken účtuje obchodní poplatek 1 % u okamžitých a opakujících se obchodů a poplatek 1,5 % u vlastních příkazů. U malých okamžitých obchodů činí poplatek místo 1 % nejvýše 2 $."

## [20] Coinmate, "Fees"
URL: https://coinmate.io/fees
Accessed: 2026-12-10 (backfill), rendered page text (raw text, not a summarising tool)
- "Poplatky za Pokročilé obchodování" (row 17): "30denní objem obchodování Taker Maker < 10 000 EUR 0,60% 0,40%"
- "Vklady a výběry" (row 17): "CZK - Bankovní převod (jednorázový i pravidelný) 0 75 CZK" (deposit fee 0, withdrawal fee 75 CZK)
- Site menu (row 17): "API služby"

## [21] ESMA Interactive Single Rulebook, MiFIR Art. 39a
URL: https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifir/article-39a-prohibition-receiving-payment
Accessed: 2026-12-10 (backfill)
- Art. 39a(1) (row 18): "Investment firms acting on behalf of retail clients [...] shall not receive any fee, commission or non-monetary benefit from any third party for executing orders from those clients on a particular execution venue or for forwarding orders of those clients to any third party for their execution on a particular execution venue ('payment for order flow')."
- Art. 39a(2) (row 18): "[...] may exempt investment firms under its jurisdiction from the prohibition laid down in paragraph 1 until 30 June 2026 [...]"

## [22] AFM, "AFM examines quality of order execution on PFOF trading venues"
URL: https://www.afm.nl/en/sector/actueel/2022/februari/kwaliteit-orderuitvoering-pfof
Accessed: 2026-12-10 (backfill)
- (row 19): "The study has shown that the examined PFOF venues consistently produce worse execution prices for retail clients."
- (row 19): "the AFM performed an initial analysis of two PFOF trading venues and one non-PFOF trading venue. All three trading venues are used by low-cost neobrokers operating in multiple European countries."

## [23] ČNB, "Kurzy devizového trhu", 09.12.2026 No. 236
URL: https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt?date=09.12.2026
Accessed: 2026-12-10 (backfill)
- Header and EUR row: "09.12.2026 #236" / "EMU|euro|1|EUR|24,450"

## [24] Trading 212 Help Centre, multi-currency article
URL: https://helpcentre.trading212.com/hc/en-us/articles/11669719976093
Accessed: 2026-12-10 (backfill)
- (row 9): "[...] to hold money and trade in multiple currencies. This means you will no longer have to convert money and incur FX fees each time you trade in a different currency."
- (row 9): "We support GBP, USD, EUR, CHF, DKK, NOK, PLN, SEK, CZK, RON, HUF, CAD, AUD." / "The available currencies may differ depending on your country of residence."

## Discrepancies and notes found during the backfill (for the 21:00 review)
1. Rows 9 and 10 (Trading 212): the API orders section says "Orders can be executed only in the
   main account currency". So the multi-currency way of avoiding the 0.15 % FX fee (row 9) may
   not be available to a bot using the Public API; an API order in an instrument quoted in
   another currency would then pay the FX fee. Not checked further.
2. Row 10 cites https://docs.trading212.com/api/equity-orders, which now returns 404; the order
   endpoints are at https://docs.trading212.com/api/orders.
3. Row 13 (Fio, Prague Stock Exchange 0.35 %) is a promotional rate; the price list states the
   standard rate without the discount is 0.40 %, min. 40 CZK, max. 1 190 CZK.
4. Row 17 (Coinmate) was capped at medium because the run read it only through a summarising
   tool; the backfill read the raw rendered page and the figures match.
5. Row 15: Saxo commission tables were readable in the backfill (see [17]).
