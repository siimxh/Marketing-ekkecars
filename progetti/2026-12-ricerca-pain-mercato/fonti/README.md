# Fonti (pilota e fase 2, 10/12/2026)

I dataset grezzi restano su Apify (si cancellano dopo il periodo di conservazione dell'account). Qui ci sono solo i dati codificati e anonimi.

| Canale | Cosa | Dataset Apify |
|-|-|-|
| Reddit | r/askswitzerland: "car leasing", "car dealer", "buying a car" · 7 post per ricerca + 5 commenti | `X7OSX5gOE3ba4u6OO` |
| Reddit | r/Ticino: "leasing auto", "concessionario auto" · 4 post + 5 commenti | `HPegXJjxHl0kBPbb5` |
| Reddit | URL di ricerca: r/Schweiz (leasing, Autohändler), r/Switzerland (car leasing), r/romandie (leasing, voiture garage), r/SwissPersonalFinance (car leasing) · 6 post + 5 commenti | `qfZXrjouU5gEKC6ZU` |
| Google Maps | Emil Frey Safenwil, AMAG Bern, AMAG Utoquai, AMAG Mendrisio, AMAG Nyon · 80 recensioni dalla peggiore, senza dati di chi recensisce | `KjxuL8bAkwUkUVEYb` |


## Fase 2

| Canale | Cosa | Dataset Apify |
|-|-|-|
| Reddit | r/zurich, r/bern, r/basel (DE) | `QweNFpQNV3QWrCKEa` |
| Reddit | r/geneva, r/lausanne, r/romandie (FR) | `wrM6q3pbHdVn4qRQE` |
| Reddit | r/askswitzerland, ricerche su permuta, assicurazione, garage, import (ignorate: post recenti) | `FTV7aAIVt08EKFAlX` |
| Google Maps | AMAG Lausanne, AMAG Centro Occasioni Lugano, BMW Group CH (Dielsdorf), Garage Rottu (Brig), Auto Bellinzona Nord, Mercedes Schlieren, Autocenter Bern, Emil Frey Genève, AMAG Basel, Autocorner Sion · 1-3★ dal 2020 | `KNR9pK7X6RxVaPF9d` |
| Trustpilot | Pagine lette con web-fetch (nessun dataset): gowago, AMAG Leasing, Carvolution, AMAG (pag. 1-2), AutoScout24.ch, Emil Frey, LeaseTeq, BANK-now, CARIFY (1-2★), Auto Schiess (1-2★) | – |

Nel CSV le righe della fase 2 partono dalla 353. Per Trustpilot e Reddit la riga è un riassunto con citazione, non il testo intero; i codici P18-P24 sono definiti in `../report/02-fase2.md`.

## `voci-codificate.csv`
- Una riga per voce. `codici` = pain (P1-P17 in `../report/01-pilota.md`, P18-P24 in `../report/02-fase2.md`); vuoto = voce non rilevante.
- Testi tagliati a 400 caratteri, nomi di dipendenti sostituiti con `[nome]`, username con `[utente]`.
- Per r/Ticino, r/Switzerland e r/SwissPersonalFinance c'è solo il codice con il numero della voce nel dataset: i testi li ho letti in sessione, ma non li ho salvati.
