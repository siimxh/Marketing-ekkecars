# Guida: come rifare la ricerca pain di mercato in un'altra sessione

> Ricavata dalla ricerca sul mercato auto svizzero del 10/12/2026 (`report/01-pilota.md` e `report/02-fase2.md`).
> Qui ci sono il metodo e i ragionamenti, non gli strumenti. Con quali tool raccogliere i dati lo decide la nuova sessione, in base a quelli che ha.

---

## 0. L'idea in una frase

Leggere quello che la gente scrive davvero quando è arrabbiata, confusa o indecisa, contarlo, e trasformarlo in pain con le parole originali e in angoli da testare. Tutto va controllato contro quello che ekkecars può dire davvero.

Non è un sondaggio: è un **ascolto organizzato**. Il valore sta in tre cose:
1. le **parole esatte** della gente, che diventano hook;
2. la **classifica**, che dice di cosa si parla di più;
3. le **sorprese**, cioè i pain e le obiezioni che non avevamo previsto.

---

## 1. Prima di raccogliere: il grilling

Non si parte a cercare finché non sono decise queste cose. Le domande vanno fatte a Simone **una alla volta** e le risposte si scrivono in `brief.md`, con la data.

| Tema | Domanda | Cosa abbiamo deciso noi (CH) |
|-|-|-|
| Uso | A cosa serve? Ads, sito, vendita? In che ordine? | Tutte e tre, prima le ads. L'obiettivo vero è capire il mercato |
| Mercato | Quale mercato è principale e quale secondario? | Prima la Svizzera; l'Italia dopo, come fase separata |
| Argomento | Solo l'acquisto o tutto il possesso? | Tutto il possesso: scelta, trattativa, leasing, permuta, consegna, officina, assicurazione, fine leasing, rivendita |
| Lingue e regioni | Quali? | DE, FR, IT, EN, tutta la Svizzera |
| Confronto interno | Abbiamo voci dei nostri lead? | Sì, `voce-dei-lead.md`, con peso relativo |
| Budget | Tetto massimo? Primo test? | Tetto 10 $ (15 al massimo), primo test 5 $ |
| Canali | Quali e in che ordine? | Reddit → recensioni Google → forum → gruppi FB → YouTube → Trustpilot |
| Periodo | Da quando? | Dal 2020 |
| Scheda | Cosa deve contenere una scheda pain? | Vedi §6 |
| Segmenti | Vogliamo ipotesi di segmenti? | Sì |
| Consegna | Dove va il risultato? | Repo + Google Doc |
| Metodo | Pilota prima? | Sì, ~1 $, poi gli altri canali |

**Perché è importante:** senza queste decisioni si raccoglie tutto e non si conclude niente. Il punto che fa più differenza è l'*argomento*: decidere "tutto il possesso" invece di "solo l'acquisto" ci ha fatto trovare il conto della riconsegna a fine leasing, che è stato uno dei pain migliori.

---

## 2. Regole fisse per tutta la ricerca

- **Budget visibile a ogni messaggio.** Ogni messaggio riporta la spesa cumulata. A metà budget si avvisa, e la spesa si scrive per lancio e per canale in `budget.md`. I costi si leggono dal fornitore, non si stimano; quando si stima, si scrive "stima".
- **Anonimato.** Niente nomi, username, telefoni o email nei file. I nomi di dipendenti diventano `[nome]`. Le recensioni si scaricano senza i dati di chi le scrive.
- **Non inventare.** Un dato di mercato si cita con la fonte. Un claim di ekkecars si usa solo se è in `contesto/`. Se manca, si chiede a Simone; se lui lo conferma, si scrive in `contesto/` e lo si segnala nel messaggio finale.
- **Proposta personale.** Se la ricerca non è commissionata, va scritto in cima a ogni report. Non si presenta mai come una decisione di Loris o Beppe.
- **I nomi dei concorrenti** restano nei file di ricerca solo per tracciare la fonte. Non vanno mai nel copy.

---

## 3. Pilota: piccolo, veloce, per testare il metodo

Si fa un pilota da ~1 $ su **due canali diversi tra loro**. Noi abbiamo usato Reddit, dove si discute, e le recensioni Google dei concessionari, dove si racconta un'esperienza.

Il pilota serve a verificare tre cose:
1. Le fonti portano voci rilevanti? Quante su quante lette?
2. La lista dei pain regge, o le voci finiscono tutte in "altro"?
3. La scheda è utile a Simone?

**Si chiude il pilota con un report e con domande precise per Simone**, prima di spendere altro. Le nostre domande riguardavano cose che il copy avrebbe dovuto dire: "ekkecars controlla le clausole del leasing?", "segue il cliente dopo la consegna?". Le risposte sono finite in `contesto/` e sono diventate leve per gli angoli.

---

## 4. Canali: cosa racconta ognuno

La lezione più importante: **ogni canale vede un momento diverso del possesso.** Per avere il quadro intero servono canali di tipo diverso, non tanti canali dello stesso tipo.

| Tipo di canale | Cosa ci trovi | Cosa ci manca | Resa (CH) |
|-|-|-|-|
| Recensioni Google di concessionari e garage (1-3★) | Il "dopo": officina, assistenza, venditori, garanzia. Tanto volume, quasi tutto rilevante | Leasing, budget, scelta | Ottima, ~0,0014 $ per voce |
| Trustpilot di servizi online (leasing, abo, piattaforme, banche) | Contratti: leasing, fine contratto, fee, promesse cambiate | Officina e scelta | La migliore, ~0,001 $ per voce |
| Reddit / forum di discussione | Scelta e soldi: "me la posso permettere?", "nuovo o usato?", "all'estero costa meno?" | Esperienze concrete con un venditore | Buona in inglese (expat), **quasi nulla in DE e FR** |
| Forum di comparatori (es. moneyland) | Solo la domanda e la risposta della redazione | Le voci vere | Scarsa |
| Gruppi FB, YouTube | In teoria il "prima", chi sta ancora scegliendo | – | Non trovati URL pubblici utili |

**Come si sceglie il canale successivo:** si guarda quale fase del possesso è ancora scoperta, non quale canale è più comodo. In Svizzera, dopo il pilota, mancavano leasing e fine contratto, e infatti Trustpilot li ha portati.

**Quando smettere su un canale:** quando il costo per voce utile sale molto e le voci nuove ripetono i codici già visti. Reddit DE/FR è costato 0,82 $ per 12 voci utili: stop.

**Trucchi pratici emersi**
- Le recensioni si ordinano dalla peggiore e si filtrano per 1-3★ dal periodo scelto. Le 4-5★ non portano pain.
- Le ricerche "per città" sbagliano spesso posto: meglio cercare la sede con il nome esatto.
- Su Trustpilot si filtrano le 1-2★ e si sfogliano le pagine.
- Si scelgono le aziende recensite in base al segmento: grandi concessionari, commercianti di usato, società di leasing, abo, banche di credito, piattaforme di annunci.

---

## 5. La codifica: come si trasforma il testo in numeri

**L'unità è la singola voce**: un post, un commento o una recensione. Non si conta il thread.

**Rilevante** = la voce racconta un problema, una paura o un dubbio legato all'argomento. Domande neutre, commenti tecnici e spam restano fuori, con codice vuoto.

**Codebook che cresce**
- Si parte con una lista breve di pain probabili e si aggiunge un codice nuovo quando torna più volte qualcosa che non entra in nessuno. Noi siamo partiti con P1-P17 nel pilota e siamo arrivati a P24 nella fase 2.
- Ogni codice ha un nome **in prima persona o con le parole del cliente**. Per esempio "Prima della firma ti coccolano, dopo non esisti", non "post-sale abandonment".
- Una voce può avere **più codici** (es. "P3 P5"). Nelle percentuali la somma supera il 100%, e va scritto.
- I confini morbidi si dichiarano. Nel nostro caso P1, P2 e P3 (assistenza, costi, non rispondono) si sovrappongono spesso.

**Si salva tutto in un CSV**, una riga per voce, con colonne `canale, fonte, data, stelle, codici, testo` (testo tagliato e anonimizzato). Il CSV serve per rifare i conti, controllare e confrontare le fasi.

**Si legge davvero.** Le voci si leggono una per una; non si codifica per parole chiave. È il punto lento, ma è l'unico modo di trovare le sorprese, come l'obiezione "auto importata = ex noleggio", che nessuna parola chiave avrebbe preso.

---

## 6. Statistiche e schede

### La classifica
Una tabella con:
- pain;
- voci;
- % sulle voci rilevanti;
- divisione per canale, e per regione o lingua quando serve;
- quando ci sono più fasi, le colonne per fase.

**L'avviso va sempre in cima:** chi scrive online è più arrabbiato, più giovane e più expat della media. Le recensioni le abbiamo prese apposta dalla peggiore. Le percentuali dicono **di cosa si parla di più tra chi parla**, non quanto conta per comprare. I pain del "dopo" sono sovrarappresentati perché la recensione si scrive quando va male. I pain di scelta vivono nelle discussioni.

### La scheda di un pain
Si raggruppano i codici vicini in un pain "grande" (es. scheda B = P5 + P1 + P3). Ogni scheda ha:
1. **Il pain in una frase**, in prima persona, come lo direbbe il cliente.
2. **Fase del possesso** e **mercato/regione**.
3. **Frequenza** (dalla classifica) e **intensità**: quanto è arrabbiata la gente e quanti soldi ci sono in gioco.
4. **Le parole della gente**: 4-7 citazioni originali in lingua, con fonte generica ("Trustpilot, abo"; "Google, Sion"), anonime, con traduzione quando serve.
5. **Riscontro nei nostri lead.**
6. **Cosa c'entra ekkecars**: quale claim di `contesto/` risponde, e **cosa non possiamo promettere**. Esempio: il conto della riconsegna lo emette la società di leasing, quindi non promettiamo "niente sorprese" ma "ti spieghiamo prima".
7. **Cosa manca per rispondere**: domande per Simone.
8. **2-3 angoli da testare**, scritti come idee e non come copy finito.

### Le schede più preziose sono le obiezioni al nostro modello
Oltre ai pain verso i concorrenti, si cercano attivamente le paure che il cliente ha *verso un'azienda come la nostra*. In Svizzera ne abbiamo trovate due:
- "auto importata = ex noleggio, senza garanzia", contro il nostro "cerchiamo in Europa";
- "piattaforme senza stock → l'auto non c'è", contro il nostro "nessuno stock".

Sono poche voci, ma valgono più di molte voci su un concorrente: sono il motivo per cui un lead non compra da noi.

### Altro da produrre
- **Dati generali**: statistiche sul campione (canali, lingue, periodo) e numeri ufficiali del mercato da fonti del paese, da verificare sulla fonte primaria prima di metterli in `contesto/`.
- **Ipotesi di segmenti** con i loro pain (es. expat, chi ha già un leasing, chi compra usato importato, ticinese).
- **Limiti** dichiarati: chi ha codificato, quali regioni mancano, quali bias.

---

## 7. Il ritmo di lavoro (fasi)

1. **Grilling** → `brief.md`.
2. **Pilota** (~1 $) → `report/01-pilota.md`, CSV, `budget.md`, domande a Simone.
3. Simone risponde → i claim confermati vanno in `contesto/`, si **propone** l'allocazione del budget restante per canale, si parte.
4. **Fase 2** sugli altri canali → `report/02-...md`, classifica aggiornata con le colonne per fase, solo le schede **nuove** o **rinforzate**, resa per canale.
5. **Fasi successive** (altro mercato, altra regione) con lo stesso schema.
6. **Fase finale: confronto con il lavoro passato del repo** (avatar, pain, obiezioni, tono, copy approvati) per trovare cosa sbagliavamo prima.

A ogni fine fase:
- aggiornare il `README.md` del progetto (stato, checklist, punti aperti, budget);
- aggiornare il Google Doc (il nuovo in cima);
- commit e push sul branch della sessione;
- nel messaggio a Simone: spesa, cosa è emerso, cosa è cambiato in `contesto/`, domande aperte.

---

## 8. Errori da evitare (li abbiamo fatti)

- **Spendere su un canale prima di sapere se funziona in quella lingua.** Reddit tedesco e francese era quasi vuoto. Un lancio di prova minimo per canale e lingua, poi si scala.
- **Fidarsi della ricerca automatica per luogo.** "Occasioni Zurigo" ha restituito un garage a Briga. Controllare sempre quale sede è arrivata.
- **Interpretare un numero ambiguo del budget.** "Spendi gli altri 40" poteva voler dire 4 $ o 40 $: chiedere, e intanto restare sotto il tetto.
- **Tenere le scoperte solo nel report.** Un claim confermato da Simone va in `contesto/`, altrimenti la prossima sessione non lo sa.
- **Presentare i numeri come rappresentativi.** Sempre l'avviso sul campione.
- **Scrivere le schede come copy.** Gli angoli sono idee da testare; il copy si scrive dopo, con le regole di `contesto/04` e le skill di scrittura.

---

## 9. Prompt per far partire la nuova sessione

Da incollare, cambiando le parti tra parentesi:

```
Voglio rifare la ricerca pain fatta in progetti/2026-12-ricerca-pain-mercato,
ma su [mercato / segmento / prodotto]. Leggi prima:
- progetti/2026-12-ricerca-pain-mercato/GUIDA-METODO.md (il metodo)
- brief.md, report/01-pilota.md e report/02-fase2.md di quel progetto (come esempio di output)
- contesto/ per intero.
Crea un nuovo progetto progetti/AAAA-MM-[nome]/, fammi il grilling (una domanda alla volta)
sui punti della §1 della guida, poi proponimi un pilota. Budget: [X] $, tetto [Y] $.
Riportami la spesa cumulata a ogni messaggio.
```
