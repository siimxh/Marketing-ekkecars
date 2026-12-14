"""Verifica offline del blocco 02. Il controllo privato accetta una cartella estratta."""
from pathlib import Path
import argparse
import csv
import sqlite3
from contextlib import closing
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'02-SVIZZERA/02-archivio-testimonianze'

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as h:
        return list(csv.DictReader(h))

def verify(ok,reason):
    if not ok:
        raise ValueError(reason)

def run(folder=None):
    base = folder or FOLDER
    summary=read(base/'02-copertura.csv')
    pages=read(base/'02-forum-ripresa.csv')
    names=list(summary[0])[1:]
    totals=[sum(int(r[field]) for r in summary) for field in names]
    verify(totals==[81,61,51,49,18,18,10,10],'Totali per fonte')
    verify(len({r['fonte'] for r in summary})==len(summary),'Fonte duplicata')
    for src,expected in [('CH-F0001',(65,949,204,745,60,0)),('CH-F0377',(18,141,10,131,13,3))]:
        batch=[r for r in pages if r['fonte']==src]
        verify(len(set((r['discussione'],r['pagina_o_start']) for r in batch))==len(batch),'Pagina ripetuta')
        counts=tuple(sum(int(r[field]) for r in batch) for field in list(pages[0])[4:])
        verify((len(batch),*counts)==expected and counts[0]==counts[1]+counts[2],src)
        verify(counts[3]==int(next(r['voci'] for r in summary if r['fonte']==src)),'Registro forum')
    print('Controlli pubblici superati.',dict(zip(names,totals)))
    if not folder:
        return
    idx=read(folder/'indice-02.csv')
    with closing(sqlite3.connect((folder/'archivio.sqlite').resolve().as_uri()+'?mode=ro',uri=True)) as db:
        verify(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'Integrità')
        verify(not db.execute('PRAGMA foreign_key_check').fetchall(),'Riferimenti')
        found=db.execute("""SELECT v.id, l.fonte, v.episodio, v.lingua, v.pubblicazione, v.natura,
            coalesce(v.regione,'') FROM voci v JOIN lotti l ON l.id=v.lotto WHERE l.id LIKE 'CH-02-%'""").fetchall()
        cols='chiave fonte episodio lingua pubblicazione natura area'.split()
        verify(sorted(found)==sorted(tuple(r[k] for k in cols) for r in idx),'Indice e voci')
        amounts=db.execute("""SELECT i.voce,i.tipo,i.valuta FROM importi i JOIN voci v
             ON i.voce=v.id WHERE v.lotto LIKE 'CH-02-%'""").fetchall()
        verify(len(amounts)==47 and len({a[0] for a in amounts})==29,'Importi')
        for r in idx:
            choices=[(kind,curr) for uid,kind,curr in amounts if uid==r['chiave']
                     and kind in ('budget','offerta','listino','pagato')]
            verify(r['tipo_totale']==' '.join(sorted(set(k for k,c in choices))),'Tipo cifra')
            verify(int(r['prezzo_chf'])==any(c=='CHF' for k,c in choices),'Cifra in CHF')
            verify(int(r['esito_osservabile'])==(r['esito'] not in ('aperto','seguito','clausola')),'Esito')
        for rec in summary:
            group=[r for r in idx if r['fonte']==rec['fonte']]
            values=[]
            for sub in (group,[r for r in group if r['esito_osservabile']=='1'],
                        [r for r in group if r['tipo_totale']],[r for r in group if r['prezzo_chf']=='1']):
                values.extend((len(sub),len({r['episodio'] for r in sub})))
            verify(values==[int(rec[k]) for k in names],rec['fonte'])
        epis={r['episodio'] for r in idx}
        outcomes={r['episodio'] for r in idx if r['esito_osservabile']=='1'}
        with_amount={r['episodio'] for r in idx if r['prezzo_chf']=='1'}
        verify(len(epis)==61 and len(outcomes & with_amount)==9,'Intersezione')
        print('Controlli privati superati.',Counter(r['lingua'] for r in idx))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--copia',type=Path)
    run(parser.parse_args().copia)
