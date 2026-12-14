"""Rigenera le serie nord-italiane da PDF ministeriali con PyMuPDF."""
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
import sys
import fitz

REGIONI = {
    "Piemonte": "ALESSANDRIA|ASTI|BIELLA|CUNEO|NOVARA|TORINO|VERBANIA|VERCELLI",
    "Valle d’Aosta": "AOSTA",
    "Lombardia": "BERGAMO|BRESCIA|COMO|CREMONA|LECCO|LODI|MANTOVA|MILANO|MONZA E DELLA BRIANZA|PAVIA|SONDRIO|VARESE",
    "Liguria": "GENOVA|IMPERIA|LA SPEZIA|SAVONA",
    "Trentino-Alto Adige": "TRENTO|BOLZANO-BOZEN",
    "Veneto": "BELLUNO|PADOVA|ROVIGO|TREVISO|VENEZIA|VERONA|VICENZA",
    "Friuli-Venezia Giulia": "GORIZIA|PORDENONE|TRIESTE|UDINE",
    "Emilia-Romagna": "BOLOGNA|FERRARA|FORLI' CESENA|MODENA|PARMA|PIACENZA|RAVENNA|REGGIO NELL'EMILIA|RIMINI"
}
AREA = {pr: rg for rg, pr_list in REGIONI.items() for pr in pr_list.split("|")}
# Nei nomi su più righe rimane talvolta solo la riga allineata al totale.
NOMI = {"BOZEN":"BOLZANO-BOZEN","BRIANZA":"MONZA E DELLA BRIANZA",
        "NELL'EMILIA":"REGGIO NELL'EMILIA"}
NUMERO = re.compile(r"(?:[\d.]+(?:,00)?|#+)$")
MESI = "GENNAIO FEBBRAIO MARZO APRILE MAGGIO GIUGNO LUGLIO AGOSTO SETTEMBRE OTTOBRE NOVEMBRE DICEMBRE".split()

def valore(s):
    if "#" in s:
        return None
    return int(s.removesuffix(",00").replace(".", ""))

def righe(path, mese):
    with fitz.open(path) as doc:
        testo = doc[0].get_text().upper()
        assert "RESIDENZA" in testo and mese[:4] in testo and MESI[int(mese[5:])-1] in testo, mese
        for pg in doc:
            # Porta le rotazioni e le scale tipografiche alla stessa larghezza.
            parole = [(*(fitz.Rect(w[:4]) * pg.rotation_matrix * (842 / pg.rect.width)),
                       w[4]) for w in pg.get_text("words")]
            numeri = [w for w in parole if NUMERO.fullmatch(w[4])]
            dx = max(w[2] for w in numeri)
            for w in sorted((x for x in numeri if dx-x[2] < 6),key=lambda x:x[1]):
                y = (w[1]+w[3])/2
                linea = sorted(k for k in parole if abs((k[1]+k[3])/2-y) < 2.9)
                nome = " ".join(k[4] for k in linea if k[0]<150 and re.search("[A-Z]",k[4]))
                importi = [valore(k[4]) for k in linea if NUMERO.fullmatch(k[4])]
                if len(importi) < 2:
                    continue
                totale = importi[-1]
                somma = sum(importi[:-1])
                if totale is None:
                    assert nome == "TOTALE" and mese in ("2024-09","2024-12")
                else:
                    assert totale == somma, (mese,nome,totale,somma)
                yield NOMI.get(nome,nome), somma, totale is None

def scrivi(folder, filename, header, rows):
    with (folder / filename).open("w",encoding="utf-8",newline="") as out:
        w = csv.writer(out,lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)

def serie(src,dest):
    manifest = Path(__file__).resolve().parents[1] / "03-NORD-ITALIA/03-statistiche/fonti-05.csv"
    with manifest.open() as f:
        fonts = list(csv.DictReader(f))
    assert len({r["sha256"] for r in fonts}) == len(fonts) == 72
    assert {r["mese"] for r in fonts} == {f"{y}-{m:02}" for y in range(2020,2026) for m in range(1,13)}
    mesi, province, aggregati = [], [], Counter()
    for record in fonts:
        mese = record["mese"]
        f = src / (mese+".pdf")
        if sha256(f.read_bytes()).hexdigest() != record["sha256"]:
            raise ValueError(f"{mese} versione cambiata")
        rig = list(righe(f,mese))
        assert len(rig)==108 and len({r[0] for r in rig})==108 and rig[-1][0]=="TOTALE", mese
        nazionale = rig[-1][1]
        assert sum(r[1] for r in rig[:-1]) == nazionale, mese
        prov = {k:v for k,v,_ in rig if k in AREA}
        assert len(prov)==47 and prov.keys()==AREA.keys(),(mese,AREA.keys()-prov.keys())
        mesi.append([mese,sum(prov.values()),nazionale,"ricostruito" if rig[-1][2] else "letto"])
        for k,v in sorted(prov.items()):
            province.append([mese,AREA[k],k,v])
            aggregati[mese[:4],AREA[k]] += v
    dest.mkdir(exist_ok=True,parents=True)
    scrivi(dest,"province-05.csv","mese regione provincia nuove_autovetture",province)
    scrivi(dest,"regioni-05.csv","anno regione nuove_autovetture",
           [[*k,v] for k,v in sorted(aggregati.items())])
    scrivi(dest,"controlli-05.csv","mese nuove_nord totale_italia_controllo origine_totale_italia",mesi)

if __name__ == "__main__":
    serie(*map(Path,sys.argv[1:]))
