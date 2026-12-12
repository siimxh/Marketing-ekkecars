# Proposta personale · Controllo manuale della fase 2

**12 dicembre 2026 · Spesa esterna cumulata 0 $.** Campione di convenienza, fortemente orientato alle esperienze negative. Le quote descrivono queste voci. Non misurano il rischio di un problema in Svizzera, la causa di un guasto, la quota di mercato o l’efficacia di una campagna.

## Cosa ho potuto controllare

Ho riletto a mano, una per una, le 323 righe della seconda fase del CSV storico, versione Git 3754546. Gli ID sono i numeri d’ordine dei record CSV senza intestazione, a partire da 1. I codici precedenti erano visibili durante la lettura, quindi non è una codifica in cieco. Le note suggeriscono variazioni da verificare. Non ho modificato i codici di partenza.

| Canale | ID | Nel file | Con codice | DE | FR | IT | EN | ND |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Google | 352–531 | 180 | 172 | 117 | 49 | 7 | 4 | 3 |
| Reddit | 532–543 | 12 | 12 | 4 | 1 | 0 | 5 | 2 |
| Trustpilot | 544–674 | 131 | 131 | 43 | 15 | 4 | 7 | 62 |
| **Totale nel file** | | **323** | **315** | **164** | **65** | **11** | **16** | **67** |
| Solo con codice | | | **315** | **157** | **65** | **11** | **15** | **67** |

- La lingua vale per l’estratto disponibile o per l’indicazione esplicita di chi lo ha raccolto. ND raggruppa lingua indeterminabile o diversa dalle quattro richieste. Quattro voci fuori lingua sono 378, 386, 442 e 596. Non dedurre la residenza dall’idioma o dalla sede.
- Google conserva estratti anche incompleti, 167 da una stella, 12 da due, una da tre. Gli otto senza codice sono 408, 413, 427, 428, 439, 457, 488 e 489. Alcuni esprimono un giudizio generico, altri parlano di prodotto o di temi esterni al vecchio schema.
- Reddit e Trustpilot contengono molte sintesi con frammenti di citazione. Non virgolettare le sintesi, non ricostruire il testo originale traducendo all’indietro. Reddit 532–539 ha il campo data vuoto, anche se il testo dà indicazioni. Il campo stelle nelle 131 righe di Trustpilot è vuoto. L’ID 563 ha una data ambigua. Le 315 voci con codice su 323 sono il contenuto del file, non il rendimento della raccolta, perché per due canali mancano gli scarti.
- Prima di riutilizzare estratti oscurare anche i nomi residui nelle righe 367, 445 e l’iniziale nella 503. Le voci 358 e 589 citano stessa città, stesso mese e stessa cifra per una diagnosi. Possibile ripubblicazione su due canali, da non fondere in assenza di prova.

## Tre conclusioni che cambiano la lettura della prima ricerca

**Il Ticino c’è.** Il vecchio report dice contemporaneamente che la fase 2 non ha voci ticinesi e che ci sono due sedi ticinesi. Il CSV conferma 9 recensioni a Lugano (400–408) e 3 a Bellinzona (440–442). Sono 11 codificate su 12, 7 scritte in italiano, 3 in tedesco, una in inglese e una in ungherese. Cinque delle undici codificate hanno P6, di cui quattro in italiano (402, 404–406). Tutte e cinque vengono da una sola sede. Non c’è una base per dire che il problema sia diffuso in tutto il cantone. In 403 e 441 la spesa dichiarata è inferiore alla soglia del target.

**Leasing e abbonamento vanno separati.** Delle 22 voci P18, 14 riguardano due operatori di abbonamento, rispettivamente 11 e 3. Sulle 8 rimanenti soltanto 364, 386, 557 e 560 esplicitano costi o addebiti alla restituzione. La 422 riguarda meno km del previsto. Le 361, 564 e 592 esprimono delusione o critiche al servizio, senza un addebito leggibile. Non presentare una cifra da abbonamento come fattura tipica di fine leasing. Distinguere il costo per i danni, il conguaglio chilometrico e le condizioni per riscattare. Nessuna promessa di cancellare una fattura.

**Annuncio assente e importazione sono obiezioni plausibili, ma concentrate.** Cinque dei sette P23 provengono da una sola piattaforma di abbonamento. Dei cinque P24, tre riguardano un singolo commerciante. In 640 si dice di aver comprato altrove, senza indicare il paese. In 531 si contesta una manutenzione gratuita esclusa sulle importazioni, non il venir meno della garanzia. Un test sensato è spiegare cosa copre l’offerta specifica. Vietato dedurre service gratuito, garanzia della casa o assenza di ex noleggio dalla sola garanzia minima.

## Dove correggere lo schema prima di decidere le campagne

| Distinzione | Evidenza | Cambiamento proposto |
|---|---|---|
| Attesa prima di comprare o per prenotare assistenza | 459, 511 contro 455, 472 | Le prime due sono P1, non P6. Ben 13 dei 36 P6 della fase vengono da una sola sede. |
| Valutazione della permuta o pratica mai aggiornata | 403, 529, 530 | Aggiungere P7 in 403 e 530. In 529 il problema è una settimana senza risposta e uno storico incompleto. A codici invariati altrove P7 passerebbe da 8 a 9 in fase 2. |
| Addebito nascosto o costo annunciato | 388, 463, 465 | La prima rata immediata sorprende, il prezzo della sostitutiva è dichiarato in anticipo, l’ultima voce contesta un servizio mai ricevuto. Tre richieste diverse. |
| Garanzia o semplice guasto | 391, 403, 508 contro 426, 527 | Richiedere un contrasto esplicito sulla copertura per P17. Altrimenti usare P1 quando il lavoro non risolve il difetto. |
| Spesa di officina o di utilizzo | 432, 495 | Il primo è costo di ricarica. Il secondo dice solo che il prezzo è troppo alto. |
| Auto o altri veicoli | 411, 365 | La prima riguarda una moto. La seconda un furgone a noleggio. Tenere separati dai segnali di acquisto auto B2C. |

## Quattro piste che meritano un test

1. **Non voglio fare il viaggio per niente.** 406, 437, 480, 481 e 486 descrivono rinvii tra sedi, auto impreparate o diverse dalle aspettative. Un acquirente scrive «nonostante il personale fosse presente negli uffici» (402, Google, Lugano). In 406 la ricerca prosegue da una sede a un’altra. Usare il contrasto fra due spostamenti e l’esame dei dettagli in videochiamata. Non promettere il blocco del veicolo.
2. **Mi hanno detto che quell’optional non serve.** 493 contrappone l’importanza di una specifica per il cliente alla risposta del venditore. 466 critica informazioni superficiali. 402 parla di «poche informazioni e spiegazioni molto superficiali» (Google, Lugano). Il modulo può chiedere a quale dotazione non si rinuncerebbe e lasciare libero il modello. Confrontare proposte a parità di allestimento.
3. **E se alla fine faccio meno strada?** 422 lamenta una percorrenza molto inferiore a quella concordata. 629 segnala un cambio di km promesso e poi negato, 652 un pacchetto mal consigliato su abbonamento. Esplorare due scenari di percorrenza prima della firma, senza presupporre rimborso o modifica in corso.
4. **Mi capiscono se compro in un altro cantone?** In 400, 401 e 496 compare una difficoltà linguistica. Non dedurne l’origine della persona. Verificare chi può seguire davvero ciascuna lingua. In italiano si può testare il dubbio sul contenuto del contratto senza promettere servizi di traduzione.

Le piste sono ipotesi e non nuove frequenze da sommare ai codici originali. La priorità per la prossima raccolta è ottenere originali leggibili di chi cerca ancora un veicolo da più di 30’000 franchi in Ticino, fuori dalle due sedi, con domande aperte su rinunce, distanza e clausole.
