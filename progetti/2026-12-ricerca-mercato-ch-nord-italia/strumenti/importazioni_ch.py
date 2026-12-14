"""Aggrega dati USTRA senza esportare CAP, identificativi o singoli record."""
from collections import Counter
import csv
from hashlib import sha256
import io
from pathlib import Path
import sys
from serie_ch import scrivi

CH = set("AG AI AR BE BL BS FR GE GL GR JU LU NE NW OW SG SH SO SZ TG TI UR VD VS ZG ZH".split())
STAT = Path(__file__).resolve().parents[1] / "02-SVIZZERA/03-statistiche"

def records(path, impronta):
    data = path.read_bytes()
    if sha256(data).hexdigest() != impronta:
        raise ValueError(f"{path.name} versione cambiata")
    try:
        testo = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        testo = data.decode("latin1")
    if testo.startswith("Gebrauchtfahrzeuge"):
        testo = testo.split("\n",1)[1]
    return csv.DictReader(io.StringIO(testo), delimiter="\t", quoting=csv.QUOTE_NONE)

def fascia(row):
    try:
        y,m = int(row["Erstinverkehrsetzung_Jahr"]), int(row["Erstinverkehrsetzung_Monat"])
        y2,m2 = int(row["Ersterfassung_Jahr"]), int(row["Ersterfassung_Monat"])
    except (ValueError,TypeError):
        return "nd"
    delta = (y2-y)*12 + m2-m
    if y<1886 or delta<0 or not 1<=m<=12 or not 1<=m2<=12:
        return "nd"
    return "m00_11" if delta<12 else "m12_23" if delta<24 else "m24_59" if delta<60 else "m60_piu"

def totale(c):
    return [sum(c.values()),*[c[k] for k in ("m00_11","m12_23","m24_59","m60_piu","nd")]]

def serie(src,dest):
    with (STAT/"fonti-06.csv").open() as f:
        links = list(csv.DictReader(f))
    usato, controlli, nuovo, marche, periodi = [], [], [], [], []
    concentrazione = Counter()
    for link in links:
        name = link["file"]
        if not name.endswith(".txt"):
            continue
        file = src / name
        year = link["anno"]
        if name.startswith("NEUZU"):
            per_marca = {}
            dates = set()
            for row in records(file,link["sha256"]):
                if row["Fahrzeugart_Code"] != "001":
                    continue
                dates.add((row["Datenstand"],row["Neuzulassungen_von"],row["Neuzulassungen_bis"]))
                valori = [int(row[k]) for k in ["Generalimport","Direktimport","Parallelimport","Total"]]
                assert sum(valori[:3]) == valori[-1] and min(valori)>=0
                per_marca.setdefault(row["Marke"],Counter()).update(dict(enumerate(valori)))
            assert len(dates)==1
            date,da,a = dates.pop()
            assert a.endswith(year)
            c = sum(per_marca.values(),Counter())
            nuovo.append([da,a,date,*[c[i] for i in range(4)]])
            for marca,c in sorted(per_marca.items()):
                if c[3] >= 100:
                    marche.append([da,a,marca,*[c[i] for i in range(4)]])
            continue
        by, part, check, mesi, dates = {},{},Counter(),set(),set()
        for row in records(file,link["sha256"]):
            if row["Fahrzeugart_Code"] != "001":
                continue
            assert row["Fahrzeugart"]=="Personenwagen" and row["Inverkehrsetzung_Kanton"] is not None
            check["totale"] += 1
            kt = row["Inverkehrsetzung_Kanton"]
            if kt not in CH:
                check["fl" if kt=="FL" else "fuori"] += 1
                continue
            if row["Ersterfassung_Jahr"] != year or row["Ersterfassung_Monat"] not in {f"{i:02}" for i in range(1,13)}:
                check["data_nd"] += 1
                continue
            mese = int(row["Ersterfassung_Monat"])
            mesi.add(mese)
            dates.add(row.get("Datenstand",""))
            paese = {"Italien":"IT","Deutschland":"DE","Frankreich":"FR"}.get(row["Erstinverkehrsetzung_Staat"],"altri_o_nd")
            lag = fascia(row)
            by.setdefault((kt,paese),Counter())[lag]+=1
            if mese<=11 and kt!="TI" and paese=="IT" and lag in ("m00_11","m12_23"):
                concentrazione[year,row["Marke"]]+=1
            if mese<=11:
                part.setdefault(("TI" if kt=="TI" else "altri_25",paese),Counter())[lag]+=1
            check["ok"]+=1
        assert mesi==set(range(1,12 if year=="2026" else 13)) and len(dates)==1, (name,mesi,dates)
        assert check["totale"]==sum(check[k] for k in ["ok","data_nd","fl","fuori"])
        assert len({k for k,p in by})==26
        for kt in sorted(CH):
            for p in ["IT","DE","FR","altri_o_nd"]:
                usato.append([year,max(mesi),kt,p,*totale(by.get((kt,p),Counter()))])
        for (area,p),c in sorted(part.items()):
            periodi.append([year,area,p,*totale(c)])
        controlli.append([year,max(mesi),dates.pop(),*[check[k] for k in ["totale","fl","fuori","data_nd","ok"]]])
    dest.mkdir(exist_ok=True,parents=True)
    misure = " paese_prima_immatricolazione totale m00_11 m12_23 m24_59 m60_piu nd"
    scrivi(dest,"usato-importato-06.csv","anno ultimo_mese cantone"+misure,usato)
    scrivi(dest,"gen-nov-06.csv","anno area"+misure,periodi)
    scrivi(dest,"controlli-06.csv","anno ultimo_mese stato_fonte totale_001 FL altri_codici data_non_valida_CH inclusi_CH",controlli)
    raggruppati = Counter()
    for (year,marca),value in concentrazione.items():
        raggruppati[year,marca if value>=25 else "ALTRE SOTTO 25"] += value
    scrivi(dest,"concentrazione-06.csv","anno marca unita_gen_nov_IT_0_23_mesi_altri_25",
           [[*k,v] for k,v in sorted(raggruppati.items())])
    tipi = " generale diretto parallelo totale"
    scrivi(dest,"nuovo-CH-FL-06.csv","dal al stato_fonte"+tipi,nuovo)
    scrivi(dest,"marche-nuovo-CH-FL-06.csv","dal al marca"+tipi,marche)

if __name__=="__main__":
    serie(*map(Path,sys.argv[1:]))
