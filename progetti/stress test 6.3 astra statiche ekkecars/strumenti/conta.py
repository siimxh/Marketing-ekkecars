"""Ricostruisce i conteggi dai codici assegnati in lettura. Non attribuisce codici in base alle parole."""
import csv,os,re
from pathlib import Path
from collections import Counter
os.chdir(Path(__file__).resolve().parent.parent)
def leggi(f):
 with open(f,encoding='utf-8-sig',newline='') as h:return list(csv.DictReader(h))
def scrivi(f,righe):
 with open(f,'w',encoding='utf8',newline='') as h:
  w=csv.writer(h,lineterminator='\n');w.writerows(righe)
fondi={'F':'fo','G':'fo2','T':'tp','L':'ti','C':'ch','V':'ev'}
storico=leggi('../2026-12-ricerca-pain-mercato/fonti/voci-codificate.csv')
lingue={int(x['id']):x['lingua'] for n in (1,2) for x in leggi('fonti/lingua%d.csv'%n)}
assert len(storico)==len(lingue)==674
esclusi={'C5':'G193','C39':'G145','C40':'G149','C41':'G150'}
def setcod(r):return set(r['codici'].split())
new=[]; old=[]; prove=[]; index=[]
for i,x in enumerate(storico,1):
 x.update(lingua=lingue[i],id='S'+str(i),fase='pilota' if i<=351 else 'fase2')
 old.append(x)
 if i not in (20,84,411) and not 247<=i<=351:prove.append(x)
for k,n in fondi.items():
 for i,x in enumerate(leggi('fonti/'+n+'.csv'),1):
  x.update(id=k+str(i),fase=n)
  assert '2020-01-01'<=x['data']<='2026-12-13',x['id']
  if x['id'] not in esclusi:new.append(x)
  index.append([x['id'],*map(x.get,'canale fonte data stelle codici testo lingua url'.split()),esclusi.get(x['id'],'')])
scrivi('fonti/replica.csv',[['id','canale','fonte','data','stelle','codici','testo','lingua','url','duplicato_di']]+index)
labels='''Dopo l’acquisto il garage mi ha deluso
Lavori non richiesti o conto del garage troppo alto
Non rispondono mai
Le condizioni sono cambiate
Prima della firma mi cercavano loro
Non mi seguono nemmeno mentre scelgo
La mia vale così poco?
Fuori dalla Svizzera costa meno?
Da dove saltano fuori questi extra?
Cosa firmo con il leasing o l’abbonamento?
Posso permettermela?
Quanto mi costa davvero tenerla?
Quale auto o motore mi conviene davvero?
Vendere la mia è un lavoro
Sono appena arrivato e non so come funziona
Quanto perderà di valore?
Faccio fatica a far valere la garanzia
Quanto mi addebitano alla riconsegna?
Non capisco il premio o la copertura
Perché mi hanno rifiutato il leasing?
L’usato non è come me lo descrivono
Hanno ritirato il finanziamento dopo la firma
L’auto dell’annuncio non c’è
Dell’importata posso fidarmi?
Con i bambini ci sta tutto?
Ho dovuto scegliere in fretta
Come la ricarico dove parcheggio?
Ho promesso la vecchia e la nuova tarda
E se non passa il collaudo?
Quanta vita resta nella batteria?
Come verifico l’usato prima di pagare?'''.splitlines()
def utili(xs):return [r for r in xs if setcod(r)]
def quanti(rows,p):return sum(p in setcod(r) for r in rows)
def sez(xs,key,v):return [r for r in xs if r[key]==v]
def pct(k,n):return ('%.1f%%'%(100*k/n)).replace('.',',') if n else '—'
tot=old+new
gruppi={'Pilota':old[:351],'Fase 2':old[351:],'Storico':old,'Verifica storica':prove,'Nuove':new,'Insieme':tot,'Sensibilità':prove+new}
for key in ('canale','lingua'):
 for v in sorted(set(r[key] for r in tot)):
  gruppi['Tot '+v]=sez(tot,key,v)
  gruppi['Nuove '+v]=sez(new,key,v)
for k in fondi.values():gruppi[k]=sez(new,'fase',k)
for y in range(2020,2027):gruppi[str(y)]=[r for r in new if r['data'].startswith(str(y))]
codes={f'P{i}':v for i,v in enumerate(labels,1)}
assert not set.union(*(setcod(r) for r in tot))-codes.keys()
def rank(xs):return sorted(codes,key=lambda p:-quanti(xs,p))
cols=['Codice','Problema']
for g in gruppi:cols += [g+' n',g+' %']
table=[cols,['N','Voci con codice']+sum(([len(utili(g)),''] for g in gruppi.values()),[])]
for p in rank(tot):
 line=[p,codes[p]]
 for g,xs in gruppi.items():
  n=quanti(xs,p);line +=[n,pct(n,len(utili(xs)))]
 table.append(line)
scrivi('report/classifica.csv',table)
scrivi('report/campione.csv',[['Gruppo','Righe','Con codice','Percentuale nel lotto']]+[[g,len(xs),len(utili(xs)),pct(len(utili(xs)),len(xs))] for g,xs in gruppi.items()])
out=['# Classifica · Svizzera · 13 dicembre 2026','','**Proposta personale · spesa esterna 0 $. Campione intenzionale.** Queste frequenze descrivono i testi selezionati. Le recensioni negative amplificano i disservizi. Chi interviene sui forum può essere più giovane o appena arrivato. Lo stesso autore o episodio può tornare. I risultati non stimano la prevalenza nazionale, il tasso di conversione o la quota di persone con budget oltre 30’000 franchi. Le percentuali usano le voci codificate di ciascuna colonna. Più codici per voce, quindi la somma può superare il 100%.','','## Come si passa dai file ai numeri','',f'Archivio di partenza {len(old)} righe, {len(utili(old))} con codice. Nuovi lotti {len(index)} righe, {len(new)} dopo il controllo incrociato, {len(utili(new))} pertinenti. Insieme {len(tot)} righe e {len(utili(tot))} con codice. Sensibilità {len(utili(prove+new))} pertinenti. Intervallo delle nuove letture dal {min(r["data"] for r in new)} al {max(r["data"] for r in new)}. Le finestre dei due studi e le strategie di ricerca cambiano. Le differenze non misurano una tendenza nel tempo.','','I codici P25–P31 sono stati introdotti nel nuovo giro. Lo zero storico indica che il codice non era disponibile. Gli ID sono ordinali CSV senza intestazione. S storico, F forum iniziali, G approfondimento, T recensioni, L local.ch, C controprova, V usato. Il file [replica.csv](../fonti/replica.csv) conserva tutte le nuove righe con i riferimenti. Il file storico resta [nel progetto originale](../../2026-12-ricerca-pain-mercato/fonti/voci-codificate.csv).','','Per evitare doppi conteggi su Asphalte.ch si conservano G193, G145, G149 e G150, escludendo C5, C39, C40 e C41. Per i primi tre coincidono testo, giorno e discussione. Per C41 le due frasi si leggono nel medesimo [post](https://www.asphalte.ch/forum/viewtopic.php?p=496698#p496698). L6, probabile duplicato di L8, era già lasciato senza codice. Restano possibili ripubblicazioni. Il totale storico è mantenuto per riconciliazione. Nella sensibilità tolgo i 105 rimandi senza estratti S247–351, il duplicato S20 di S15, la lingua fuori perimetro S84 e la moto S411. Non ricodifico in automatico. Restano riassunti e testi troncati, quindi la sensibilità non equivale a verifica sugli originali.','','## Frequenze','']
def mdtab(gs,order):
 out.extend(['|Codice|Problema|'+'|'.join(g+' ('+str(len(utili(gruppi[g])))+')' for g in gs)+'|','|---|---|'+'---:|'*len(gs)])
 for p in rank(order):
  out.append('|'+p+'|'+codes[p]+'|'+'|'.join(str(quanti(gruppi[g],p))+' · '+pct(quanti(gruppi[g],p),len(utili(gruppi[g]))) for g in gs)+'|')
mdtab(list(gruppi)[:6]+['Sensibilità'],tot)
out.extend(['','## Canali delle nuove voci',''])
mdtab(['Nuove '+x for x in sorted(set(r['canale'] for r in new))],new)
out+=['','## Lettura per lingua','','La lingua è quella del frammento, non il domicilio. ND segnala una lingua non ricostruibile. I file [classifica](classifica.csv) e [campione](campione.csv) separano lingue, fasi, anni delle nuove voci, canali e lotti. Gli agenti hanno letto e codificato gli estratti per significato, senza classificazione automatica per parole chiave. Nessuna validazione umana indipendente.','']
mdtab(['Nuove '+x for x in ('IT','DE','FR','EN')],new)
Path('report/02-classifica.md').write_text('\n'.join(out)+'\n')
print('\n'.join(out[6:24]))
