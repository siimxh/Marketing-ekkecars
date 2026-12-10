# Funnel multi-step

> **È uno strumento a disposizione, non una decisione.** Questo funnel è *uno* degli asset possibili per raccogliere lead e prenotare la call. Nessuno ha deciso di usarlo, né in questa forma né in generale: si sceglie progetto per progetto se usarlo, adattarlo o lasciarlo nel cassetto.
>
> Copiato nel repo il 10/12/2026 dalla sessione della landing B2C, su richiesta di Simone, per tenerlo a portata di tutte le sessioni.

## Le versioni

| File | Chi | Stato |
|-|-|-|
| `funnel-loris.html` | **Loris** | Wireframe non finito. È la base di partenza |
| *(da fare)* | **Simone** | Versione ristrutturata come strumento, più snella. Si affianca a quella di Loris, non la sostituisce |

## Il multi-step di Loris

`funnel-loris.html` è un HTML autonomo: CSS, JS, logo e liste dei modelli sono tutti nel file. Si apre nel browser così com'è.
È la copia esatta dell'artifact "Funnel ekkecars wireframe" (https://claude.ai/artifact/LjbGgcCHaDFB5rK4DJmrH9, privato), versione del 10/12/2026. **L'ha fatto Loris.**

È un **wireframe non finito**. Contiene parti che servono solo alla revisione e non fanno parte del funnel: la barra `.review` in alto, i pannelli `.notes` e `.notes-mobile`, il bottone `#menuBtn`, il toggle "Codici copy" con i chip `.slot`.

## Le pagine

| # | Pagina (`data-step`) | Cosa chiede |
|-|-|-|
| 1 | `dati` | Nome e cognome (campo unico), telefono con prefisso CH/IT/DE, email (**obbligatoria** nel wireframe), consenso privacy |
| 2 | `auto` | Marca con pulsanti (Audi, BMW, Mercedes, VW, Porsche, Cupra, Seat, Skoda, Toyota, Altro) e modello da una lista per marca, oppure scritto a mano |
| 3 | `anno` | Anno minimo e km massimi (tastierino numerico) |
| 4 | `budget` | Fascia di budget in CHF: <30k, 30-40k, 40-50k, 50-70k, >70k |
| 5 | `pay` | Leasing o unica soluzione. Con leasing compare la rata mensile (300-500 / 500-700 / 700-1'000 / >1'000). Poi la tempistica (entro 20 giorni / 1-3 mesi / più avanti) |
| 6 | `trade` | Permuta sì/no. Con "no" si salta alla pagina 8 |
| 7 | `tradeinfo` | Marca e modello della permuta, anno e km facoltativi, leasing aperto sì/no. Con "sì" compare il saldo |
| 8 | `call` | Giorno e orario della chiamata (calendario **finto**) |
| – | `thanks` | Conferma, promemoria WhatsApp, segnaposto per la VSL di Beppe |
| – | `out` | Fuori target, con link "EKKECARS Selection" (non collegato) |

Logica: `FLOW`, `nextOf()`, `prevOf()`. Esclusioni automatiche verso `out`: budget sotto 30'000, auto con più di 5 anni, oltre 80'000 km.
È pensato perché ogni pagina stia in una schermata di telefono, senza scroll. Su desktop (≥1024px) diventa una scheda larga.

## Prima di usarlo: cose non confermate in `contesto/`

Le regole del repo dicono di non inventare. Questi punti stanno nel wireframe ma non in `contesto/`: vanno confermati prima di finire online. Simone li verifica più avanti, non adesso.

- Le stat della pagina 1: **"4.7 Voto Google"** e **"250+ Clienti soddisfatti"** non sono confermate. In `contesto/` ci sono "centinaia di clienti" e "408 auto vendute".
- I criteri di esclusione (auto con più di **5 anni**, oltre **80'000 km**) sono un processo nuovo e non sono in `contesto/`.
- **"EKKECARS Selection"** non compare in `contesto/`.
- Il promemoria WhatsApp, la VSL di Beppe, i tag CRM ("pagina 1", "fuori budget", "fuori target auto") e il richiamo entro un'ora sono idee di processo, non processi già in uso.

## Come integrarlo in una pagina (piano possibile, non deciso)

Così l'aveva impostato Simone il 10/12/2026:

1. Si prende solo il funnel e si toglie tutto quello che serve al wireframe (barra review, note, menu, codici copy con i relativi CSS e JS).
2. Restano intatti: le 8 pagine più `thanks` e `out`, la logica `FLOW`/`nextOf`/`prevOf`, le esclusioni, i campi numerici con tastierino, i CSS per mobile e desktop, il layout senza scroll su mobile.
3. Si inserisce come sezione o come overlay che si apre dal pulsante CTA, con classi prefissate o uno scope (es. `#ekk-funnel`) così non va in conflitto con lo stile della pagina.
4. Collegamenti: al submit della pagina 1 il lead va su GoHighLevel con tag "pagina 1"; un evento per pagina (`pagina_1` … `pagina_8`); evento Meta `chiamata_prenotata` alla conferma; il calendario finto si sostituisce con il widget GoHighLevel. Mancano ancora il link "EKKECARS Selection" e lo script della VSL di Beppe.
5. Test a 390×664 e 1440×900: niente scroll su mobile, niente sovrapposizioni.

Non c'è un file con il copy finale: i testi sono quelli dentro l'HTML.

## Dove è stato preso in considerazione

| Progetto | Come |
|-|-|
| `progetti/2026-12-landing-b2c/` | Base per il form in fondo alla landing, da ristrutturare nella versione di Simone: email facoltativa, il più snello possibile, niente reddito né impiego, rata mensile solo con il leasing |
