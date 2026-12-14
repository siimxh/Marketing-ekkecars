"""Aggregazione 2025 dei movimenti AHOI. Serve cartella sorgente e cartella destinazione."""
from collections import Counter
import csv
from pathlib import Path
import sys
from importazioni_ch import records,CH,STAT,scrivi

FASCE = ["m00_11","m12_23","m24_35","m36_47","m48_59","m60_119","m120_piu","nd"]

def fascia(r):
    try:
        m = int(r["Alter_Monate"])
    except (TypeError,ValueError):
        return "nd"
    return "nd" if m<0 else FASCE[m//12] if m<60 else "m60_119" if m<120 else "m120_piu"

def serie(src,dest):
    with (STAT/"fonti-07.csv").open() as f:
        links = [l for l in csv.DictReader(f) if l["file"].endswith(".txt")]
    assert len(links)==12 and len({l["sha256"] for l in links})==12
    risultati, riepilogo, marche = [], [], {}
    for mese,link in enumerate(links,1):
        nome = link["file"]
        assert nome.startswith(f"AHOI-2025{mese:02d}-")
        c = Counter()
        ct = {x:Counter() for x in CH}
        for r in records(src/nome,link["sha256"]):
            c["righe"] += 1
            if r["Fahrzeugart"]!="001 Personenwagen":
                continue
            c["auto"]+=1
            assert r["Halterwechsel"] in ("","ja") and r["Gebrauchtimport"] in ("","ja")
            kt = r["Aktueller_Inverkehrssetzungskanton"]
            if r["Halterwechsel"]!="ja":
                continue
            c["cambi"]+=1
            if kt not in CH:
                c["esclusi"]+=1
                continue
            if r["Gebrauchtimport"]=="ja":
                c["anche_import"]+=1
            fascia_auto = fascia(r)
            c["inclusi"]+=1
            ct[kt][fascia_auto]+=1
            marca = r["Marke"].strip()
            marche.setdefault(("TI" if kt=="TI" else "altri_25",marca),Counter())[fascia_auto]+=1
        assert c["inclusi"]+c["esclusi"]==c["cambi"]
        assert c["inclusi"]==sum(sum(z.values()) for z in ct.values())
        riepilogo.append([mese,*[c[k] for k in ("righe","auto","cambi","esclusi","inclusi","anche_import")]])
        for kt,z in sorted(ct.items()):
            risultati.append([mese,kt,sum(z.values()),*[z[k] for k in FASCE]])
    per_marca = {}
    for (kt,marca),z in marche.items():
        nome = marca if sum(z.values())>=100 else "ALTRE SOTTO 100"
        per_marca.setdefault((kt,nome),Counter()).update(z)
    dest.mkdir(exist_ok=True,parents=True)
    misure = " totale "+" ".join(FASCE)
    scrivi(dest,"cambi-2025-07.csv","mese cantone"+misure,risultati)
    scrivi(dest,"marche-2025-07.csv","area marca"+misure,
           [[*k,sum(z.values()),*[z[i] for i in FASCE]] for k,z in sorted(per_marca.items())])
    scrivi(dest,"controlli-07.csv","mese righe auto cambi esclusi_per_territorio inclusi_CH anche_import_CH",riepilogo)

if __name__=="__main__":
    serie(*map(Path,sys.argv[1:]))
