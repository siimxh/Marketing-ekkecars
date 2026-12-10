# Fonti del pilota (10/12/2026)

I dataset grezzi restano su Apify (si cancellano dopo il periodo di conservazione dell'account). Qui ci sono solo i dati codificati e anonimi.

| Canale | Cosa | Dataset Apify |
|-|-|-|
| Reddit | r/askswitzerland: "car leasing", "car dealer", "buying a car" · 7 post per ricerca + 5 commenti | `X7OSX5gOE3ba4u6OO` |
| Reddit | r/Ticino: "leasing auto", "concessionario auto" · 4 post + 5 commenti | `HPegXJjxHl0kBPbb5` |
| Reddit | URL di ricerca: r/Schweiz (leasing, Autohändler), r/Switzerland (car leasing), r/romandie (leasing, voiture garage), r/SwissPersonalFinance (car leasing) · 6 post + 5 commenti | `qfZXrjouU5gEKC6ZU` |
| Google Maps | Emil Frey Safenwil, AMAG Bern, AMAG Utoquai, AMAG Mendrisio, AMAG Nyon · 80 recensioni dalla peggiore, senza dati di chi recensisce | `KjxuL8bAkwUkUVEYb` |

## `voci-codificate.csv`
- Una riga per voce. `codici` = pain (P1-P17, legenda in `../report/01-pilota.md`); vuoto = voce non rilevante.
- Testi tagliati a 400 caratteri, nomi di dipendenti sostituiti con `[nome]`, username con `[utente]`.
- Per r/Ticino, r/Switzerland e r/SwissPersonalFinance c'è solo il codice con il numero della voce nel dataset: i testi li ho letti in sessione, ma non li ho salvati.
