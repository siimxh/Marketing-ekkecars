import json,re,csv,collections,sys
R='./raw/'
G={0:"P1",1:"P1 P17",2:"P1",3:"P7 P8",4:"P1",5:"P1 P17 P5",6:"P5",7:"P1 P5",8:"P3",9:"P2",10:"P1",12:"P2",13:"P2",14:"P5 P17",15:"P1",16:"P4",17:"P6",18:"P1 P4",19:"P5",20:"P4 P3",21:"P1 P3",22:"P6",23:"P17 P2",24:"P1",25:"P1",26:"P1",27:"P5",28:"P2",29:"P17",30:"P6",31:"P4",32:"P3",33:"P3 P1",34:"P3",35:"P6",36:"P6",37:"P6",38:"P5",39:"P9",40:"P3",41:"P3 P6",42:"P6",43:"P1",44:"P1",45:"P1",46:"P1",47:"P1 P3",48:"P1",49:"P1",50:"P1",51:"P1",52:"P2",53:"P1",54:"P1",55:"P1",56:"P1",57:"P1",58:"P1",59:"P1",60:"P5 P3",61:"P1",62:"P3",63:"P8",64:"P1 P3",65:"P5",66:"P1",67:"P1",68:"P1 P3",69:"P2",70:"P1",71:"P2",72:"P2",73:"P1",74:"P1 P3",75:"P2 P1",76:"P3",77:"P1",78:"P1",79:"P6",80:"P5",81:"P9",82:"P1",83:"P9",84:"P1",85:"P2",86:"P1",87:"P1",88:"P1",89:"P3",90:"P3",91:"P1",92:"P2",93:"P3",94:"P3",95:"P4",96:"P1 P2",97:"P5",98:"P1",99:"P1",100:"P1",101:"P2",102:"P4 P7",103:"P3",104:"P4",105:"P2 P1",106:"P4 P7",107:"P3",108:"P2",109:"P3",111:"P5 P3",112:"P2",113:"P10 P5",114:"P6",115:"P2",116:"P3",117:"P8",118:"P3",119:"P6 P1",120:"P1",121:"P1",122:"P3",123:"P3",124:"P1",125:"P1",126:"P2 P1",128:"P3",129:"P2",130:"P2",131:"P2",132:"P3",133:"P3 P2",134:"P1",135:"P1",136:"P6",137:"P2"}
A={0:"P12 P2",2:"P9",3:"P12",4:"P15 P8",6:"P11",7:"P13",8:"P12 P15",9:"P2 P8",10:"P15",11:"P2",14:"P12",15:"P12",17:"P12",23:"P8",29:"P9",30:"P9",31:"P9",32:"P9",33:"P9",39:"P11",40:"P11",43:"P11",44:"P2",45:"P15 P2",46:"P2",47:"P12",48:"P12",49:"P13",54:"P4",57:"P6",60:"P8",61:"P14",62:"P8",67:"P14",68:"P13",70:"P14",71:"P7",72:"P6",73:"P6",78:"P10",81:"P16",84:"P13",107:"P10"}
T={0:"P12",1:"P8",2:"P10",4:"P10",7:"P11",16:"P11",17:"P11",18:"P11",19:"P10",20:"P10",21:"P10",29:"P13"}
C={5:"P11",6:"P12",7:"P13 P12",8:"P10",10:"P12",11:"P11",14:"P12",17:"P12",18:"P12",19:"P10 P11",24:"P11 P13",28:"P12",30:"P11 P10",35:"P10",36:"P10 P8",41:"P11",45:"P11",47:"P10",48:"P13 P16",52:"P10 P7",53:"P10",54:"P10",55:"P10",59:"P9",62:"P10",65:"P10",67:"P10",68:"P10",69:"P10",70:"P10 P16",71:"P10 P7"}
# load
g=[x for x in json.load(open(R+'google_low.json')) if (x['date'] or '')>='2020']
a=json.load(open(R+'reddit_askswitzerland.json'))['items']
def red(s):
    s=re.sub(r'\b(Herr|Frau|Mr\.?|Mrs\.?|Monsieur|Madame)\s+[A-ZÄÖÜ][\w-]+(\s+[A-ZÄÖÜ][\w-]+)?','[nome]',s)
    s=re.sub(r'u/\S+|/user/\S+','[utente]',s)
    for n in ['Betim Maliqi','Sandro Frick','Schaub']: s=s.replace(n,'[nome]')
    return ' '.join(s.replace('<br>',' ').split())
rows=[]
for i,x in enumerate(g):
    rows.append(dict(canale='Google',fonte=x['place'],data=x['date'][:10],stelle=x['stars'],codici=G.get(i,''),testo=red(x['text'])[:400]))
for i,x in enumerate(a):
    rows.append(dict(canale='Reddit',fonte='r/askswitzerland',data=(x.get('createdAt') or x.get('commentCreatedAt') or '')[:10],stelle='',codici=A.get(i,''),testo=red((x.get('title','')+' '+(x.get('body') or '')))[:400]))
json.dump(rows,open('./work/rows_ga.json','w'),ensure_ascii=False)
print(len(g),len(a))
# add Ticino + combined (codes only; texts read in chat, dataset ids kept)
for i in range(33): rows.append(dict(canale='Reddit',fonte='r/Ticino',data='',stelle='',codici=T.get(i,''),testo='(dataset HPegXJjxHl0kBPbb5, voce %d)'%i))
subs={}
for i in range(5,77): rows.append(dict(canale='Reddit',fonte='r/Switzerland + r/SwissPersonalFinance',data='',stelle='',codici=C.get(i,''),testo='(dataset qfZXrjouU5gEKC6ZU, voce %d)'%i))
names={'P1':'Assistenza/officina dopo l\'acquisto fatta male','P2':'Costi di officina gonfiati o lavori non richiesti','P3':'Non ti rispondono (telefono, email, richiami)','P4':'Promesse e condizioni cambiate dopo','P5':'Prima della firma ti coccolano, dopo non esisti','P6':'In vendita nessuno ti segue / venditore incompetente','P7':'Permuta o riacquisto valutati al ribasso','P8':'In Svizzera costa troppo rispetto all\'estero','P9':'Costi nascosti e fee inventate','P10':'Trappole del contratto di leasing','P11':'Auto sopra le proprie possibilità / leasing come status','P12':'Non so quanto mi costa davvero un\'auto','P13':'Nuovo o usato? Mercato confuso, non trovo l\'affare','P14':'Vendere la propria auto è un incubo','P15':'Expat: mi sento vulnerabile, non so come funziona','P16':'Paura della svalutazione (elettrico, tecnologia)','P17':'Garanzia e kulanz: devi lottare'}
rel=[r for r in rows if r['codici']]
tot=len(rel); allv=len(rows)
cnt=collections.Counter(); bych=collections.defaultdict(collections.Counter)
for r in rel:
    for c in set(r['codici'].split()):
        cnt[c]+=1; bych[c][r['canale']]+=1
nG=sum(1 for r in rel if r['canale']=='Google'); nR=tot-nG
print('voci lette',allv,'rilevanti',tot,'google',nG,'reddit',nR)
out=['| # | Pain | Voci | %% sul totale rilevante | Google (%d) | Reddit (%d) |'%(nG,nR),'|-|-|-:|-:|-:|-:|']
for c,n in cnt.most_common():
    out.append(f"| {c} | {names[c]} | {n} | {100*n/tot:.0f}% | {bych[c]['Google']} ({100*bych[c]['Google']/nG:.0f}%) | {bych[c]['Reddit']} ({100*bych[c]['Reddit']/nR:.0f}%) |")
open('./work/freq.md','w').write('\n'.join(out))
print('\n'.join(out))
# language for google
gl=collections.Counter()
for x in json.load(open(R+'google_low.json')):
    pass
with open('./work/voci-codificate.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['canale','fonte','data','stelle','codici','testo']); w.writeheader(); w.writerows(rows)
