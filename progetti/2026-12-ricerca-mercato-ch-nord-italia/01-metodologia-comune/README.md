# Dizionario dell’archivio · versione 1

**Proposta personale · 14 dicembre 2026 · Spesa esterna 0 $.** [Schema SQL](../strumenti/schema.sql) · [Importatore](../strumenti/archivio.py) · [Test](../strumenti/test_archivio.py)

### Separazione e ammissibilità

Una voce è un post, un commento, una recensione o una citazione attribuibile a un caso. La stessa persona può intervenire più volte. Usare l’episodio per collegare più interventi sullo stesso caso quando dimostrabile. Tenere sondaggi aggregati, statistiche ufficiali, articoli redazionali e annunci nelle cartelle dedicate. Non contarli come testimonianze.

Il territorio va motivato. Usare CH per decisioni riferite al mercato svizzero, NI per esperienze riferite alle otto regioni del Nord Italia, TF se il rapporto tra paesi è parte dell’esperienza. Se l’area non è dimostrabile, lasciare il candidato in revisione fuori dai conteggi. Un forum italiano nazionale non prova l’appartenenza a NI. Una sede svizzera non dimostra il domicilio dell’autore.

### Registri e campi

- **fonti**. Registro CSV per archivio. ID stabile con prefisso CH-, NI- o TF-, canale, URL pubblico canonico, territorio, stato, ultima verifica ISO e limiti. Includere lingua e metodo d’accesso in limite quando utili. Stati consigliati da_verificare, accessibile, parziale, bloccata, esaurita. Non cambiare URL sotto lo stesso ID. Il cursore di ripresa risiede nel database.
- **lotti**. ID stabile, fonte, data di raccolta, metodo, cursore iniziale e successivo, impronta SHA-256 del documento, righe ricevute, nuove, ripetute e sospette. Le sospette sono incluse nelle nuove e vanno riviste prima dell’analisi. I cursori devono essere riproducibili, privi di credenziali e di dati personali.
- **voci**. Origine stabile, URL, discussione, episodio, data di pubblicazione, lingua, regione, località, prova territoriale, residenza solo per macroarea, mercato d’acquisto, natura, stelle, testo originale anonimizzato, traduzione distinta, marca, modello, anno, motore, condizione, km, formula, permuta, riferimento storico e nota. Usare null o omettere i campi ignoti. Data precisa YYYY-MM-DD. Una data parziale resta nella nota. Conservare solo il contenuto riutilizzabile secondo le regole della fonte.
- **importi**. Una voce può avere più cifre tipizzate, in valuta originale CHF, EUR o ND. Minimo e massimo in centesimi interi, uguali per cifre puntuali. Limite mancante a null. Annotare in perimetro termini aperti, frequenza, accessori, durata e condizioni. Un intervallo che tocca o attraversa la soglia rimane separato. Nessuna deduzione automatica del budget. Tipi ammessi in TIPI nello script.
- **codifiche**. Tabella vuota fino al consolidamento. Una riga per voce, versione del metodo e codice. Fase, motivazione, conseguenza, obiezione, alternativa, decisione, prova e affidabilità sono interpretazioni separate dal testo. Non sovrascrivere una versione precedente.

### Documento di importazione per il futuro pilota

Esempio sintetico di struttura. Il dominio example.org è riservato agli esempi. Non registrarlo come fonte reale.

```json
{
  "area":"CH","fonte":"CH-F001","id":"CH-L001","data":"2026-12-14",
  "metodo":"esplorativo","da":"","prossimo":"pagina-2","anonimizzato":true,
  "voci":[{
    "origine":"example.org:post:123","url":"https://example.org/post/123",
    "lingua":"IT","prova_area":"Esempio sintetico CH","natura":"estratto",
    "testo":"Esempio sintetico di rata di 200 CHF.",
    "importi":[{"tipo":"rata","originale":"200 CHF","valuta":"CHF",
      "minimo_centesimi":20000,"massimo_centesimi":20000,"perimetro":"mensile"}]
  }]
}
```

Metodi ammessi `esplorativo`, `mirato`, `controprova`, `storico`. Nature ammesse `estratto`, `testo`, `sintesi`, `citazione_media`. Prima del lotto rivedere manualmente tutti i campi, inclusi URL e note. Rimuovere identificativi personali, nomi, telefoni, username ed email. Il controllo automatico rudimentale non garantisce anonimato. Nessuna raccolta di dati dei lead.

### Doppioni e modifiche

Usare dominio canonico e ID nativo del contributo in origine, mai il nome dell’autore o il numero di pagina. In mancanza di ID, assegnare una chiave documentata e stabile per fonte e contributo. L’importatore conserva l’impronta dell’origine. Lo stesso ID nello stesso mercato con lo stesso testo non aumenta il conteggio. Le modifiche dei metadati non aggiornano automaticamente la versione esistente. Un testo cambiato o la medesima origine in un secondo mercato fermano il lotto per revisione. Testi uguali con ID diversi vengono collegati per controllo. Le parafrasi e le ripubblicazioni richiedono revisione separata.

Il registro dei lotti è la tabella lotti di ciascun archivio. Viene esportato in CSV con il salvataggio. Non sommare i tre mercati. Frequenze e segmentazione restano fuori da 01A.
