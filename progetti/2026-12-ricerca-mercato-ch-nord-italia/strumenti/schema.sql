CREATE TABLE IF NOT EXISTS fonti(
 id TEXT PRIMARY KEY NOT NULL, canale TEXT NOT NULL, url TEXT NOT NULL,
 territorio TEXT NOT NULL, stato TEXT NOT NULL, verifica TEXT, limite TEXT,
 cursore TEXT NOT NULL DEFAULT '', UNIQUE(url,territorio)
);
CREATE TABLE IF NOT EXISTS lotti(
 id TEXT PRIMARY KEY NOT NULL, fonte TEXT NOT NULL REFERENCES fonti(id),
 data TEXT NOT NULL, metodo TEXT NOT NULL, da TEXT NOT NULL, prossimo TEXT NOT NULL,
 sha256 TEXT UNIQUE NOT NULL, ricevute INTEGER NOT NULL, nuove INTEGER NOT NULL,
 ripetute INTEGER NOT NULL, da_verificare INTEGER NOT NULL,
 CHECK(ricevute=nuove+ripetute)
);
CREATE TABLE IF NOT EXISTS voci(
 id TEXT PRIMARY KEY NOT NULL, lotto TEXT NOT NULL REFERENCES lotti(id),
 chiave TEXT UNIQUE NOT NULL, url TEXT NOT NULL, discussione TEXT, episodio TEXT,
 pubblicazione TEXT, lingua TEXT NOT NULL, regione TEXT, localita TEXT,
 prova_area TEXT NOT NULL, residenza TEXT, mercato_acquisto TEXT,
 natura TEXT NOT NULL, stelle INTEGER CHECK(stelle BETWEEN 1 AND 5),
 testo TEXT NOT NULL, impronta TEXT NOT NULL, possibile_duplicato TEXT,
 traduzione TEXT, marca TEXT, modello TEXT, anno INTEGER, motore TEXT,
 condizione TEXT, km INTEGER CHECK(km>=0), formula TEXT, permuta TEXT,
 riferimento_storico TEXT, nota TEXT
);
CREATE INDEX IF NOT EXISTS contenuto ON voci(impronta);
CREATE TABLE IF NOT EXISTS importi(
 voce TEXT NOT NULL REFERENCES voci(id), posizione INTEGER NOT NULL, tipo TEXT NOT NULL,
 originale TEXT NOT NULL, valuta TEXT NOT NULL CHECK(valuta IN ('CHF','EUR','ND')),
 minimo_centesimi INTEGER CHECK(minimo_centesimi>=0),
 massimo_centesimi INTEGER CHECK(massimo_centesimi>=minimo_centesimi AND massimo_centesimi>=0),
 perimetro TEXT, PRIMARY KEY(voce,posizione)
);
CREATE TABLE IF NOT EXISTS codifiche(
 voce TEXT NOT NULL REFERENCES voci(id), versione TEXT NOT NULL, codice TEXT NOT NULL,
 fase TEXT, motivazione TEXT, conseguenza TEXT, obiezione TEXT, alternativa TEXT,
 decisione TEXT, prova TEXT, affidabilita TEXT, PRIMARY KEY(voce,versione,codice)
);
