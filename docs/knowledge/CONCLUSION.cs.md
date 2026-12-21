# Může retailový obchodní bot porazit buy-and-hold? Výsledky pro českého soukromého investora po nákladech a daních

**Závěrečná zpráva výzkumné fáze projektu EvilTrade**

_Český překlad. Závazná je anglická verze [CONCLUSION.md](CONCLUSION.md); pokud se obě liší,
platí anglická. Překlad přidán 2026-12-21 na přání vlastníka._

- Pro: vlastníka projektu (fyzická osoba, daňový rezident České republiky)
- Zpracoval: výzkumný systém EvilTrade (plánované výzkumné běhy AI s denním ověřováním),
  syntéza 2026-12-21
- Období výzkumu: 2026-12-09 až 2026-12-20 (11 dní, 67 výzkumných běhů, 12 plánovacích běhů,
  11 revizních běhů)
- Stav: **konečný**. Výzkumná fáze skončila rozhodnutím vlastníka 2026-12-21
  (U-24 = A, viz [DECISIONS.md](DECISIONS.md)). Všechny plánované běhy jsou vypnuté.
- Repozitář: vše, co se zde cituje, je v `docs/knowledge/`; složky běhů jsou odkazované jako
  `[MM/HHMM]`, například [19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md).

---

## Abstrakt

**Otázka.** Může automatický obchodní systém, který provozuje český soukromý investor, porazit
nákup a držení (buy-and-hold) globálního akciového indexového ETF ve *výnosu*, a to po všech
obchodních nákladech a české dani z příjmů fyzických osob, při velikosti účtu od 2 000 Kč do
1 000 000 Kč, na jakémkoli horizontu od intradenního po víceletý a v rámci rizikových limitů
vlastníka (páka standardně nejvýše 1×, stop při propadu o 20 %)?

**Metoda.** Jedenáct dní předem registrovaných výzkumných běhů, z nichž každý směl používat jen
důvěryhodné zdroje s přesným místem v textu a omezenou mírou jistoty, doplněných vlastními
backtesty na licenčně čistých datech (knihovna Kennetha Frenche, úrovně indexů MSCI, faktorová
data AQR, vypořádací ceny Eurexu a CME, oficiální výnosy dluhopisů), společným modelem nákladů
a daní (`tools/benchmark.py`), backtestovacím rámcem bezpečným vůči pohledu do budoucnosti
(`tools/backtest/`), nepřepisovatelným registrem testů a deflovaným Sharpeho poměrem (DSR)
počítaným podle jedné pevné, poctivé konvence. Každý vedoucí závěr napadl alespoň jeden běh
„ďáblova advokáta“, střídavě s pozitivním a negativním cílem. Denní revize znovu otevírala
zdroje a potvrdila 333 z 349 kontrolovaných tvrzení (95 %); žádné nebylo shledáno nepravdivým.

**Výsledky.** Žádný návrh neporazí benchmark (Vanguard FTSE All-World UCITS ETF, VWCE)
v základním scénáři při žádné velikosti účtu ani na žádném horizontu. Vysvětlují to čtyři
nezávislé překážky. (1) *Výhoda (edge)*: publikované prediktory výnosu ztrácejí po zveřejnění
asi 58 % výnosu, nejlépe doložené intradenní a overnight efekty jsou stejně velké jako jejich
náklady nebo od roku 2021 zmizely a trend following, carry a strategie nízkého rizika vydělávají
své prémie jako diverzifikaci, nikoli jako vyšší výnos než akcie. (2) *Daně*: benchmark je po
třech letech osvobozený (§ 4 odst. 1 písm. u) zákona o daních z příjmů), zatímco každý aktivní
účet platí 15 % z čistého zisku každého roku bez možnosti převést ztrátu; už to samo stojí asi
1,1 až 1,5 procentního bodu ročně hrubého výnosu při běžné volatilitě a až 4,6 bodu
u volatilních strategií. (3) *Statistika*: při poctivém počtu testů dosahuje nejlepší kandidát
DSR 0,66 (0,74 při nejshovívavější kombinaci), daleko od potřebných 0,95, a 12 až 24měsíční
dopředný test nedokáže odhalit výhodu 1 až 3 body (80% síla testu by vyžadovala 61 až 564 let).
(4) *Základní míry*: živá data regulátorů ukazují, že 62 % retailových klientů obchodujících
přes algoritmy a 67 % copy traderů prodělalo (Austrálie, FY24), a Sharpeho poměry
backtestovaných strategií klesly z mediánu 1,20 na 0,31 v živém provozu. Nejbližší kandidát,
long-only portfolio evropských mid-cap akcií podle momenta, potřebuje 9,77 % hrubého výnosu
ročně proti základnímu odhadu 8,5 %, za deset let skončí na 1 000 000 Kč asi o 187 000 Kč pozadu
a neprošel prvním předem registrovaným testem na nepoužitých regionech (−1,69 bodu ročně čistého).

**Závěr.** Pro tohoto investora se aktivní obchodování nevyplácí; automatizace není výhoda.
Nejlépe doložená strategie je ta, kterou už používá: každý měsíc koupit široké, akumulační,
měnově nezajištěné celosvětové akciové ETF, každý vklad hned investovat, v poklesu neprodávat
a každý lot držet déle než tři roky. Výzkumná fáze je uzavřená, se jmenovitými spouštěči, kdy ji
znovu otevřít (oddíl 8). Jistota hlavního závěru je **střední**: absence vítěze stojí na několika
nezávislých recenzovaných a primárních zdrojích, kdežto většina číselných projekcí jsou vlastní
výpočty (nízká jistota).

**Klíčová slova:** retailové algoritmické obchodování, buy-and-hold, transakční náklady, česká
daň z příjmů, time-series momentum, faktorové investování, deflovaný Sharpeho poměr,
přeučení backtestu (overfitting), řízení propadu

---

## 1. Úvod

### 1.1 Motivace a otázka

Projekt začal 2026-12-09 jednoduchým cílem: vybudovat znalostní bázi o automatickém
burzovním obchodování, která později povede stavbu obchodního bota. Vlastník od začátku
stanovil tři trvalá pravidla: dlouhodobá udržitelnost, žádné hazardování a poctivý benchmark.
Každá strategie se musela srovnat s nákupem a držením levného indexového ETF *po poplatcích
a českých daních* a výzkum směl výslovně dojít k závěru, že se aktivní obchodování nevyplácí
([DECISIONS.md, User constraints](DECISIONS.md#user-constraints)).

Vlastník otázku během výzkumu dvakrát zpřesnil:

1. **2026-12-14, změna směru 1.** Vlastník už sám investuje měsíčně, takže pasivní nebo
   „hlídací“ bot je mu k ničemu. Bot měl sloužit k *aktivnímu obchodování, které porazí
   buy-and-hold ve výnosu*. Samotné nižší riziko se za úspěch nepočítá.
2. **2026-12-15, změna směru 2.** Limit účtu se zvýšil z 50 000 až 100 000 Kč na 500 000 Kč
   (v krajním případě 1 000 000 Kč). Povolen byl jakýkoli horizont, preferovaně intradenní
   „kvůli dynamice“. Výzkum měl najít dlouhodobě ziskový přístup, otestovat ho na historii
   a doporučit velikost účtu s odhady výnosu pro každou velikost.

Konečná výzkumná otázka tedy zní:

> *Existuje automatická strategie na jakémkoli horizontu, na jakémkoli trhu dostupném české
> fyzické osobě, při 2 000 až 1 000 000 Kč, s pákou nejvýše 1× (na žádost vlastníka testováno
> i 2× až 3×) a se stopem při propadu o 20 %, u níž lze očekávat, že po všech nákladech
> a české dani skončí před buy-and-hold VWCE?*

### 1.2 Přínos

Tato zpráva se od obecných shrnutí typu „většina obchodníků prodělává“ liší ve čtyřech věcech:

- Každého kandidáta oceňuje **skutečnou nákladovou a daňovou situací vlastníka**: ceníky
  Trading 212 a Interactive Brokers Ireland, měřené spready na Xetře, pravidlo IBKR pro úročení
  hotovosti u futures, český časový test 3 let a odpověď vlastníka, že se na roční osvobození
  100 000 Kč nelze spolehnout, protože prodává cenné papíry i jinde (U-14).
- **Daně bere jako plnohodnotný náklad.** Pro českého investora je asymetrie mezi ETF
  osvobozeným po 3 letech a každoročně daněným aktivním účtem zhruba stejně velká jako výhoda
  většiny publikovaných strategií.
- Každý test **předem registruje**, vede **registr testů** a uvádí **deflovaný Sharpeho poměr**
  podle jedné konvence, takže absence vítěze není artefaktem toho, že se testovalo příliš málo
  nápadů, a šťastný vítěz by nebyl zaměněn za skutečného.
- Výsledek převádí na **peníze v čase** pro každou velikost účtu (oddíl 5.7), což byl doplněný
  cíl vlastníka z 2026-12-10.

---

## 2. Související literatura

Zjištění stojí na pěti proudech publikované práce. Citují se jen zdroje, které některý běh
skutečně otevřel; úplné reference jsou v oddílu 11.

**Retailoví obchodníci v průměru prodělávají a trvalí vítězové jsou vzácní.** Na úplných datech
tchajwanského trhu trpí souhrnné portfolio individuálních investorů ročně výkonnostní ztrátou
3,8 procentního bodu (Barber, Lee, Liu a Odean 2009) a méně než 1 % denních obchodníků
překonává trh trvale, a to koncentrovaným výběrem akcií s prodeji nakrátko, nikoli mechanickým
pravidlem (Barber a kol. 2014;
[10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md),
[15/0300](runs/20261215T0300_DA-Intraday-Algo-Steelman/README.md)). Brazilští denní obchodníci
(Chague, De-Losso a Giovannetti 2020) a indičtí obchodníci s deriváty (SEBI 2024, 2026: 93 %
individuálních obchodníků s F&O prodělalo ve FY22 až FY24) vykazují stejný vzorec. Regulátoři EU
uvádějí, že 74 % až 89 % retailových CFD účtů prodělává (ESMA 2018). Pro automatizované retailové
obchodování konkrétně dává zpráva ASIC Report 828 (2026) první přímé živé číslo: ve FY24 bylo
ve ztrátě 62,22 % z 8 873 retailových klientů obchodujících přes algoritmy a 66,53 % z 26 243
copy traderů, proti 68,42 % všech retailových klientů
([20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Publikované výhody slábnou.** Napříč 97 průřezovými prediktory jsou výnosy mimo vzorek o 26 %
nižší a po zveřejnění o 58 % nižší (McLean a Pontiff 2016). Co zbývá, soustředí se do malých,
nelikvidních akcií, kde to pohltí obchodní náklady (Novy-Marx a Velikov 2016; Chen a Velikov
2020). Produktové smart-beta indexy po spuštění vydělaly mírně zápornou alfu a zisky strojového
učení pocházejí z velké části z mikrokapitalizací, krátkých pozic a vysokého obratu
([11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md)).

**Trend following je diverzifikátor, ne zdroj výnosu.** Time-series momentum je robustní
přes století i mnoho trhů (Moskowitz, Ooi a Pedersen 2012; Hurst, Ooi a Pedersen 2017) a pomohlo
v 8 z 10 největších propadů portfolia 60/40 od roku 1880. Jeho publikované výnosy ale pocházejí
z portfolií s pákou několikanásobku vlastního kapitálu (z původní studie vychází asi 3,8×
hrubého nominálu), živé fondy managed futures vydělaly po poplatcích zhruba výnos
pokladničních poukázek (Bhardwaj, Gorton a Rouwenhorst 2014) a jednoduchá pravidla časování
jednoho indexu ztrácejí za století 0,4 až 0,7 bodu ročně a po zveřejnění víc (Zakamulin 2014;
Huang a kol. 2020;
[11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md),
[16/0900](runs/20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md)).

**Backtesty nadhodnocují živé výsledky.** Bez kontroly počtu testů je nejlepší backtest
zkreslený nahoru; deflovaný Sharpeho poměr (Bailey a López de Prado 2014) a pravděpodobnost
přeučení backtestu (Bailey a kol. 2015) to korigují. U 888 algoritmů Quantopianu backtestové
Sharpeho poměry živé výsledky téměř nepředpovídaly (Wiecki a kol. 2016) a bankovní strategie
„alternativní bety“ klesly z mediánu Sharpeho poměru 1,20 v backtestech na 0,31 naživo
(Suhonen, Lennkh a Perez 2017;
[16/1200](runs/20261216T1200_Backtest-Harness-Design/README.md),
[20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Kdo trh poráží a proč.** Trvalí vítězové vyhrávají rychlostí (závody vysokofrekvenčního
obchodování rozhodují mikrosekundy; Aquilina, Budish a O'Neill 2020), tvorbou trhu (Virtu: jeden
ztrátový den z 1 238), vzácnou dovedností s omezenou kapacitou, kterou si nechává správce,
nikoli investoři (Berk a van Binsbergen 2015), nebo levnou pákou a trpělivostí (Frazzini,
Kabiller a Pedersen 2018). Nadvýkonnost podílových fondů nepřetrvává lépe než náhoda (Fama
a French 2010; Barras, Scaillet a Wermers 2010). Žádný z těchto zdrojů zisku není soukromému botovi
dostupný ([17/1100](runs/20261217T1100_Who-Beats-The-Market-Small-Trader-Edge/README.md)).

---

## 3. Výchozí situace

### 3.1 Investor

Fyzická osoba, český daňový rezident, zaměstnanec, obchoduje jako nepodnikající osoba podle
§ 10 zákona o daních z příjmů. Už sám měsíčně investuje do ETF, drží kryptoměny a neprodává je
(U-17) a prodává cenné papíry i mimo tento projekt (U-14), takže roční osvobození 100 000 Kč
pro cenné papíry není v žádném výpočtu k dispozici. Uvádí, že by v poklesu neprodával a spíš by
přikoupil (U-11). Má vlastní serverovou infrastrukturu (náklad na hosting 0), účet u Trading 212
s CZK jako primární měnou a jinde dlouhodobý penzijní produkt (DIP); peníze v tomto projektu
musí zůstat likvidní.

### 3.2 Riziková pravidla vlastníka

- Propad o 20 % od vrcholu účtu zastaví obchodování (2026-12-15); jeden automatický restart,
  když je závěr měsíce zpět nad 10měsíčním průměrem, druhý stop čeká na něj (U-23).
- Páka nejvýše 1×; 2× až 3× testováno na jeho žádost, ale neschváleno pro živý provoz.
- CFD vyloučeny; futures, opce a kryptoměny povoleny.
- Nejprve bezplatná data, placená data jednorázově zhruba do 100 USD, pokud je to odůvodněné.
- Žádné živé peníze, dokud strategie neprojde historickou bránou; jakýkoli živý test nejvýše
  5 000 Kč, posuzovaný jen podle mechaniky a nákladů, nikdy podle zisku (U-7, U-18).

### 3.3 Benchmark

**Vanguard FTSE All-World UCITS ETF (USD) Accumulating, ISIN IE00BK5BQT80, ticker VWCE na Xetře,
obchodovaný v EUR**: irský, fyzicky replikující, rozvinuté i rozvíjející se trhy, průběžné
náklady 0,14 % (od 28. července 2026), tracking difference za 5 let zhruba 0
([10/1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md),
[14/0600](runs/20261214T0600_DA-VWCE-Unhedged-Right-Instrument/README.md)). Držený u Trading 212
stojí za deset let zhruba 0,17 % ročně včetně jednorázové konverze měny 0,15 % a spreadu na
Xetře 2 až 4 bazické body za nákup a prodej
([11/1500](runs/20261211T1500_Real-Spreads-Small-Orders/README.md)). Zisky jsou osvobozené
u lotů držených déle než tři roky. Žádné celosvětové UCITS ETF ho nepřekoná o víc než zhruba
±0,15 bodu ročně; Amundi Prime All Country World a SPDR MSCI ACWI jsou rovnocenné.

### 3.4 Velikosti účtu a scénáře

Hodnoceno bylo sedm standardních velikostí: 2 000 a 5 000 Kč (test), 50 000 a 100 000 Kč
(původní cílové velikosti), 250 000, 500 000 a 1 000 000 Kč (po změně směru 2). Protože budoucí
výnos akcií nikdo nezná, každé srovnání se uvádí na mřížce ročního výnosu benchmarku 0, 4, 7
a 10 %, za 1 a 3 roky, s 20% volatilitou strategie i bez ní ([BENCHMARK.md](BENCHMARK.md)).
Základním scénářem je 7 %.

---

## 4. Metody

### 4.1 Výzkumný proces

Každý den plánovací běh vybral šest témat podle hodnoty informace pro otevřená rozhodnutí
(D1 až D7 v [DECISIONS.md](DECISIONS.md)); šest výzkumných běhů odpovědělo každý na jednu otázku;
večerní revize je ověřila. Pravidla jsou v [PROTOCOL.md](PROTOCOL.md). Pojistky procesu:

- **Předregistrace.** Každý běh zapsal hypotézu, kritéria vyvrácení a plán hledání (včetně
  hledání opačné odpovědi) do svého startovního commitu ještě před výzkumem; revize to
  kontrolovala v historii commitů.
- **Stropy jistoty podle typu důkazu.** Jistota tvrzení je omezena typem důkazu: jediný
  pracovní článek je nízká, kopie od třetí strany nejvýše střední, vlastní výpočty nízká.
  Čísla se musela číst z původního zdroje s přesným místem a archivovanou citací
  (`data/sources.md` v každém běhu).
- **Běhy ďáblova advokáta.** Alespoň jeden denně, útočící na konkrétní vedoucí závěr, střídavě
  „tohle funguje“ a „tohle nemůže fungovat“, aby výzkum nesklouzl k jedné odpovědi. Každá
  vedoucí varianta přežila alespoň jeden takový útok.
- **Ověřování.** Revize znovu otevřela zdroje každého tvrzení měnícího rozhodnutí a dvou náhodně
  vybraných řádků z každého běhu a vlastní kód spustila znovu na čerstvých vstupech. Za 11 dní:
  333 z 349 kontrolovaných tvrzení potvrzeno (95 %), 12 potvrzeno částečně, 4 zdroje nedostupné,
  **0 nepotvrzeno** ([revize 20/2100](runs/20261220T2100_Daily-Review/README.md)).

### 4.2 Model nákladů a daní

`tools/benchmark.py` počítá pro libovolnou strategii čistý výsledek po spreadech, poplatcích,
konverzi měny, fixních ročních nákladech a české dani vedle benchmarku a **bod zvratu**: hrubý
roční výnos (a hrubou výhodu na jeden nákup a prodej v bazických bodech), který strategie
potřebuje, aby se vyrovnala buy-and-hold. Modeluje časový test 3 let zvlášť pro strategii
a benchmark, každoroční zdanění bez převodu ztráty a od 2026-12-18 také pravidlo IBKR Ireland
pro úročení hotovosti u futures (žádný úrok z prvních 10 000 EUR, pod 100 000 USD NAV úměrně),
rozdělení na marži plus ETF peněžního trhu a pomocníka pro zdanění rozděleného účtu
([18/0300](runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md)). Hodnoty
parametrů se braly jen z primárních zdrojů ověřených revizí.

### 4.3 Backtesty

`tools/backtest/` (pandas a numpy, 51 procházejících testů, znovu spuštěno 2026-12-21) vynucuje
standardní konvence už svou konstrukcí: signál vidí jen data do rozhodovacího baru, plnění
proběhne v dalším baru, každá změna pozice platí náklady a limit páky, stop při propadu,
pravidlo restartu i česká roční daň jsou zabudované. Přesně reprodukuje publikovaný příklad
DSR ([16/1200](runs/20261216T1200_Backtest-Harness-Design/README.md)). Data byla licenčně čistá
a tam, kde to licence vyžadovala, zůstala mimo veřejný repozitář: faktorové a regionální výnosy
Kennetha Frenche (1926 až 2026-10), čisté úrovně MSCI ACWI a World v USD, EUR a CZK (denní
a měsíční, 2000 až 2026), faktory time-series momenta AQR (1985 až 2026-05), oficiální výnosy
10letých dluhopisů (USA, Německo), vypořádací ceny Eurexu a CME, Shillerova dlouhá řada S&P
a opční strategické indexy Cboe. Kde skutečná historie futures nebyla zdarma, sestavily se
syntetické futures z indexových a výnosových dat plus carry, což je metoda ověřená proti
skutečným futures s korelací asi 0,91 až 0,92
([18/0900](runs/20261218T0900_Free-Continuous-Futures-Data-Overlay/README.md)).

Výchozí validační schéma bylo **ve vzorku do roku 2009, odložený vzorek (hold-out) 2010-01 až
2026**, s walk-forward tam, kde se volil parametr. Každé pravidlo, sada parametrů a vzorek se
zapsaly do nepřepisovatelného [registru testů](trials.md): 26 kandidátních pravidel před
2026-12-15 a poté 35 registrovaných řádků.

### 4.4 Deflovaný Sharpeho poměr podle jedné konvence

První běhy počítaly DSR čtyřmi nekonzistentními způsoby. Běh
[19/1200](runs/20261219T1200_Honest-DSR-Trial-Variance/README.md) stanovil jednu konvenci
(`tools/backtest/dsr_honest.py`): *aktivní* Sharpeho poměr (strategie minus benchmark) na
odloženém vzorku 2010 až 2026, roční jednotky, rozptyl mezi testy rovný většímu z empirického
a nulového rozptylu a N = 7 nezávislých rodin strategií. Kandidát potřebuje DSR ≥ 0,95.

### 4.5 Výnos v čase

Pro každou hodnocenou strategii stanovila revize realistické rozpětí hrubého výnosu
(pesimistické, základní, optimistické) očištěné o úbytek po zveřejnění a o srážky za živou
implementaci, nikdy ne nejlepší backtest, a promítla konečnou hodnotu pro každou velikost účtu
za 1, 3, 5 a 10 let pomocí `benchmark.py --project`
([BENCHMARK.md, Return over time](BENCHMARK.md#return-over-time)).

---

## 5. Výsledky

### 5.1 Nad zhruba 50 000 Kč už náklady nejsou omezující podmínkou

Při 2 000 až 5 000 Kč jsou použitelní jen brokeři bez minimálního poplatku za pokyn
(Trading 212, XTB) a podmínky Trading 212 zakazují algoritmické obchodování, včetně programu,
který sestaví pokyn a uživatel ho jen schválí (definice MiFID II, briefing ESMA z 26. února
2026); program, který jen *informuje*, a uživatel, který pokyn *zadá*, zůstávají povolené, což
podpora Trading 212 písemně potvrdila (U-8;
[11/1200](runs/20261211T1200_Trading212-API-In-Practice/README.md),
[12/0300](runs/20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md),
[korespondence](correspondence/20261214_Trading212-Support-U8.md)). Interactive Brokers Ireland
je jediné nalezené místo, které povoluje plně autonomního retailového bota napříč všemi třídami
aktiv přes jedno API, s náklady, které jsou při větších velikostech malé:

| Nástroj u IBKR Ireland | Náklad na nákup a prodej | Zdroj |
|------------------------|--------------------------|-------|
| Future Eurex Micro-EURO STOXX 50 | asi 2,1 až 3,0 bps | [15/1200](runs/20261215T1200_Autonomous-API-Venues-CZ-Person/README.md), [16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md) |
| Future CME Micro E-mini S&P 500 | asi 0,7 bps | [17/1500](runs/20261217T1500_Micro-Futures-Access-EU-Retail/README.md) |
| Small capy STOXX 600, pokyn 10 000 EUR | asi 9 bps spread plus 7 bps dopad na cenu, plus poplatek a transakční daně | [19/0600](runs/20261219T0600_DA-Small-Cap-Momentum-Beats-BH/README.md) |
| Spotové kryptoměny (zerohash) | 0,18 % za stranu | [15/1200](runs/20261215T1200_Autonomous-API-Venues-CZ-Person/README.md) |

Při každé velikosti zůstávají dva strukturální náklady. Zaprvé IBKR pod 100 000 USD NAV téměř
neúročí hotovost u futures, zatímco cena futures už bezrizikovou sazbu odečítá, takže držený
indexový future při 250 000 Kč zaostává za indexem až o 4 až 5 bodů ročně, pokud se volná
hotovost nepřesune do ETF peněžního trhu, které samo nemůže sloužit jako marže pro futures
([16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md),
[17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md)). Zadruhé
financovací spread v ceně dlouhých futures na akciové indexy vzrostl na Eurexu v letech 2024 až
2026 asi na 0,6 až 0,7 % ročně
([18/1200](runs/20261218T1200_Micro-Futures-Financing-Spread/README.md)). Provoz (IB Gateway
s týdenním ručním přihlášením 2FA, rizikové limity implementované v botovi) je řešitelný
([16/1500](runs/20261216T1500_IBKR-Autonomous-Bot-Operations/README.md),
[19/0900](runs/20261219T0900_Bot-Operational-Core-Build-or-Defer/README.md)).

**Výsledek 1.** Nad zhruba 50 000 Kč obchodní náklady aktivnímu botovi nebrání porazit
benchmark. Brání mu chybějící výhoda a daň.

### 5.2 Český daňový klín

Pro nepodnikající fyzickou osobu jsou zisky z cenných papírů, derivátů a kryptoměn „ostatní
příjmy“ zdaněné 15 % (23 % nad hranicí vysokého příjmu). Cenné papíry držené déle než tři roky
jsou osvobozené; deriváty nikdy; ztráty lze započíst jen proti ziskům stejného druhu ve stejném
roce, bez převodu do dalších let a bez započtení proti mzdě
([10/0600](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md),
[15/1800](runs/20261215T1800_CZ-Tax-Active-Instruments/README.md); přežilo útok ďáblova
advokáta i kontrolu zákona pro rok 2027,
[14/0300](runs/20261214T0300_DA-CZ-Tax-Setup-Holds/README.md)).

Protože benchmark je po třech letech osvobozený a aktivní účet se daní každý rok, musí aktivní
strategie vydělat hrubou výhodu už jen na zaplacení daně. Ve scénáři 7 % je to asi **1,2 bodu
ročně** a při volatilitě strategie 20 %, 40 % a 60 % to roste asi na **2,0, 3,2 a 4,6 bodu**,
protože ztrátové roky nedávají daňový odpočet. Strategie s nulovou výhodou zaplatí ročně asi
0,6 % až 3,6 % účtu na dani z čistého šumu
([15/1800](runs/20261215T1800_CZ-Tax-Active-Instruments/README.md)). Překvalifikování
soustavného bota na zisk jako příjmu z podnikání podle § 7 je nepravděpodobné (nízké riziko),
ale zvýšilo by odvody asi na 37,8 % a stálo by další 1,3 až 3,8 bodu ročně
([17/0900](runs/20261217T0900_Bot-Trading-Business-Income-Risk-CZ/README.md)).

**Výsledek 2.** Pro tohoto investora je samotná daňová asymetrie zhruba stejně velká jako
výhoda většiny publikovaných strategií po nákladech.

### 5.3 Rodiny strategií

Tabulka 1 uvádí všechny testované rodiny od nejrychlejší po nejpomalejší. „Výsledek“ je
základní scénář proti buy-and-hold VWCE po nákladech a české dani.

**Tabulka 1. Testovaní kandidáti a výsledek.**

| # | Kandidát | Klíčové důkazy | Výsledek proti buy-and-hold | Jistota | Běhy |
|---|----------|----------------|-----------------------------|---------|------|
| 1 | Intradenní day trading (obecně) | Průměrný denní obchodník ztrácí 7 bps denně před náklady; trvale ziskových pod 1 % | Neživotaschopné při žádné velikosti | střední | [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| 2 | Momentum indexu v poslední půlhodině, mikro future Eurex | Výhoda ve vzorku asi 1,7 až 2,7 bps denně ≈ náklad; mimo vzorek předvídatelnost zmizela; jako overlay potřebuje 3,0 bps na obchod, ve vzorku před úbytkem vydělal 2,6 | Pozadu kromě optimistického scénáře bez srážky | nízká / střední | [15/0300](runs/20261215T0300_DA-Intraday-Algo-Steelman/README.md), [16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md) |
| 3 | Overnight „buy the dip“ (futures na S&P 500) | I ve vzorku 2004 až 2020 4,04 % proti 8,95 % ročně; autoři od roku 2021 nacházejí drift ≈ 0 | Vyřazeno | střední | [17/1800](runs/20261217T1800_Overnight-Buy-The-Dip-After-2020/README.md) |
| 4 | Swingové obchodování (~50 obchodů ročně) | Potřebuje 12 % až 28 % hrubého výnosu na vyrovnání 7 % | Neživotaschopné bez výhody 5+ bodů | nízká | [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| 5 | Měsíční časování trendu na indexu (10měsíční SMA, 12měsíční momentum) | Půlí propad v pomalých medvědích trzích; za století −0,4 až −0,7 bodu ročně, po roce 2009 na ACWI v CZK −3 až −4 body | Pozadu; pojistka proti krachu, ne výhoda | nízká / střední | [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md), [12/1500](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md), [13/0300](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md), [14/0900](runs/20261214T0900_Partial-Overlay-Robustness-Long-Samples/README.md) |
| 6 | Long-only rotace regionálních ETF | Žádná z 16 variant neporazila ACWI po roce 2009 (medián −4 body) | Pozadu | nízká | [13/0600](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/README.md) |
| 7 | Výběr akcií podle faktorů, ML a LLM | Anomálie čistě ≈ 0; smart beta po spuštění záporná; zisky ML v mikrokapitalizacích a krátkých pozicích; signály LLM ze zpráv mizí při 20 bps | Pozadu | nízká / střední | [11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md) |
| 8 | UCITS ETF na faktor momentum (pasivní náklon) | +1,3 bodu ročně 2016 až 2025, t = 0,57, za posledních 5 let pozadu | Nerozlišitelné od nuly | nízká | [15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) |
| 9 | Carry, nízká beta, prodej volatility, řízení volatility | Diverzifikátory; put-write index od roku 2007 zaostal i za cenovým indexem S&P 500; řízení volatility mimo vzorek selhává | Ve výnosu pozadu | střední | [15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) |
| 10 | Kryptoměny: intradenní, momentum mincí, funding carry, trend BTC | Potřebuje 3 až 10 bps, stojí 40 až 80 bps za stranu; Sharpe carry v roce 2025 záporný; trend BTC prohrál s držením BTC v 7 z 9 variant | Žádná výhoda; kryptoměny jsou alokace | nízká / střední | [15/0900](runs/20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax/README.md) |
| 11 | Držený indexový future s pákou ≤1× | Hotovost u IBKR pod 100 000 USD NAV úročena ≈ 0; financovací spread | Za 10 let o 15 % až 45 % pozadu | nízká | [16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md), [17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md) |
| 12 | Vlastní diverzifikovaná trendová kniha futures s pákou 1× | Nadvýnos nad hotovostí po roce 2010 ≈ 1,3 % ročně proti 9,6 % u akcií rozvinutých trhů; při 3,8× stále 4,5 % proti 9,6 % | Pozadu; jen diverzifikátor | střední | [16/0900](runs/20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md) (ďáblův advokát) |
| 13 | Páka 2× až 3× při stejném riziku (pákové 60/40, risk parity, trend při 3×) | Pákové 60/40 remizuje (+0,04 / +0,35 bodu), risk parity −0,9 / −3,4, trend při 3× po roce 2010 −4,8 | Pozadu nebo remíza | nízká | [17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md) (ďáblův advokát) |
| 14 | Akcie 1× plus trendový overlay na 5 trzích s nominálem 2× | V odloženém vzorku 2010 až 2026 +1,81 bodu čistého proti bodu zvratu +1,90 (t = 0,78), od roku 2016 +0,20; v 2 ze 7 desetiletých oken napřed; s 20% stopem od roku 2016 bez pozice (5,3 % proti 12,1 % ročně); dluhopisové nohy pod ~1 000 000 Kč nepostavitelné | Formálně téměř remíza; nepostavitelné | nízká | [18/1500](runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md) (ďáblův advokát) |
| 15 | Náklon k evropským small/mid capům podle hodnoty a ziskovosti, držení 3 roky | 9,29 % proti 10,79 % ročně 2010 až 2026; živé ETF 7,9 % proti 12,0 % | Pozadu | nízká | [18/1800](runs/20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold/README.md) |
| 16 | **Momentum evropských mid-capů (nejbližší kandidát)** | Papírový nadvýnos +2,96 bodu 2010 až 2026 (t = 1,29), od roku 2017 +0,87, od roku 2020 +0,26; potřebuje 9,77 % hrubého proti základním 8,5 %; v Severní Americe, Japonsku a Asii a Tichomoří −1,69 bodu ročně čistého | Pozadu; na nepoužitých datech selhal | nízká | [19/0600](runs/20261219T0600_DA-Small-Cap-Momentum-Beats-BH/README.md) (ďáblův advokát), [20/1200](runs/20261220T1200_Forward-Paper-Test-Power/README.md) |
| 17 | Krizová hotovostní rezerva („kupuj, když ostatní musí prodávat“) | −0,68 / −0,44 / −0,19 / −1,69 bodu ročně (USA, rozvinuté trhy, ACWI v CZK, odložený vzorek USA); ne lepší než statický mix 90/10 | Pozadu v každém vzorku | nízká / střední | [20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md) |

**Výsledek 3.** Žádná rodina nemá věrohodné důkazy po zveřejnění a po nákladech, že by ve
výnosu porazila akciový index způsobem, který by tento investor mohl zachytit. Rodiny
s nejlepšími důkazy (trend, carry, nízké riziko) zlepšují výnos očištěný o riziko nebo chrání
v pomalých medvědích trzích, ale vydělávají *méně* než držení akcií.

### 5.4 Statistické důkazy: odložený vzorek je vyčerpaný

Podle konvence z oddílu 4.4 mají nejlepší kandidáti DSR **0,66** (evropské malé vítězné
akcie), **0,49** (momentum mid-capů M1), **0,27** (akcie plus trend, hrubě 3×) a **0,19**
(overlay na 5 trzích); žádná kombinace rozumných voleb nepřekročí **0,74**. Čtrnáct
srovnatelných aktivních Sharpeho poměrů na odloženém vzorku se rozptyluje jen o málo víc, než
by odpovídalo čistému šumu, a 17letý odložený vzorek by k projití potřeboval aktivní Sharpeho
poměr asi 0,8 až 1,1 ([19/1200](runs/20261219T1200_Honest-DSR-Trial-Variance/README.md)).

Dopředný papírový test to nezachrání. Při aktivní odchylce od benchmarku (tracking error)
asi 9,5 bodu ukáže skutečná výhoda 2 bodů po 24 měsících kladný nadvýnos jen v 62 % případů
(bez výhody v 50 %), 80% síla testu na hladině 5 % by u výhod 3 až 1 bod trvala 61 až 564 let
a připojení 12 nebo 24 simulovaných dopředných měsíců nezvedlo DSR dvou nejbližších kandidátů
na 0,95 v žádné z 4 000 cest pro každého
([20/1200](runs/20261220T1200_Forward-Paper-Test-Power/README.md)). Stejná aritmetika znamená,
že živý test za 1 000 až 5 000 Kč může ověřit jen mechaniku a skutečné náklady na obchod, nikdy
výhodu ([11/0900](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md)).

**Výsledek 4.** Důkazy, které by oddělily skutečnou výhodu od štěstí, v datech 2010 až 2026
neexistují a krátký živý ani papírový test je nevytvoří. Informaci mohou přidat jen předem
registrované testy na datech, která výzkum ještě nepoužil.

### 5.5 Živé základní míry pro retailovou automatizaci

Nejpřímější důkazy přišly nakonec. V australských datech o CFD za FY24 bylo ve ztrátě 62,22 %
retailových klientů obchodujících přes algoritmy a 66,53 % copy traderů, jen o málo méně než
68,42 % všech retailových klientů. V Indii nesli jednotlivci označení jako uživatelé algoritmů
asi 30 % hrubých ztrát jednotlivců z derivátů, zatímco 99 % zisků institucí šlo
algoritmickým subjektům, a jen 0,5 % trvale aktivních individuálních obchodníků bylo ziskových
ve všech pěti letech. Copy trading v průměru trh neporáží a minulá popularita nepřetrvává.
Jediní „boti“ s kladným živým výsledkem pro jednotlivce jsou pasivní robo-poradci, jejichž
přínos plyne z diverzifikace a menšího počtu behaviorálních chyb, ne z porážení trhu
([20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Výsledek 5.** Automatizace není výhoda. Základní mírou pro retailového bota je absolutní
ztráta a zaostávání za buy-and-hold.

### 5.6 Řízení rizika stojí výnos

20% stop vlastníka je v rozporu s cílem výnosu u každého návrhu, který se chová jako akcie.
Na dlouhé historii USA a rozvinutých trhů by bot podobný akciím zasáhl stop asi v 15 % až
25 % ročních oken a v 65 % až 80 % pětiletých oken
([16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md)). S jedním
automatickým restartem (pravidlo vlastníka R2-1) byl medián desetiletého výsledku 0,83
buy-and-hold v USA před rokem 2010, 0,50 po roce 2010 a 0,71 na rozvinutých trzích a nejhorší
ztráta z počátečního kapitálu dosáhla 44,7 %, takže limit 20 % už neplatí
([17/0300](runs/20261217T0300_Restart-Rule-After-DD-Stop/README.md),
[18/0300](runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md)). Při **denní**
kontrole na MSCI ACWI a World v CZK se stop od roku 2001 spustil ve 100 % desetiletých oken
a udržel medián jen 0,65 a 0,63 výsledku buy-and-hold
([20/0600](runs/20261220T0600_DA-Stop-Cost-In-CZK/README.md)). Postupné řízení propadu limit
s cílem výnosu také nesladilo
([19/1500](runs/20261219T1500_Graduated-Drawdown-Control/README.md)). Správné místo pro stop je
jen aktivní kapitál; jádro v ETF by nemělo mít automatický stop, jen upozornění
([19/0300](runs/20261219T0300_Stop-Form-Absolute-vs-Relative/README.md)).

U pasivní části odstraní předem daný pokyn k návratu do trhu většinu nákladů panického prodeje
(mediánový náklad klesne z 3,3 až 6,9 bodu ročně na asi −1,4 až +0,5), ale vlastník uvedl, že by
v poklesu neprodával, takže to není potřeba
([14/1800](runs/20261214T1800_Panic-Guard-Reentry-Rule/README.md),
[13/1200](runs/20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking/README.md)).

**Výsledek 6.** Každé testované ochranné pravidlo kupuje menší nejhorší případ za cenu nižšího
očekávaného výsledku. Žádné nepřidává výnos.

### 5.7 Výnos v čase podle velikosti účtu

Tabulka 2 ukazuje projektovanou hodnotu po 10 letech ve scénáři benchmarku 7 % pro benchmark
a nejdůležitější kandidáty (pesimistický / základní / optimistický scénář). Všechny projekce
jsou vlastní výpočty s nízkou jistotou; zahrnují náklady a českou daň a vycházejí z revidovaných
odhadů v [BENCHMARK.md](BENCHMARK.md#return-over-time).

**Tabulka 2. Hodnota po 10 letech (Kč), scénář benchmarku 7 %.**

| Strategie | 250 000 Kč | 500 000 Kč | 1 000 000 Kč |
|-----------|------------|------------|--------------|
| **Benchmark: buy-and-hold VWCE** | **483 396** | **966 791** | **1 933 582** |
| Kniha momenta evropských mid-capů (nejbližší kandidát) | 346 497 / 391 696 / 460 203 | 746 032 / 842 595 / 988 814 | 1 547 040 / 1 746 519 / 2 048 440 |
| 80 % VWCE + 20 % momentum mid-capů | n/a | n/a | 1 824 063 / 1 860 222 / 1 915 028 |
| Akcie 1× + trendový overlay na 5 trzích (rozdělený účet) | nepostavitelné | asi 960 862 při průměru odloženého vzorku; napřed ve 2 ze 7 skutečných oken | jak bylo testováno, pod asi 1 000 000 Kč nepostavitelné |
| Akcie 1× + trendový overlay 2× (faktor na 58 trzích) | n/a | 827 325 / 911 135 / 986 732 | n/a |
| Indexový future ≤1×, volná hotovost v EUR ETF s overnight sazbou | asi 365 000 až 370 000 | asi 800 000 až 814 000 | asi 1 601 000 až 1 628 000 |
| Bot podobný akciím pod 20% stopem s jedním restartem | n/a | 677 199 / 797 508 / 878 608 | n/a |
| Krizová hotovostní rezerva 80/20 | n/a | asi 824 000 / 915 000 / 950 000 | n/a |

Zdroje: [19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md) (momentum, mix),
[18/1500](runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md),
[17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md),
[17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md),
[17/0300](runs/20261217T0300_Restart-Rule-After-DD-Stop/README.md),
[20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md).

U malých velikostí je obraz stejný: v dřívějších ilustrativních projekcích se ze 100 000 Kč ve
strategii s frekvencí pozičního obchodování bez výhody stalo 126 138 / 161 322 / 195 576 Kč
proti 193 204 Kč a z 2 000 Kč v intradenní strategii 8 až 194 Kč proti 3 864 Kč
([10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md)).

**Výsledek 7.** Před benchmarkem končí jen optimistické scénáře, které předpokládají, že celá
výhoda z odloženého vzorku přežije živé obchodování, a to jen od 500 000 Kč. V základním
scénáři končí každý kandidát při každé velikosti pozadu. Kdyby se živý bot přesto postavil,
výzkum by ho dimenzoval na 500 000 Kč u návrhů s futures (s volnou hotovostí v ETF peněžního
trhu) nebo na 1 000 000 Kč u knihy jednotlivých akcií; ani jedna velikost není z hlediska výnosu
odůvodněná.

---

## 6. Diskuse

### 6.1 Proč žádný bot nevyhrává: čtyři zdi

Výsledek není jedním slabým článkem, ale čtyřmi nezávislými překážkami, z nichž každá sama
stačí na smazání výhod popsaných v literatuře:

1. **Zeď výhody.** Co se publikuje, slábne (−58 %), co přežívá, je riziková prémie za nesení
   rizika krachu nebo za diverzifikaci, ne nadvýnos nad akciemi, a nejrychlejší efekty patří
   firmám, které jsou rychlejší.
2. **Daňová zeď.** Časový test 3 let dělá z buy-and-hold stroj na skládání úroku bez daně;
   každá strategie, která prodává do tří let, startuje asi 1,2 až 4,6 bodu ročně pozadu.
3. **Zeď důkazů.** Sedmnáct let odloženého vzorku, asi 60 registrovaných testů a sedm rodin
   nedávají žádného kandidáta rozlišitelného od štěstí a žádné proveditelné testovací období to
   rychle nezmění.
4. **Zeď základních měr.** Regulátoři dnes měří živé retailové algoritmické a copy tradery přímo
   a ti prodělávají zhruba stejně často jako všichni ostatní.

Větší účet odstraní problém s náklady, ale žádnou z těchto čtyř zdí. Víc kapitálu přinese
jemnější velikost pozic a víc trhů, což zvyšuje Sharpeho poměr, ne výnos
([16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md)).

### 6.2 Jaké má malý investor skutečné výhody

Výzkum našel výhody, které má soukromý investor proti profesionálům: žádný benchmark ani
kariérní riziko, žádné nucené prodeje, žádný limit kapacity, nízké poplatky a český časový
test 3 let ([17/1100](runs/20261217T1100_Who-Beats-The-Market-Small-Trader-Edge/README.md)).
Každá z nich nahrává **trpělivému držení s nízkým obratem** a žádná rychlému botovi. Vlastníkův
zvyk přikoupit v poklesu se nejlépe projeví tak, že každý vklad hned investuje a nikdy neprodá;
držení hotovosti na krach prohrává asi ve dvou třetinách případů
([20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md)).

### 6.3 Nejsilnější protiargumenty

- **Momentum mid-capů v mnoha trzích přežívá náklady** (Schmidt a kol. 2015, pracovní článek,
  před daní, vzorek zhruba do roku 2014). Výzkum postavil přesně toto pásmo velikosti s měřenými
  spready a zjistil, že nadvýnos po roce 2017 slábne, a nezměněné pravidlo selhalo na třech
  nepoužitých regionech. Jiná studie nachází významné čisté výnosy momenta jen asi v 6 %
  implementací napříč 24 trhy (Gao 2012).
- **Retailový tok pokynů předpovídá výnosy.** Ano, asi na týden v průřezu akcií, ale průměrný
  retailový obchod přesto prodělává (Barber, Lin a Odean, JFQA).
- **Benchmark může deset let ztrácet** (MSCI World 1999 až 2009). To je riziko držení akcií,
  ne výhoda bota; návrhy, které by v tom desetiletí pomohly (trendové overlaye), jsou právě ty,
  které potom stály výnos.

### 6.4 Omezení a ohrožení platnosti

- **Vlastní výpočty.** Většina číselných projekcí jsou vlastní backtesty a modely s jistotou
  omezenou na nízkou. *Závěr* je absence vítěze, která je odolná vůči mnoha jednotlivým chybám,
  ale konkrétní číslo se může mýlit.
- **Období vzorku.** Odložený vzorek 2010 až 2026 byl pro celosvětové akcie s velkou vahou USA
  neobvykle silný, což zvýhodňuje buy-and-hold proti diverzifikátorům. Před rokem 2010 byl obraz
  jiný: akcie plus trendový overlay byly asi o 7,9 bodu ročně napřed před daní
  ([17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md)) a měsíční trendové
  pravidlo porazilo světový index v CZK za 2000 až 2026 díky medvědím trhům let 2000 až 2009.
  Opakování takového desetiletí by těmto návrhům prospělo. Základní odhady v tabulce 2 jsou
  zkrácené kombinace obou období, ne jen odloženého vzorku, ale přesto závisejí na tom, jaký
  režim přijde.
- **Netestované rodiny.** Kalendářní efekty (přelom měsíce, před svátky, drift před zasedáním
  FOMC), event-driven a fúzní arbitráž a opční strategie nad rámec put-writingu se na vlastních
  datech netestovaly. Plán z 2026-12-21 obsahoval test kalendářních efektů, který už neproběhne;
  je odložený (oddíl 8).
- **Nedostupné zdroje.** SSRN, PDF SPIVA, Springer a některé soubory regulátorů byly z výzkumného
  prostředí blokované; dotčená tvrzení dostala nižší jistotu nebo se doložila jinde.
- **Právní nejistota.** Tři české daňové otázky zůstávají v praxi nevyřešené: zda je zlomková
  pozice v ETF cenným papírem pro časový test (nejlepší výklad ano, nízká jistota), který lot se
  prodává z mnoha stejných nákupů (Finanční správa v roce 2020 pro podíly ve společnostech podle
  § 10 FIFO odmítla) a zda bot na komoditní futures potřebuje licenci (nejspíš ne, nízká jistota)
  ([20/1500](runs/20261220T1500_Fractional-Shares-Time-Test-CZ/README.md),
  [18/0600](runs/20261218T0600_Commodity-Futures-Licence-CZ/README.md)).
- **Výzkum vytvořený AI.** Všechny běhy napsali agenti založení na jazykovém modelu. Pojistky
  z oddílu 4.1 (předregistrace, archivy citací, náhodné opětovné ověřování s 0 nepravdivými
  tvrzeními, opětovné spouštění kódu na čerstvých vstupech) toto riziko snižují, ale
  neodstraňují.

---

## 7. Doporučení pro vlastníka

Výzkumná fáze končí směrem **A** (zvoleno 2026-12-21): žádný obchodní bot kvůli výnosu;
pokračovat ve stávajícím buy-and-hold. Důkazy podporují toto konkrétní nastavení:

1. **Nástroj.** VWCE (IE00BK5BQT80), akumulační, **měnově nezajištěné**. Pro investora v CZK
   měnové zajištění riziko nesnižuje: koruna obvykle oslabuje, když světové akcie padají
   ([13/1500](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md)). Amundi Prime
   All Country World nebo SPDR MSCI ACWI jsou přijatelné náhrady; distribuční třída stojí na dani
   asi 0,25 bodu ročně.
2. **Broker.** Trading 212 je pro tyto velikosti v pořádku. Pokyny zadané v aplikaci lze platit
   z eurového zůstatku víceměnového CZK účtu bez konverze u každého obchodu
   ([12/0900](runs/20261212T0900_DA-Trading212-As-Passive-Home/README.md)). Pokud je nabízeno,
   odhlásit půjčování akcií (share lending); majetek klientů je oddělený a kryje ho kyperský fond
   až do 20 000 EUR na klienta
   ([11/1800](runs/20261211T1800_Broker-Counterparty-Risk/README.md)).
3. **Nákupy.** AutoInvest, dokud měsíční vklad nepokryje jednu celou jednotku (asi 4 000 Kč),
   potom celé jednotky nakupované ručně (U-12). Každý vklad hned investovat; nedržet hotovost
   na krach.
4. **Prodeje.** Nikdy v poklesu. Prodávat jen loty držené déle než tři roky; vést záznam
   po jednotlivých lotech s daty a cenami v Kč. Nepočítat s ročním osvobozením 100 000 Kč (U-14).
5. **Párování lotů.** Vlastník neplánuje prodávat, dokud ještě nakupuje (U-26), takže druhé ETF
   není potřeba. Pokud se to změní, posílat nové vklady asi tři roky před plánovaným prodejem do
   rovnocenného ETF s jiným ISIN, aby se vyhnul nevyřešené otázce párování lotů.
6. **Žádný automatický stop** na ETF. Nanejvýš upozornění při −20 % jako připomínka plánu dál
   nakupovat.
7. **Kryptoměny** zůstávají samostatným rozhodnutím o alokaci, ne strategií; jejich vlastní
   roční osvobození 100 000 Kč platí, dokud jinde kryptoměny neprodává (U-17).
8. **Volitelný diverzifikátor, ne kvůli výnosu.** UCITS fond managed futures je jediný doplněk
   s nízkou korelací a dlouhodobými důkazy z krizí, ale jeho očekávaný výnos je pod benchmarkem
   ([15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md)). Investorovi,
   jehož cílem je výnos, se nedoporučuje.

Pokud by vlastník někdy chtěl postavit bota jako inženýrský nebo vzdělávací projekt,
znalostní báze už návrh obsahuje: jádro nezávislé na brokerovi (cílové pozice, deník záměrů,
sesouhlasení před obchodem, pevné limity; asi 2,5 až 4,5 člověkodne), IBKR Ireland pro autonomní
provádění, 20% stop jen na aktivním kapitálu a poctivé očekávání, že peníze bude stát, ne
vydělávat ([19/0900](runs/20261219T0900_Bot-Operational-Core-Build-or-Defer/README.md),
[19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md)). Odložený nápad papírově
obchodovaného AI agenta na výběr akcií je zapsaný v [ideas.md](ideas.md).

---

## 8. Spouštěče pro znovuotevření výzkumu (odpověď na Q-184)

Výzkum by se měl znovu otevřít jen tehdy, když nastane některá z těchto událostí. Nic je
automaticky nekontroluje; vlastník, nebo jakákoli budoucí session Claude, kterou v tomto projektu
spustí, je projde jednou ročně (doporučeno: každý leden spolu s daňovým přiznáním).

| # | Spouštěč | Proč na tom záleží | Kde hledat |
|---|----------|--------------------|------------|
| T1 | Změna § 4 odst. 1 písm. u) (časový test 3 let), § 4 odst. 1 písm. t) nebo § 10 zákona o daních z příjmů, nebo nové pravidlo pro párování lotů | Daňová zeď (oddíl 5.2) je největší jednotlivý náklad aktivního obchodování | zakonyprolidi.cz, Finanční správa (zápisy KV KDP) |
| T2 | Recenzovaná studie (2027 nebo později), která ukáže, že strategie dostupná retailovému klientovi v EU poráží široký akciový index po nákladech a dani, mimo vzorek | Zeď výhody | Journal of Finance, JFE, RFS; SSRN |
| T3 | Kandidát s DSR ≥ 0,95 na datech, která registr ještě nepoužil (jiné regiony, data před rokem 1990 nebo výnosy po roce 2026), podle konvence `dsr_honest.py` | Zeď důkazů | `tools/backtest/dsr_honest.py`, [trials.md](trials.md) |
| T4 | Změna u brokera, která odstraní ztrátu na hotovosti u futures (úrok z marže při těchto velikostech) nebo povolí cenné papíry jako marži pro futures | Zlevní návrhy s overlayem z tabulky 1, řádky 11 a 14 | stránky IBKR Ireland o úrocích a marži |
| T5 | Data regulátorů, která ukážou, že retailoví algoritmičtí obchodníci překonávají trh | Zeď základních měr | ASIC, SEBI, ESMA, ČNB |
| T6 | Změní se situace vlastníka: přestane prodávat cenné papíry jinde (osvobození 100 000 Kč bude použitelné), jeho horizont se zkrátí pod tři roky, nebo bude chtít bota kvůli učení, ne kvůli výnosu | Mění vstupy každého výpočtu | [DECISIONS.md](DECISIONS.md) |

---

## 9. Závěr

Pro českého soukromého investora s až 1 000 000 Kč nelze u žádné automatické obchodní strategie
nalezené v tomto výzkumu očekávat, že po nákladech a daních porazí nákup a držení globálního
akciového indexového ETF. Náklady u dobrého brokera jsou dost nízké; chybí trvalá výhoda, daňová
pozice stejně výhodná jako u ETF osvobozeného po 3 letech a důkazy dost silné, aby odlišily
dovednost od štěstí. Nejlepším „algoritmem“ investora je jednoduchý, trpělivý plán, který už
dodržuje, a jeho skutečné výhody soukromého investora všechny ukazují k držení, ne
k obchodování. Konečný stav každého klíčového rozhodnutí je v příloze A.

---

## Příloha A. Konečný stav klíčových rozhodnutí

| ID | Rozhodnutí | Konečná odpověď | Jistota |
|----|------------|-----------------|---------|
| D1 | Aktivní bot, automatické pasivní investování, nebo nic | **Žádný aktivní bot.** Prosté buy-and-hold VWCE, které vlastník provádí sám (U-10 a, U-24 A). Rozhodnuto 2026-12-21. | střední |
| D2 | Trh a produkt | UCITS ETF na celý svět bez páky, akumulační, měnově nezajištěné (VWCE); kryptoměny jen jako samostatná alokace; žádné CFD | střední |
| D3 | Horizont | Pasivní (žádné obchodování); intradenní vyloučeno při každé velikosti; swing ani poziční obchodování nemají po dani výhodu | střední |
| D4 | Platforma | Trading 212 pro pasivní plán s pokyny zadávanými člověkem; IBKR Ireland by bylo jediným místem pro autonomního bota | střední |
| D5 | Typ strategie | Jednoduchá, průhledná pravidla, pokud by se bot někdy stavěl; ML a LLM jen jako nástroje, ne jako zdroj výnosu | střední |
| D6 | Validační protokol | Výhoda se posuzuje jen na předem registrované historii s poctivým počtem testů (DSR ≥ 0,95); živé testy ověřují jen mechaniku a náklady; stopy na aktivním kapitálu, ne na jádru v ETF | střední (přesný postup nízká) |
| D7 | Daňové a právní nastavení | Nepodnikající fyzická osoba (§ 10); záznamy po lotech; jen časový test 3 let; deriváty nikdy osvobozené; žádný převod ztráty; zlomky a párování lotů nevyřešeny | vysoká pro zákon, nízká pro nevyřešené body |

## Příloha B. Časová osa rozhodnutí vlastníka

| Datum | Rozhodnutí |
|-------|------------|
| 2026-12-09 | Cíle, testovací kapitál 1 000 až 5 000 Kč, navýšení na 50 000 až 100 000 Kč, poctivý benchmark, výzkum smí říct „neobchodovat“ |
| 2026-12-11 | Peníze zůstávají likvidní (žádná varianta s DIP); vlastní server, náklad na hosting 0; prozkoumat všechny cesty automatizace |
| 2026-12-12 | Malý test ověřuje jen mechaniku, nikdy zisk (U-7) |
| 2026-12-14 | Pasivní část: prosté buy-and-hold (U-10 a); v poklesu by přikoupil (U-11); změna směru 1: bot musí porazit buy-and-hold ve výnosu; prodává cenné papíry i jinde (U-14) |
| 2026-12-15 | Změna směru 2: účet až 500 000 až 1 000 000 Kč, jakýkoli horizont; stop při propadu 20 %, páka 1×, CFD vyloučeny |
| 2026-12-16 | Otestovat páku 2× až 3×; stop se má restartovat podle pravidla nalezeného výzkumem |
| 2026-12-17 | Jeden automatický restart, pak čekat (U-23); týdenní 2FA přijatelné (U-20) |
| 2026-12-21 | **U-24 = A: ukončit aktivní výzkum, zůstat u buy-and-hold.** U-26: spíš nebude prodávat, dokud ještě nakupuje. U-27: zastavit všechny plánované běhy. |

## Příloha C. Kde jsou podrobnosti

- [INDEX.md](INDEX.md): revidované závěry podle pilířů s mírou jistoty a odkazy.
- [DECISIONS.md](DECISIONS.md): omezení uživatele, klíčová rozhodnutí, všechny otázky pro
  vlastníka a jeho odpovědi.
- [BENCHMARK.md](BENCHMARK.md): benchmark, nákladový model a úplná tabulka „Return over time“.
- [open-questions.md](open-questions.md): seznam otázek, odložený 2026-12-21.
- [trials.md](trials.md): registr testů.
- `tools/`: `benchmark.py` a backtestovací rámec s testy.
- `runs/`: 90 složek běhů, každá s předregistrací, zjištěními, archivem citací a záznamem
  hledání.

---

## 10. Poznámka k metodě

Všechny výzkumné běhy i tuto zprávu vytvořili AI agenti (Claude) podle protokolu, který
stanovil a dozoroval vlastník. Zpráva není investičním doporučením licencovaného poradce.
Daňová tvrzení odrážejí zákon o daních z příjmů v úplném znění z prosince 2026; cokoli, na čem
záleží u skutečného přiznání, by měl potvrdit daňový poradce.

## 11. Reference

Seznam referencí je shodný s anglickou verzí, viz [CONCLUSION.md, oddíl 11](CONCLUSION.md#11-references).
