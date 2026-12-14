"""Verifica offline degli indici Trustpilot preesistenti. Nessuna richiesta HTTP."""
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
import csv
import hashlib
import itertools
import os
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '02-SVIZZERA/02-archivio-testimonianze'
PRIVATE = OUT / 'locale/p4'
PROFILES = dict(zip(['AMAG','AMAG Leasing','Auto Schiess','AutoScout24.ch',
    'BANK-now','CARIFY','Carvolution','Clyde','Emil Frey','FlatDrive','LeaseTeq','gowago'],
    [f'CH-F{n:04}' for n in range(82,94)]))

# Riferimenti geografici letti negli estratti. Mai domicilio o sede verificata.
PLACES = {
    'S580':'Schinznach','S581':'Lausanne','S584':'Weinfelden','S585':'Solothurn',
    'S589':'Lausanne','S594':'Zürich','S601':'Bern','S606':'Schlieren',
    'S608':'Oerlikon','S609':'Sihlbrugg','S611':'Marly','S613':'Dreispitz',
    'S615':'Genève','S617':'Crissier','S630':'Thun','S634':'Zuchwil',
    'S636':'Bern','S637':'Zug','S639':'Aarau','S640':'Thun/Bern'
}

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))

def write(path, data):
    with path.open('w', encoding='utf8', newline='') as h:
        w = csv.DictWriter(h, fieldnames=list(data[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(data)

def read_inputs():
    manifest = rows(ROOT/'00-gestione-progetto/inventario-storico.csv')
    def read(name):
        item, = [m for m in manifest if m['percorso_dal_repo'].endswith('/'+name)]
        path = ROOT.parents[1] / item['percorso_dal_repo']
        if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError(f'Fonte cambiata, rifare la verifica di {name}')
        return rows(path)
    langs = {x['id']:x['lingua'] for x in read('lingua2.csv')}
    historical = [dict(x,id='S'+str(n),lingua=langs[str(n)],url='')
        for n,x in enumerate(read('voci-codificate.csv'),1) if x['canale']=='Trustpilot']
    astra = [x for x in read('replica.csv') if x['canale']=='Trustpilot']
    part = read('tp.csv')
    assert len(historical)==131 and len(astra)==len(part)==102
    assert all(all(x[k]==v for k,v in y.items()) for x,y in zip(astra,part))
    return historical+astra

def normalize(text):
    return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',text).casefold()))

def index(records):
    registry = {x['id']:x['url'] for x in rows(ROOT/'02-SVIZZERA/01-fonti/registro.csv')}
    for x in records:
        rid = x['id']
        source = PROFILES[x['fonte'].removeprefix('Trustpilot ').removesuffix(' pag.2')]
        if x['url']:
            assert urlsplit(x['url']).path == urlsplit(registry[source]).path
            date.fromisoformat(x['data'])
        prefix = re.match(r'^([1-5])★\s',x['testo'])
        loc = PLACES.get(rid,'')
        assert not loc or loc in x['testo']
        geo = 'solo_profilo'
        if loc:
            geo = 'localita_citata'
        elif rid=='T87':
            geo = 'paese_CH_esplicito'
        elif rid=='T66':
            geo = 'Milano_e_CHF_da_verificare'
        elif rid=='T73':
            geo = 'sterline_da_verificare'
        elif 'chf' in x['testo'].lower():
            geo = 'indizio_CHF'
        elif rid in {'T22','T68','T97','T99'}:
            geo = 'franchi_senza_iso'
        yield dict(id_storico=rid,fonte=source,serie='Astra' if rid.startswith('T') else 'storico',
            data_originale=x['data'],lingua=x['lingua'],stelle_csv=x['stelle'],
            stelle_prefisso=prefix[1] if prefix else '',geografia=geo,luogo_citato=loc,
            pagina_origine=x['url'],nuova_importazione='no')

def compare(records, idx):
    texts = [normalize(x['testo']) for x in records]
    grams = [set(zip(w,w[1:],w[2:],w[3:])) for w in (t.split() for t in texts)]
    for i,j in itertools.combinations(range(len(idx)),2):
        a,b = idx[i],idx[j]
        flags = []
        if a['fonte']==b['fonte']:
            if a['serie']!=b['serie'] and a['data_originale'][:7]==b['data_originale'][:7]:
                flags.append('stesso_mese_tra_serie')
            elif a['serie']==b['serie']=='Astra' and a['data_originale']==b['data_originale']:
                flags.append('stesso_giorno_Astra')
        t,u = texts[i],texts[j]
        if t==u:
            flags.append('uguali')
        elif min(len(t),len(u))>=27 and (t in u or u in t):
            flags.append('inclusione')
        n = len(grams[i] & grams[j])
        if n>=3 or (n and min(len(grams[i]),len(grams[j]))<5):
            flags.append('frammenti')
        if flags:
            yield dict(prima=a['id_storico'],seconda=b['id_storico'],segnale='|'.join(flags))

def main():
    os.umask(0o077)
    PRIVATE.mkdir(parents=True,exist_ok=True)
    records = read_inputs()
    idx = list(index(records))
    pairs = list(compare(records,idx))
    assert len(set(x['id_storico'] for x in idx))==len(idx)
    assert len(set(x['pagina_origine'] for x in idx if x['pagina_origine']))==16
    groups = defaultdict(list)
    for x in idx:
        groups[x['fonte'],x['serie']].append(x)
    summary = []
    for (source,series),g in sorted(groups.items()):
        s = Counter(x['stelle_csv'] for x in g)
        summary.append(dict(fonte=source,serie=series,righe=len(g),
            lingua_IT=sum(x['lingua']=='IT' for x in g),
            lingua_ND=sum(x['lingua']=='ND' for x in g),
            una_stella=s['1'],due_stelle=s['2'],tre_stelle=s['3'],stelle_assenti=s[''],
            prefisso_stelle=sum(bool(x['stelle_prefisso']) for x in g),
            localita_citata=sum(bool(x['luogo_citato']) for x in g),
            paese_CH_esplicito=sum(x['geografia']=='paese_CH_esplicito' for x in g)))
    write(PRIVATE/'indice-storico.csv',idx)
    write(PRIVATE/'controllo-coppie.csv',pairs)
    write(OUT/'01C4-copertura.csv',summary)
    for key in ['serie','lingua','geografia','stelle_csv','stelle_prefisso']:
        print(key,dict(Counter(x[key] for x in idx)))
    print('Segnali di sovrapposizione',dict(Counter(x['segnale'] for x in pairs)))

if __name__=='__main__':
    main()
