# Proposta personale · Controllo manuale del pilota svizzero

**Spesa cumulata per fonti esterne 0 $.** Solo archivio del progetto del 10/12/2026, esaminato il 12/12/2026. Chi recensisce un garage con poche stelle racconta soprattutto disservizi e chi discute online tende ad avere dubbi. Le percentuali misurano il contenuto dell'archivio selezionato. Nessuna stima della popolazione svizzera o delle probabilità di acquisto.

## Cosa ho potuto controllare

Ho letto separatamente tutte le righe dati 1–351 del CSV storico, senza contare l'intestazione. Il file di audit linguistico riporta gli ID e i dubbi riga per riga. I codici precedenti erano visibili durante la lettura, dunque il controllo non misura l'accordo fra due codificatori indipendenti. Le correzioni proposte sono ipotesi da applicare separatamente per preservare la riproducibilità storica.

| Blocco | Righe conservate | Già codificate | Testo disponibile nel CSV |
|---|---:|---:|---:|
| Recensioni Google, 1–138 | 138 | 135 | 138 |
| Discussioni in inglese, 139–246 | 108 | 43 | 108 |
| Discussioni Ticino, 247–279 | 33 | 12 | 0 |
| Altre discussioni, 280–351 | 72 | 31 | 0 |
| Totale | 351 | 221 | 246 |

Nel pilota figurano altre cinque voci lette, classificate irrilevanti e assenti dal CSV. Tra le 246 righe con estratto, 178 hanno almeno un codice. Lingua dell'estratto, con le rilevanti fra parentesi, DE 108 (106), EN 120 (55), IT 6 (5), FR 11 (11), fuori perimetro 1 (1, ID 84). Le 105 altre righe, incluse tutte e 33 le voci attribuite al canale ticinese, contengono solo rimandi ai dataset. Hanno lingua ND perché dal canale non si deduce la lingua della singola voce. Il report storico conserva alcune citazioni, ma non una corrispondenza univoca fra tutte le frasi e le singole righe. La città della sede e la residenza del compratore vanno tenute separate. Un esempio è l'ID 1, che descrive un intervento in una località diversa dalla sede recensita.

### Il risultato che cambia di più

Delle 25 righe P10, ben 22 sono senza testo nel CSV. Anche il dato Reddit «37 su 86 hanno P10 o P11» si riproduce aritmeticamente, ma 31 di queste 37 righe hanno solo un puntatore. Nelle 43 voci Reddit rilevanti con testo visibile, i due codici insieme compaiono solo 6 volte. Non si può togliere il secondo gruppo e interpretare la differenza come un crollo di interesse. Cambiano le comunità e le domande raccolte. Conviene tenere il conteggio storico separato dalla verifica su estratto. Prima di quotare importi o attribuire frasi al Ticino serve tornare alle pagine originali.

## Rettifiche prioritarie e verifiche

- **Duplicazione.** ID 15 e 20 hanno lo stesso testo ma due date e codici diversi. Contare un estratto nella sensibilità sui testi unici. P5 è motivato, P17 richiede il seguito. ID 2 e 5 descrivono lo stesso tipo di danno al cerchio, nella stessa sede e nello stesso giorno. Una voce sembra replicare alla risposta del responsabile. Tenere entrambe nell'unità voce senza presentarle come due eventi indipendenti.
- **Nuovi codici retrospettivi.** P23 compare già nel pilota in 21 e 96, se si includono indisponibilità e disguidi amministrativi. Il primo racconto parla di prova cancellata e annuncio riapparso. Il secondo di una vettura assegnata altrove dopo la firma. Nessuno dimostra la volontà di ingannare. P21 merita una verifica in 8 per difetti alla consegna e in 25 per danno precedente, ma non sappiamo se l'auto in 8 fosse usata né se il problema in 25 fosse occultato. Considerare P19 per 32 solo estendendo il codice alla disdetta dell'assicurazione. ID 17 merita anche P10 per tasso e durata modificati.
- **Fasi confuse.** P3 unisce contatti commerciali (42, 77, 123), magazzino ricambi (33, 35) e clienti che hanno già comprato (112). ID 133 lamenta la scortesia di chi ha risposto. In 120 il cliente richiede soccorso, non sta scegliendo un'auto. Separare vendita, officina e ricambi prima di usare la frequenza come prova commerciale.
- **Confronto con l'estero.** ID 64 e 199 esplicitano la differenza di prezzo. ID 118 menziona il prezzo senza confronto geografico, 148 confronta officine, 162 suggerisce una ricerca, 201 parla di documentazione. Meglio distinguere l'importazione dall'idea di risparmiare in officina.
- **Compratori o osservatori.** ID 178 e 182 giudicano il reddito altrui. ID 153 e 187 illustrano costi, 170 e 209 sono pareri di professionisti. Tenere distinti i dubbi personali, i consigli e le ipotesi. ID 60 e 89 sono giudizi senza il dettaglio necessario per attribuirli all'assistenza. I frammenti di 70 e 72 non arrivano all'esito finale.
- **Riservatezza.** Nel materiale di partenza l'ID 27 contiene una targa e il 211 collegamenti esterni non necessari. Non riprodurli. Alcune fonti hanno testi troncati e citazioni riportate da terzi.

## Quattro piste da approfondire

1. **Il giro a vuoto prima dell'acquisto.** ID 21, 42, 96, 123. A volte l'auto c'è ma nessuno torna dal cliente, altre volte è sparita prima della prova. Per chi vuole una proposta serve spiegare l'impegno delle 48 ore. Non equivale a bloccare il veicolo.
2. **L'auto sostitutiva promessa.** ID 44, 50, 61. Il danno è perdere l'uso del mezzo durante il fermo. Nessun impegno sulla sostitutiva nel contesto. Domanda utile in consulenza, da escludere dagli annunci finché manca una risposta concreta.
3. **La ricarica deve stare nella mia settimana.** ID 230 confronta le motorizzazioni della seconda auto usata per visite ai clienti. ID 239 dice «I really don’t want to spend time charging in my free time» («Non ho proprio voglia di passare il mio tempo libero a ricaricare»). Le repliche 238 e 240 portano controesempi con ricarica già integrata nelle attività quotidiane. Sono interventi vicini nella stessa conversazione, non quattro conferme indipendenti. Approfondire uso e luoghi abituali, senza indicare un'autonomia garantita o raccomandare sempre lo stesso motore.
4. **Il problema arriva prima della trattativa.** ID 207 dice «autoscout is so overwhelming for me» («La quantità di annunci mi manda in confusione»). ID 18 fatica a valutare diverse versioni e 137 non riceve spiegazioni durante la prova. Testare la possibilità di partire dall'uso dell'auto anche senza avere già scelto un modello. La sola pressione del venditore non esaurisce il dubbio.

Le osservazioni restano distinte dal conteggio storico. Per misurare nuovi temi servono una definizione comune e una ricodifica dell'intero campione visibile. Non assegnare retroattivamente nuovi tag alle righe che contengono solo rimandi.
