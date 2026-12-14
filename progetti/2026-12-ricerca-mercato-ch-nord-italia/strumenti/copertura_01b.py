"""Verifica e riepiloga offline il censimento 01B. Mai leggere le testimonianze."""
from collections import Counter
import csv
from urllib.parse import urlsplit
from archivio import ROOT, AREE, registro, fonti

STATI = ['accessibile','parziale','bloccata','esclusa']
TERRITORI = {
    'CH':'AG AI AR BE BL BS FR GE GL GR JU LU NE NW OW SG SH SO SZ TG TI UR VD VS ZG ZH'.split(),
    'NI':'LOM PIE VEN EMR TAA FVG LIG VDA'.split(),
    'TF':['CH-IT'],
}
def conta(rows):
    stati=Counter(r['esito'] for r in rows)
    host={urlsplit(r['url']).hostname for r in rows if r['esito']=='accessibile'}
    return [len(rows),*(stati[s] for s in STATI),len(host)]

def salva(file,righe):
    with file.open('w',encoding='utf8',newline='') as h:
        csv.writer(h,lineterminator='\n').writerows(righe)

def riepilogo():
    urls=set()
    ids=set()
    totale=[]
    for a in AREE:
        cartella=registro(ROOT,a).parent
        with (cartella/'controlli-01B.csv').open(encoding='utf8',newline='') as h:
            rows=list(csv.DictReader(h))
        reg={r['id']:r for r in fonti(ROOT,a)}
        for r in rows:
            key=r['id']
            assert key not in ids and r['url'] not in urls and r['esito'] in STATI
            ids.add(key)
            urls.add(r['url'])
            if r['esito']=='esclusa':
                assert key not in reg
            else:
                assert reg[key]['url']==r['url']
                assert reg[key]['canale']==r['canale']
                assert reg[key]['territorio']==r['territorio_obiettivo']
            if r['esito']=='accessibile':
                assert r['http']=='200' and r['titolo_indice']
        tab=[['ambito','gruppo','url',*STATI,'host_con_accesso','id_ingressi_accessibili']]
        for campo,nomi in [('canale',sorted({r['canale'] for r in rows})),('territorio_obiettivo',TERRITORI[a])]:
            for nome in nomi:
                z=[r for r in rows if r[campo]==nome]
                assert z
                tab.append([campo,nome,*conta(z),' '.join(r['id'] for r in z if r['esito']=='accessibile')])
        salva(cartella/'copertura-01B.csv',tab)
        print(a,conta(rows),len(reg),'nel registro')
        totale.extend(rows)
    print('Totale URL, accessibili, parziali, bloccate, escluse, host con accesso',conta(totale))
    print('Host esaminati',len({urlsplit(r['url']).hostname for r in totale}))

if __name__=='__main__':
    riepilogo()
