# Search log, run 20261218T0600_Commodity-Futures-Licence-CZ

All dates 2026-12-18. "Used" = cited in Key findings or Analysis; "rejected" = not cited, with reason.

| # | Query or URL | What it returned | Used / rejected, why |
|---|--------------|------------------|----------------------|
| 1 | curl https://www.zakonyprolidi.cz/cs/2004-256 (ZPKT, raw HTML, version 60, 1 Sep to 31 Dec 2026) | Full text; § 4, § 4a, § 4b, § 5, § 157 read | Used [1] |
| 2 | curl EUR-Lex HTML for CELEX 32014L0065 (consolidated and eli URL) | HTTP 202, empty body (bot challenge) | Rejected: not accessible this way |
| 3 | DirectCase get_law, MiFID II Art. 4(1)(1), Art. 5(1), Art. 2(1)(d) (EUR-Lex wording, EN, current) | Exact text with validity dates | Used [2] |
| 4 | DirectCase get_law, Art. 2(1)(j), Art. 4(1)(6) | Rate limit of the tool reached | Rejected: not accessible; Art. 2(1)(j) read in its Czech transposition (ZPKT § 4b(1)(j)) and Art. 4(1)(6) in the OJ text instead |
| 5 | DirectCase search_law "dealing on own account commodity derivatives exemption recital persons" | Snippets of Art. 2(1), recital 20, Art. 4 | Used only as pointer; text read from [3] |
| 6 | http://publications.europa.eu/resource/celex/32014L0065.ENG (Publications Office, OJ L 173 of 12.6.2014, original text) | Full HTML incl. recitals 12, 18, 20, 22 and Art. 4(1)(6) | Used [3] |
| 7 | WebSearch "BaFin Merkblatt Eigengeschäft Warenderivate Erlaubnis Privatperson § 32 Abs. 1a KWG" | Links to KWG § 32 copies, an Otto Schmidt summary of an old Merkblatt | Pointer only; opened official sources [4], [5] |
| 8 | WebSearch "ESMA Q&A MiFID II commodity derivatives Article 2(1)(j) own account natural person" (counter-evidence) | ESMA news pages, law-firm guide; no Q&A text | Pointer only |
| 9 | curl ESMA Q&A PDF (two URLs, ESMA70-872942901-28) | HTTP 429 JavaScript challenge | Rejected: not accessible; listed under leads |
| 10 | curl https://www.gesetze-im-internet.de/kredwg/__32.html | Official KWG § 32 text | Used [4] |
| 11 | curl BaFin Merkblatt "Hinweise zu den Tatbeständen des Eigenhandels und des Eigengeschäfts" (Stand Mai 2024) | Full text | Used [5] (foreign regulator, perspective) |
| 12 | WebSearch (cs) "obchodování na vlastní účet" "komoditními deriváty" fyzická osoba povolení ČNB "podnikatelsky" | Podnikatel.cz law copies, MUNI lecture slides, an NBS (Slovak) document, CNB warning on Excel Markets | Rejected as evidence: copies/lectures/foreign; MUNI PDFs later returned 948-byte error pages |
| 13 | WebSearch (cs) důvodová zpráva novela ZPKT 2017 MiFID II § 4b | MF CR explanatory reports | Opened [6] |
| 14 | curl MF CR "Navrh_2017_DZ-k-navrhu-zakona-kterym-se-meni-zakon-c-256-2004-Sb-2017-05.pdf" | 108 pages; note to § 4b | Used [6] (says nothing on natural persons) |
| 15 | WebSearch (cs) cnb.cz "na vlastní účet" "podnikatelsky" správa vlastního majetku | Lecture slides, Creditas info sheet, CNB warning | Rejected (no primary text on the point) |
| 16 | curl MUNI lecture PDFs (Schejbal Partners; PrF Brno 2020) | 948-byte error pages | Rejected: not accessible; also not a trusted primary source |
| 17 | DirectCase search_keyword "\"poskytované podnikatelsky\" investiční služby" | Passages from NSS 9 Afs 42/2013, NSS 9 Afs 127/2007, NS 27 Cdo 3482/2017, NS 5 Tdo 992/2019, MS Praha 10 Ca 165/2009 | Used [9], [11], [12] (passages only) |
| 18 | DirectCase search_vector "obchodování fyzické osoby s deriváty na vlastní účet s vlastním majetkem není investiční službou ..." (search for both answers) | Passages from NSS 6 Afs 169/2016 citing the CNB 2009 communication, NSS 9 Afs 42/2013, NS 5 Tdo 992/2019 | Used [10]; led to [7] |
| 19 | DirectCase get_document NSS 9 Afs 42/2013 | Rate limit | Rejected: full text not accessible; passages only |
| 20 | curl vyhledavac.nssoud.cz and sbirka.nssoud.cz search for 9 Afs 42/2013 | JavaScript search pages, no decision text | Rejected: not accessible |
| 21 | WebSearch (cs) ČNB úřední sdělení 18. září 2009 Věstník 12/2009 | Link to Věstník PDF | Opened [7] |
| 22 | curl CNB Věstník 12/2009 PDF (v_2009_12_21609560.pdf) | Official communication of 18 Sep 2009, section III.1 and III.1.A.3 | Used [7] (strongest counter-evidence) |
| 23 | DirectCase search_keyword "správy vlastního majetku" ... | Rate limit | Rejected: not accessible |
| 24 | WebSearch (cs) zrušení úředního sdělení ČNB ze dne 18. září 2009 | CNB list pages, 2017 and 2025 repeal notices | Checked [8] |
| 25 | curl CNB list "Výkon činnosti a obezřetnostní pravidla – úřední sdělení"; repeal notices Věstník 4/2025 (7 Apr 2025), 13/2017, 14/2019; CNB authorisation page; Věstník 10/2026 | No repeal of the 18 Sep 2009 communication found in the notices opened; status not confirmed | Used [8] for "repeal not found" (status unknown) |
| 26 | curl nsoud.cz search for 27 Cdo 3482/2017 | HTTP 404 | Rejected: not accessible |
| 27 | WebSearch (en, extended, counter-evidence) MiFID II individual private investor commodity futures own account "professional basis" authorisation | Law-firm and broker pages; none addresses private individuals | Opened [13] |
| 28 | curl Sucden Financial information circular "Removal of own account dealing exemptions" | 5-page broker circular addressed to non-financial entities | Used [13] as context only (low) |
| 29 | curl FCA Handbook PERG 13/3, 13/5, 2/3 | JavaScript shell, no text | Rejected: not accessible; listed under leads |
| 30 | curl zakonyprolidi.cz 2012-89 (Civil Code v18) and 1992-586 (ITA v157) | § 420(1) OZ, § 7(1)(c) ITA | Used [14], [15] |
| 31 | curl GFŘ D-59 PDF (č. j. 75325/22/7100-10111-702407) | K § 7 points 1 and 2, p. 12 | Used [16] |
| 32 | curl Publications Office CELEX 32017R0565.ENG | Art. 2(1) "commodity" definition, Art. 20 DEA | Used [17] |
| 33 | WebSearch (cs) ČNB pokuta fyzická osoba neoprávněné ... "obchodování na vlastní účet" (counter-evidence: any sanction of a private trader) | No decision against a private own-money trader; CNB warning on public share buy-back offers | Opened [18]; no sanction found |
| 34 | curl CNB warning "Upozornění na nabídky odkupu akcií" (15 Sep 2017) | Full text | Used [18] |
| 35 | WebSearch (de, self-check counter-evidence) "Eigengeschäft Warenderivate natürliche Person private Vermögensverwaltung erlaubnispflichtig \"Unternehmen\" § 32 Abs. 1a Satz 2 KWG Privatanleger Futures" | Only copies of KWG § 32 (buzer, lexetius, anwalt24) and the official text; no BaFin or court statement on private investors either way | Rejected (copies, nothing new); conclusion unchanged |
