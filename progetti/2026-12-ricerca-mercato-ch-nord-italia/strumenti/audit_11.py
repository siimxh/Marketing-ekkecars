"""Verifica di copertura su copie SQLite locali, senza esportare testi o indirizzi."""
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata
from contextlib import closing
from archivio import ROOT, db

def norm(t):
    return " ".join(re.findall(r"\w+",unicodedata.normalize("NFKC",t or "").casefold()))

def storico():
    old,urls=[],set()
    with (ROOT/"00-gestione-progetto/inventario-storico.csv").open() as f:
        for record in csv.DictReader(f):
            if record["ruolo"] not in ("storico","replica"):
                continue
            path=ROOT.parents[1]/record["percorso_dal_repo"]
            if sha256(path.read_bytes()).hexdigest()!=record["sha256"]:
                raise ValueError(f"{path.name} versione cambiata")
            with path.open() as inp:
                for r in csv.DictReader(inp):
                    if r.get("duplicato_di"):continue
                    if norm(r["testo"]):old.append(norm(r["testo"]))
                    if r.get("url"):urls.add(r["url"].strip())
    return old,urls

def verifica(out):
    old,urls=storico()
    righe=[]
    chiavi,impronte=set(),set()
    for area in ("CH","NI","TF"):
        with closing(sqlite3.connect(db(ROOT,area).resolve().as_uri()+"?mode=ro",uri=True)) as c:
            c.row_factory=sqlite3.Row
            assert c.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
            assert not c.execute("PRAGMA foreign_key_check").fetchall()
            assert c.execute("SELECT COUNT(*) FROM codifiche").fetchone()[0]==0
            rows=c.execute("SELECT v.*, l.fonte FROM voci v JOIN lotti l ON v.lotto=l.id").fetchall()
            assert len(rows)==c.execute("SELECT COUNT(*) FROM voci").fetchone()[0]
            m=Counter(voci=len(rows),fonti=len({x["fonte"] for x in rows}),lotti=len({x["lotto"] for x in rows}))
            for r in rows:
                assert r["chiave"] not in chiavi
                chiavi.add(r["chiave"])
                m["impronte_gia_viste"]+=int(r["impronta"] in impronte)
                impronte.add(r["impronta"])
                t=norm(r["testo"])
                m["testo_identico_storico"]+=int(t in old)
                m["url_identico_replica"]+=int(r["url"] in urls)
                m["testo_contenuto_60"]+=int(any(min(len(t),len(x))>=60 and (t in x or x in t) for x in old))
                m["richiami_storici"]+=int(bool(r["riferimento_storico"]))
                m["senza_episodio"]+=int(not r["episodio"])
                m["senza_regione"]+=int(not r["regione"])
                m["lingua_"+r["lingua"]]+=1
                m["fonte_"+r["fonte"]]+=1
                m["regione_"+(r["regione"] or "ND")]+=1
            if rows:
                m["episodi_con_id"]=len({v["episodio"] for v in rows if v["episodio"]})
                m["voci_con_importi"]=c.execute("SELECT count(distinct voce) FROM importi").fetchone()[0]
                for r in c.execute("SELECT * FROM importi"):
                    m["importi"]+=1
                    m["importi_"+r["valuta"]]+=1
                    m["tipo_"+r["tipo"]+"_"+r["valuta"]]+=1
                    if r["tipo"] in ("pagato","budget") and r["valuta"]=="CHF":
                        a,b=r["minimo_centesimi"],r["massimo_centesimi"]
                        k=("sopra" if a is not None and a>3000000 else "sotto" if b is not None and b<3000000
                           else "esatto" if a==b==3000000 else "aperto_o_a_cavallo")
                        m[r["tipo"]+"_CHF_"+k]+=1
            righe.extend((area,k,v) for k,v in sorted(m.items()))
    out.parent.mkdir(exist_ok=True,parents=True)
    with out.open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["area","misura","conteggio"])
        w.writerows(righe)

if __name__=="__main__":
    verifica(Path(sys.argv[1]))
