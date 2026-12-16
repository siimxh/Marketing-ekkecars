# Ripresa e salvataggio

**Proposta personale · Spesa esterna 0 $.** Eseguire i comandi dalla cartella del progetto con Python 3.11 o successivo. Solo libreria standard. Gli strumenti non scaricano dati.

### Fase 2 · Passo 4 · Ripristino corrente

Usare solo **ekkecars-F2-4-CH-privato.zip** per CH. Verificare SHA256SUMS nella cartella estratta. La copia è autonoma. Ripristinare archivio.sqlite nel percorso privato CH oppure usare il registro incluso e importare in una copia vuota solo i 33 JSON di ordine-importazione.txt in sequenza. Non sommare versioni. Non caricare i CSV come voci. NI conserva la copia 08, TF resta vuota. Eseguire `python3 strumenti/audit_11.py /tmp/controllo-F2-4.csv` e confrontare con `00-gestione-progetto/F2-4-attivo.csv`. Attesi 292 messaggi CH, 116 importi e zero righe da CH-F0002. Il file F2-4-copertura.csv conserva i totali lordi di riconciliazione, inclusi i 20 sospesi. Non usarlo per l’analisi.

Escludere CH-F23-0002 anche dalle analisi sui periodi precedenti. Nel foglio privato E01–E07 sono nuovi, E08–E10 sono precedenti. La numerazione locale delle righe SQLite può cambiare. Usare le chiavi stabili delle voci. Il pacchetto contiene i dati e i controlli del passo 4. Per gli altri passi usare i resoconti metodologici in Git rispettando le esclusioni correnti.

### Fase 2 · Passo 3 · Storico, non ripristinare per l’analisi corrente

Copia privata ekkecars-F2-3-CH-privato.zip per CH con 297 voci e 32 lotti. NI resta a 127 e TF a 0. Controllare SHA256SUMS. Usare il database o ricostruire in una cartella vuota con il registro corrente e i soli JSON elencati in ordine-importazione.txt. I tre CH-F23 vengono dopo i nove CH-F22. Mai importare i CSV di lavoro come nuove testimonianze. Per l’audit sui tre mercati eseguire `python3 strumenti/audit_11.py /tmp/controllo-F2-3.csv` e confrontare con F2-3-copertura.csv. Il foglio privato collega 30 voci del passo 3 e cinque precedenti. D01–D04 sono controlli separati. I risultati precedenti restano fotografie storiche.

### Fase 2 · Blocco 2 · Storico

Copia privata ekkecars-F2-2-CH-privato.zip per CH con 267 voci e 29 lotti. NI resta alla copia 08 con 127 voci, TF è vuoto. Verificare SHA256SUMS e usare il database oppure ricostruire da zero con il registro corrente nella sequenza esatta di ordine-importazione.txt. L’ordine alfabetico non è sufficiente perché CH-F22 deve seguire CH-F2B. Le tabelle di lavoro, il confronto storico e la giurisprudenza sono separati dai lotti. Il foglio privato collega 44 interventi in 18 righe di analisi. Per riprodurre i conteggi eseguire `python3 strumenti/audit_11.py /tmp/controllo-F2-2.csv` e confrontare con F2-2-copertura.csv. Il nuovo blocco non ha sostituito gli estratti precedenti.

### Fase 2 · 1C · Storico

Usare ekkecars-F2-1C-CH-privato.zip per CH (241 voci, 20 lotti) ed ekkecars-08-NI-privato.zip per NI (127 voci). TF vuoto. Le copie precedenti restano fotografie storiche. Verificare SHA256SUMS e ripristinare per ciascun mercato il database oppure i lotti in ordine, una sola volta. Per riprodurre i conteggi eseguire `python3 strumenti/audit_11.py /tmp/controllo-1C.csv` e confrontare con F2-1C-copertura.csv. Il registro privato 1B distingue pagine campionate e complete. Nel registro 1C distinguere recensioni e articoli. I file revisione e documenti non sono lotti.

### Controllo iniziale

```sh
git status -sb
python3 strumenti/inventario.py
python3 strumenti/test_archivio.py
python3 strumenti/archivio.py stato
```

Su un nuovo clone del solo 01A, eseguire prima `python3 strumenti/archivio.py init`. Crea tre archivi vuoti e conserva i registri preesistenti. Se risultano raccolte successive, recuperare invece i database dalle copie. Confrontare lo stato con l’ultima sessione e riprendere dal cursore per fonte. Non rieseguire la ricerca da pagina uno.

### Dal blocco 01B

Compilare i registri di fonti in ciascun mercato. Usare `python3 strumenti/archivio.py sincronizza`. L’operazione aggiunge o aggiorna le schede senza azzerare i cursori e non cancella le fonti omesse. Nessuna acquisizione di voci in 01B.

### Dal pilota 01C

Preparare un documento JSON anonimizzato per lotto in una sottocartella locale ignorata da Git. Vedere [schema ed esempio](../01-metodologia-comune/README.md). Usare il codice dell’area e il percorso effettivo con `python3 strumenti/archivio.py importa CH percorso-lotto.json`. Il cursore iniziale è la stringa vuota. I lotti successivi devono ripartire dal valore prossimo salvato. Usare fine per l’ultima pagina. In caso di errore il lotto viene annullato compreso l’avanzamento. Si può rilanciare il file identico.

### Copia e ripristino

Eseguire fra lotti, a importazioni ferme, `python3 strumenti/salvataggio.py`. Copia in una nuova directory locale datata i tre database, i registri e gli export CSV separati. Eseguire `sha256sum -c SHA256SUMS` nella copia. Una copia locale non protegge dalla perdita dell’ambiente. Prima di archiviare dati reali va prevista una destinazione privata persistente. Non inviare database, file di lavoro o materiali interni al repository pubblico.

Per il ripristino verificare il manifesto e lavorare su una nuova copia del progetto. Per ogni area riposizionare archivio.sqlite nella relativa sottocartella 02-archivio-testimonianze/locale e registro.csv in 01-fonti. Eseguire stato e controllare i cursori. Conservare i vecchi archivi finché la verifica non è conclusa. Gli export CSV sono dati, importare le colonne testuali come testo nei fogli elettronici.

### Uso e spesa

Il budget esterno è zero. La misurazione della finestra di cinque ore rimane locale in `locale/limite.csv`. Il consumo osservato in punti è il residuo iniziale meno quello finale soltanto senza ripristino o attività concorrenti. Non ricavare token assoluti o consumi dei futuri blocchi da una singola lettura.

### Dopo il blocco 02

La copia privata 02 sostituisce le precedenti solo per CH. Contiene 196 voci. NI conserva la sua copia 01C.2 da 100 voci. Tenere il file integrazioni-storiche-escluse.json separato dalle importazioni. Se si riparte su database vuoti e sincronizzati, per CH importare CH-01C1-001.json, poi i due CH-01C3-*.json, infine i cinque CH-02-*.json. Verificare che siano presenti gli otto lotti. In alternativa ripristinare direttamente la copia SQLite di CH. I controlli pubblici si eseguono con `python3 strumenti/verifica_02.py`. I controlli completi usano `python3 strumenti/verifica_02.py --copia /percorso/cartella` sul pacchetto estratto. Non inserire gli archivi privati in Git.

### Dopo 07

La copia CH 03 sostituisce la 02 e contiene 201 voci. NI ha ancora la copia 01C.2. I blocchi statistici 04–07 si riproducono tramite i manifesti delle fonti e gli script nei rispettivi rapporti. Le serie mobili USTRA vengono aggiornate sullo stesso indirizzo. Non sovrascrivere una versione precedente se le impronte cambiano.

La copia NI 08 successiva contiene entrambi i lotti e sostituisce la 01C.2. Ripristino verificato di 127 voci. Per CH usare la 03 con 201 voci. I manifesti delle fonti statistiche non sono lotti di voci.

### Versioni da usare a chiusura

Ripristinare **ekkecars-12-CH-privato.zip** e **ekkecars-08-NI-privato.zip**. Sostituiscono le copie intermedie dei rispettivi mercati. Attesi 214 e 127 record. Verificare SHA256SUMS di ogni pacchetto, mantenere i due database separati e leggere incroci-11-12.csv prima di unire lo storico. Le prove di ripristino dai lotti hanno confrontato tutte le tabelle con le copie SQLite. Il file 12-copertura.csv si riproduce con python3 strumenti/audit_11.py su un nuovo percorso di uscita.

Le copie statistiche private ekkecars-CH-fonti-statistiche-20261214.zip e ekkecars-NI-fonti-statistiche-20261214.zip conservano 32 e 77 documenti sorgente, oltre alle tabelle e alle impronte. I file grezzi USTRA restano privati, usare solo aggregazioni. Gli strumenti di estrazione aggiuntivi usano xlrd 2 e PyMuPDF 1.26.6. I dati dei sondaggi, dei report trimestrali e dei passaggi regionali sono trascritti dalle pagine indicate nei rapporti. Le pagine doganali hanno un registro di URL separato. Verificarne l’attualità a ogni riutilizzo.

### Fase 2 · 1A · Storico

La copia privata ekkecars-F2-1A-CH-privato.zip contiene 220 voci CH in 14 lotti e sostituisce la copia 12 per il ripristino corrente. Non sommare i due database. La copia NI 08 resta invariata. In caso di confronto temporale conservare la fotografia 12 separata. Il registro delle schede tedesche è nella copia privata.
