"""Archivio locale 01A. Nessuna richiesta HTTP. Python 3.11+."""
import argparse, csv, hashlib, json, os, re, sqlite3, unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from contextlib import closing

ROOT = Path(__file__).resolve().parents[1]
AREE = {'CH':'02-SVIZZERA', 'NI':'03-NORD-ITALIA', 'TF':'04-FRONTALIERI-E-TRANSFRONTALIERI'}
TIPI = set('budget annuncio listino offerta pagato rata anticipo residuo saldo permuta conguaglio officina assicurazione costo_totale altro'.split())
SCHEMA = Path(__file__).with_name('schema.sql').read_text(encoding='utf8')
CAMPI = 'url discussione episodio pubblicazione lingua regione localita prova_area residenza mercato_acquisto natura stelle testo traduzione marca modello anno motore condizione km formula permuta riferimento_storico nota'.split()
COLONNE = 'id canale url territorio stato verifica limite'.split()

def check(ok, messaggio):
    if not ok:
        raise ValueError(messaggio)

def digest(val):
    return hashlib.sha256(json.dumps(val,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def db(root, area):
    return root/AREE[area]/'02-archivio-testimonianze/locale/archivio.sqlite'

def registro(root, area):
    return root/AREE[area]/'01-fonti/registro.csv'

def init(root):
    for area in AREE:
        path = db(root,area)
        path.parent.mkdir(parents=True,exist_ok=True)
        reg = registro(root,area)
        reg.parent.mkdir(parents=True,exist_ok=True)
        if not reg.exists():
            reg.write_text(','.join(COLONNE)+'\n',encoding='utf8')
        with closing(sqlite3.connect(path)) as c:
            c.executescript(SCHEMA)

def url(val):
    u=urlsplit(val)
    check(u.scheme in ('http','https') and u.hostname and not u.username and not u.password,'URL non pubblico o non valido')

def ident(area, value):
    check(re.fullmatch(area+r'-[A-Za-z0-9_-]+',value),'ID di area errata o non valido')

def fonti(root,area):
    with registro(root,area).open(encoding='utf-8-sig',newline='') as h:
        rows=csv.DictReader(h)
        check(rows.fieldnames==COLONNE,'Intestazione registro errata')
        found=set()
        for row in rows:
            ident(area,row['id'])
            url(row['url'])
            check(row['id'] not in found and None not in row and all(row[k] for k in COLONNE[:5]),'Fonte incompleta o ID duplicato')
            if row['verifica']:
                date.fromisoformat(row['verifica'])
            found.add(row['id'])
            yield row

def sync(c,root,area):
    for row in fonti(root,area):
        old=c.execute('SELECT url FROM fonti WHERE id=?',(row['id'],)).fetchone()
        check(not old or old[0]==row['url'],'Fonte spostata, usare nuovo ID')
        c.execute('''INSERT INTO fonti(id,canale,url,territorio,stato,verifica,limite)
          VALUES(:id,:canale,:url,:territorio,:stato,:verifica,:limite)
          ON CONFLICT(id) DO UPDATE SET stato=excluded.stato,verifica=excluded.verifica,
          limite=excluded.limite,territorio=excluded.territorio,canale=excluded.canale''',row)

def salva(c,area,lotto,v):
    check(set(v)<=set(CAMPI+['origine','importi']),'Campo non ammesso')
    check(all(isinstance(v[k],str) and v[k].strip() for k in ('origine','testo','lingua','prova_area','natura','url')),'Voce incompleta')
    url(v['url'])
    check(v['natura'] in ('estratto','testo','sintesi','citazione_media'),'Natura non valida')
    check(not re.search(r'@\w|\+\d[\d ()-]{8,}',v['testo']),'Controllare anonimizzazione')
    if v.get('pubblicazione'):
        date.fromisoformat(v['pubblicazione'])
    # ID nativo con dominio. Non dipende dalla pagina di raccolta, lingua o lotto.
    key=digest(v['origine'].strip())
    impronta=digest(' '.join(unicodedata.normalize('NFKC',v['testo']).casefold().split()))
    uid=area+'-'+key[:24]
    simile=None
    for alias in ['main']+[a for a in AREE if a!=area]:
        old=c.execute(f'SELECT impronta FROM {alias}.voci WHERE chiave=?',(key,)).fetchone()
        if old:
            check(alias=='main','Origine già presente in altro mercato')
            check(old[0]==impronta,'Testo cambiato, verificare la versione')
            return 0,0
        row=c.execute(f'SELECT id FROM {alias}.voci WHERE impronta=? LIMIT 1',(impronta,)).fetchone()
        if row and simile is None:
            simile=row[0]
    fields=CAMPI+['id','lotto','chiave','impronta','possibile_duplicato']
    c.execute('INSERT INTO voci('+','.join(fields)+') VALUES('+','.join('?'*len(fields))+')',
              [v.get(k) for k in CAMPI]+[uid,lotto,key,impronta,simile])
    for n,item in enumerate(v.get('importi',[])):
        check(set(item)<=set('tipo originale valuta minimo_centesimi massimo_centesimi perimetro'.split()),'Campo monetario ignoto')
        check(item['tipo'] in TIPI and item['originale'],'Importo senza contesto')
        for k in ('minimo_centesimi','massimo_centesimi'):
            check(item.get(k) is None or type(item[k]) is int,'Usare centesimi interi')
        c.execute('INSERT INTO importi VALUES(?,?,?,?,?,?,?,?)',(uid,n,item['tipo'],item['originale'],item['valuta'],item.get('minimo_centesimi'),item.get('massimo_centesimi'),item.get('perimetro')))
    return 1,int(bool(simile))

def importa(root, area, d):
    check(set(d)==set('area fonte id data metodo da prossimo anonimizzato voci'.split()),'Schema lotto errato')
    check(d['area']==area and d['anonimizzato'] is True,'Area errata o revisione privacy mancante')
    check(d['metodo'] in ('esplorativo','mirato','controprova','storico'),'Metodo ignoto')
    date.fromisoformat(d['data'])
    ident(area,d['id'])
    ident(area,d['fonte'])
    check(isinstance(d['voci'],list) and d['da']!=d['prossimo'] and d['prossimo'],'Cursore non avanzato')
    with closing(sqlite3.connect(db(root,area))) as c, c:
        c.execute('PRAGMA foreign_keys=ON')
        for a in AREE:
            if a!=area:
                c.execute(f'ATTACH DATABASE ? AS {a}',(str(db(root,a)),))
        c.execute('BEGIN IMMEDIATE')
        sync(c,root,area)
        old=c.execute('SELECT sha256 FROM lotti WHERE id=?',(d['id'],)).fetchone()
        if old:
            check(old[0]==digest(d),'Lotto modificato, importazione annullata')
            return 'già salvato'
        check(c.execute('SELECT cursore FROM fonti WHERE id=?',(d['fonte'],)).fetchone()==(d['da'],),'Fonte assente o cursore superato')
        n=len(d['voci'])
        c.execute('INSERT INTO lotti VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                  (d['id'],d['fonte'],d['data'],d['metodo'],d['da'],d['prossimo'],digest(d),n,0,n,0))
        nuove=dubbi=0
        for v in d['voci']:
            a,b=salva(c,area,d['id'],v)
            nuove+=a
            dubbi+=b
        c.execute('UPDATE lotti SET nuove=?, ripetute=?, da_verificare=? WHERE id=?',(nuove,n-nuove,dubbi,d['id']))
        c.execute('UPDATE fonti SET cursore=? WHERE id=?',(d['prossimo'],d['fonte']))
        return dict(nuove=nuove,ripetute=n-nuove,da_verificare=dubbi)

def stato(root):
    for a in AREE:
        with closing(sqlite3.connect(db(root,a))) as c:
            check(c.execute('PRAGMA integrity_check').fetchall()==[('ok',)] and not c.execute('PRAGMA foreign_key_check').fetchall(),'Integrità database')
            n=c.execute('SELECT count(*) FROM voci').fetchone()[0]
            check(n==c.execute('SELECT coalesce(sum(nuove),0) FROM lotti').fetchone()[0],'Conteggi divergenti')
            print(a, 'fonti registrate',len(list(fonti(root,a))), 'voci',n, 'lotti',c.execute('SELECT count(*) FROM lotti').fetchone()[0])
            for row in c.execute('SELECT id,cursore FROM fonti WHERE cursore!="" ORDER BY id'):
                print(*row)

if __name__=='__main__':
    os.umask(0o077)
    p=argparse.ArgumentParser()
    subs=p.add_subparsers(dest='cmd',required=True)
    for cmd in ('init','stato','sincronizza'):
        subs.add_parser(cmd)
    add=subs.add_parser('importa')
    add.add_argument('area',choices=AREE)
    add.add_argument('file',type=Path)
    opt=p.parse_args()
    if opt.cmd=='init':
        init(ROOT)
    elif opt.cmd=='importa':
        print(importa(ROOT,opt.area,json.loads(opt.file.read_text(encoding='utf8'))))
    elif opt.cmd=='sincronizza':
        for a in AREE:
            with closing(sqlite3.connect(db(ROOT,a))) as c,c:
                sync(c,ROOT,a)
    stato(ROOT)
