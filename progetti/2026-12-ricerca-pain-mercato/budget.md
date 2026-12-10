# Budget Apify

> Tetto: 10 $ (15 $ al massimo). Primo test: 5 $. Costi letti dalla lista dei run Apify (`usageTotalUsd`). Il dato ufficiale è nella console Apify → Usage.

## Spesa per lancio

| Data | Canale | Cosa | Voci | Costo $ |
|-|-|-|-:|-:|
| 10/12 | Web | 4 prove con gli strumenti generici (web-fetch, rag-web-browser) | – | ~0,02 (stima) |
| 10/12 | Reddit | Prova: 3 post r/askswitzerland | 3 | 0,026 |
| 10/12 | Reddit | r/askswitzerland, 3 ricerche EN, post + 5 commenti | 108 | 0,236 |
| 10/12 | Reddit | r/Schweiz e r/romandie con ricerca interna: **0 risultati** (sprecato) | 0 | 0,040 |
| 10/12 | Reddit | r/Ticino, 2 ricerche IT | 33 | 0,086 |
| 10/12 | Reddit | Ricerche via URL: r/Schweiz, r/Switzerland, r/romandie, r/SwissPersonalFinance | 77 | 0,174 |
| 10/12 | Google Maps | 5 concessionari (Emil Frey Safenwil, AMAG Bern, AMAG Utoquai, AMAG Mendrisio, AMAG Nyon), 80 recensioni l'uno ordinate dalla peggiore | 387 (166 da 1-3★ con testo) | 0,224 |
| | | **Totale pilota** | | **~0,80** |

## Resa per canale (pilota)

| Canale | Speso $ | Voci lette | Voci rilevanti | $ per voce rilevante |
|-|-:|-:|-:|-:|
| Reddit | 0,56 | 218 | 86 | ~0,0065 |
| Google Maps | 0,22 | 138 (1-3★, dal 2020) | 135 | ~0,0017 |

**Lettura:** le recensioni Google costano circa 4 volte meno per voce utile, ma parlano quasi solo di concessionari e officine. Reddit costa di più e porta tanto rumore, ma è l'unico canale (finora) che parla di leasing, budget e costo del possesso.

**Lezioni per i prossimi lanci**
- Su Reddit la ricerca "dentro il subreddit" non funziona per r/Schweiz e r/romandie: usare gli URL di ricerca.
- La ricerca di r/Schweiz ha restituito post fuori tema (un post del 2014). Per il tedesco servono parole più precise o altri subreddit (r/zurich, r/bern, r/basel).
- Lo strumento Google Maps Reviews "veloce" non accetta link di ricerca: si usa il Google Maps Scraper con le recensioni incluse (minimo di spesa 0,50 $ per lancio, costo reale molto più basso).

## Proposta per i 4,20 $ che restano del test

| Canale | Cosa | Stima $ |
|-|-|-:|
| Reddit | Tedesco e francese (r/zurich, r/bern, r/basel, r/geneva, r/lausanne) + più ricerche in r/askswitzerland su permuta, assicurazione, garage | 1,20 |
| Google Maps | 10-12 sedi in più: Romandia, Ticino, commercianti di usato, garage medi | 0,60 |
| Forum svizzeri | moneyland, swissforum, commenti a 20min/Blick/TCS (strumenti generici) | 0,30 |
| Gruppi Facebook pubblici | Da trovare prima (auto, leasing, expat in Svizzera) | 1,00 |
| YouTube | Commenti a video svizzeri su leasing e acquisto | 0,40 |
| Trustpilot | Servizi online svizzeri (Carvolution, gowago, AutoScout24, Comparis) | 0,30 |
| Riserva | | 0,40 |
