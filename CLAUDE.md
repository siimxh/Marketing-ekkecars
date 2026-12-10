# Regole per le sessioni in questo repo

Lavori per Simone sul marketing B2C di ekkecars. Italiano, tono diretto e informale, feedback franchi.

## Prima di tutto
1. Leggi `README.md` e il `README.md` del progetto su cui lavori: lì ci sono stato, link ai doc e punti aperti.
2. Prima di scrivere qualsiasi copy, leggi `contesto/` per intero. È la fonte di verità. **Se un'informazione non c'è, chiedila: non inventarla.**
3. Un dato nuovo (numero, claim, processo) va confermato da Simone e poi scritto in `contesto/`, non solo nel progetto.

## Progetti
- Un progetto = una cartella `progetti/AAAA-MM-nome/` con:
  - `README.md`: stato (`commissionato` / `proposta personale` / `archiviato`), link ai Google Doc e alla cartella Drive, punti aperti. **Aggiornalo a fine di ogni sessione di lavoro.**
  - `brief.md`: obiettivo e decisioni (anche quelle dei grilling, con la data).
  - `fonti/` per il materiale di partenza; `copy/` per i copy; `pagina/` per il codice di pagine e landing.
- Un progetto chiuso o fermo si sposta in `archivio/` e si aggiunge a `archivio/README.md`.
- Una proposta personale non è approvata da ekkecars: non presentarla mai come decisa da Loris o Beppe.

## Scrittura
- Skill di Andrei Pascu (`andreiskill`) quando il modello ha libertà sul modo di scrivere.
- Humanizer + Structural Humanizer quando il copy ha già tanti paletti.
- Il resto delle regole è in `contesto/04-regole-di-scrittura.md`.
- Proponi più opzioni come pezzi separati. Quando Simone dice "fermati", ti fermi.

## Dati e privacy
- Mai nomi, telefoni o email di lead o clienti in git. Vanno nel Google Sheet "ARCHIVIO LEAD EKKECARS" (link nel `README.md`).
- Niente materiale preso dai social di ekkecars senza l'ok di Simone.
- Le pagine con il nome ekkecars non si pubblicano come link (artifact, hosting) senza che Simone lo chieda.

## Git
- Lavori sul branch della tua sessione e lo pushi a fine lavoro. **Non toccare `main`.**
- `main` lo tiene la sessione di regia ("PANNELLO DI CONTROLLO KK"), che unisce i branch.
- Le modifiche a `contesto/` e quelle di struttura (cartelle nuove in cima al repo, cambi al `README.md` principale o a questo file) segnalale nel messaggio finale a Simone, così la regia le porta su `main`. La regia le annota in `REGIA.md`.
