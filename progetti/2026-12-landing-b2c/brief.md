# Landing B2C – brief

> Stato al 3 dicembre 2026: **quadro deciso** nella sessione di regia. Copy, sezioni e design si decidono nella sessione dedicata.

## Cos'è
Una landing per il servizio B2C di ekkecars, **alternativa** al nuovo sito che Dafne sta facendo con l'AI (https://ekkecars.nouvest.com/sito). Non è una modifica di quel sito: è una pagina diversa, che Simone fa per migliorarsi e per proporla poi a Loris e Beppe.

**Stato: proposta personale.** Non è commissionata e nessuno l'ha approvata.

## Decisioni (sessione di regia, 03/12/2026)

| Tema | Decisione |
|-|-|
| Traffico | Organico e diretto. Racconta ekkecars in generale, non è la destinazione di un'ad specifica |
| Rapporto con nouvest | Alternativa indipendente. Nouvest resta il sito "ufficiale" in lavorazione |
| Stile | Un misto: da nouvest si prendono soprattutto **colori** (fondo scuro #0b0e14) e forse i **font** (Inter, Space Grotesk). Le **strutture** sono diverse |
| Lingue | Prima **italiano**. Il tedesco si fa quando l'italiano è finito |
| Cosa si produce | Copy + **pagina HTML funzionante** in `pagina/`, più screenshot da telefono e da computer |
| Condivisione | Screenshot sempre. Un link di anteprima solo quando lo chiede Simone (la pagina porta il nome di un'azienda vera e non è commissionata) |
| Materiale visivo | Niente preso dai social di ekkecars senza l'ok di Simone. Quale materiale usare si decide in sessione |

## Decisioni (grilling nella sessione landing, dal 10/12/2026)

| Tema | Decisione | Data |
|-|-|-|
| Formato | **Pagina unica** a scorrimento, almeno per ora. Privacy e condizioni generali linkate a quelle esistenti | 10/12 |
| Perimetro | Questa sessione fa **solo la landing B2C**. La landing B2B (Service Network) Simone forse la rifà in un'altra sessione | 10/12 |
| Conversione | **Form multi-step in fondo alla pagina, il più snello possibile**, che finisce con la **prenotazione di una call telefonica di 15 minuti sul calendario di Loris**. La call serve solo a conoscere le esigenze del cliente, prima della proposta vera | 10/12 |
| Form, primo step | **Nome, cognome, telefono**. Email **facoltativa**. Le risposte si salvano step per step, così chi abbandona a metà resta comunque come lead | 10/12 |
| Form, step successivi | Da definire. Base: il multi-step di **Loris** (wireframe non finito) in `strumenti/funnel-multistep/`. Simone lo **ristruttura come strumento** in una sua versione, più snella; nel repo restano tutte e due. Email facoltativa. Dati non confermati del wireframe: si verificano più avanti | 10/12 |
| Metodo di lavoro | La landing si costruisce **sezione per sezione**, piano, con la massima attenzione a ogni passaggio | 10/12 |
| Reddito e impiego | **Non si chiedono.** Solo la **rata mensile** pensata, e solo per chi sceglie il leasing | 10/12 |
| Skill di scrittura | **Non chiusa.** Andrei Pascu è la candidata più adatta, ma prima Simone vuole fare dei test sul copy che tirano fuori le skill per questo lavoro | 10/12 |
| Copy sopra il form | Deve rendere **chiarissimi** il passo successivo e il **perché parlare con Loris**: è quello che regge la richiesta di nome e telefono al primo step | 10/12 |
| Calendario | Nella pagina un **segnaposto** per la prenotazione (il link vero di Loris non c'è). Il carico di call su Loris si affronta quando i lead aumentano | 10/12 |
| CTA | C1a non si usa. Il copy si rifà da zero, **in parte a mano da Simone** | 10/12 |

> La call con Loris fa parte della proposta di Simone: Loris non l'ha approvata. Per ora sta solo qui, non in `contesto/`.

## Da decidere in sessione
1. ~~Pagina unica o piccolo sito con più pagine.~~ Deciso: pagina unica (10/12).
2. ~~Azione di conversione principale.~~ Deciso: form snello multi-step + call di 15 minuti con Loris (10/12). Aperti: step dopo il primo, telefono/WhatsApp come secondari.
3. Skill di scrittura. **Rimandata ai test** (10/12): candidata Andrei Pascu.
4. ~~Reddito e impiego nel form.~~ Deciso: no, solo la rata mensile per il leasing (10/12).
5. Sezioni, ordine, prove (recensioni, 408 auto vendute, nomi dei clienti).
6. Materiale visivo.

## Da dove partire
- `contesto/` per intero: è la fonte di verità. Claim nuovi confermati il 03/12: restituzione entro 14 giorni, garanzia minima 12 mesi, 408 auto vendute.
- Il sito attuale https://ekkecars.ch/ (vecchio, da concessionaria) e la nuova versione https://ekkecars.nouvest.com/sito, per capire cosa c'è già e cosa manca: nouvest non ha pain, né il meccanismo del concessionario classico, né i claim forti (48 ore, 20 giorni, "trattiamo noi").
- `archivio/` per il lessico e le regole emerse dalle campagne precedenti (in particolare `archivio/2026-11-cinque-concetti/idee.md`, regole in cima).
