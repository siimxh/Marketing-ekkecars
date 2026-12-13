"""Indice GitHub, PDF di lettura e verifica dei JPG. Eseguire dopo render.cjs."""
import csv, subprocess, hashlib, os
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
os.chdir(Path(__file__).resolve().parent.parent/'creative')
groups={'A':'La prima auto in Svizzera','B':'Chi ragiona in rate','C':'La famiglia che cambia auto','D':'Chi vuole decidere a fine leasing','E':'Chi ha già avuto problemi col garage','F':'Chi cerca oltre cantone o oltre confine','G':'Chi ha già una proposta o un modello in mente','H':'Chi deve prima sistemare la vecchia auto','I':'Chi sta valutando un’elettrica'}
rows=sorted(csv.DictReader(open('matrice.psv'),delimiter='|'),key=lambda x:x['id'])
formats=['Manifesto con foto o illustrazione','Confronto a due colonne','Promemoria da spuntare','Domanda e risposta','Dettaglio evidenziato']
ids=[r['id']+v for r in rows for v in 'abcde']
files=[Path('jpg')/(i+'.jpg') for i in ids]
assert len(ids)==len(set(ids))==170
assert set(files)==set(Path('jpg').glob('*.jpg'))
assert len(set(hashlib.sha256(f.read_bytes()).digest() for f in files))==len(ids)
assert set(r['id'] for r in csv.DictReader(open('verifica.csv')) if int(r['spazio_px'])>75 and float(r['fondo_cta'])<=1290)==set(ids)
assert all(x=='1080x1350' for x in subprocess.check_output(['identify','-format','%wx%h\n',*files],text=True).splitlines())
Path('provini').mkdir(exist_ok=True)
pdfmetrics.registerFont(TTFont('Liberation','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'))
pdf=canvas.Canvas('Astra.pdf',pagesize=(965,570))
pdf.setTitle('ekkecars · Astra 6.3 · 34 problemi di acquisto')
intro=['# 170 statiche per Meta','','Proposta personale · Svizzera · 13 dicembre 2026 · Spesa per fonti esterne 0 $.','','[Apri il PDF](Astra.pdf) · [Leggi la ricerca](../README.md) · [Apri le schede per i moduli](../report/04-avatar.md)','','Le lettere minuscole indicano il formato. Ogni anteprima sotto apre una tavola, mentre i cinque link portano ai singoli originali da 1080 × 1350. Le domande sono copy originale, non testimonianze.','',' | '.join(k+' = '+f for k,f in zip('abcde',formats)),'']
manifest=[['ID','Avatar','Problema','Codici','Formato','Titolo','CTA','Immagine']]
for group,name in groups.items():
 intro+=['## '+group+' · '+name,'']
 for r in [r for r in rows if r['id'][0]==group]:
  k=r['id']; title=k+' · '+r['problema']
  intro+=['### '+title,'',' · '.join('['+k+v+'](jpg/'+k+v+'.jpg)' for v in 'abcde')+'  ·  '+r['codici'],'','![Tavola '+k+'](provini/'+k+'.jpg)','']
  pdf.bookmarkPage(k);pdf.addOutlineEntry(title,k)
  pdf.setFillColorRGB(.045,.054,.08);pdf.rect(0,0,965,570,fill=1,stroke=0)
  pdf.setFont('Liberation',20);pdf.setFillColorRGB(.98,.47,.21);pdf.drawString(26,532,title)
  pdf.setFillColorRGB(1,1,1);pdf.setFont('Liberation',12);pdf.drawRightString(938,533,name)
  for j,v in enumerate('abcde'):
   code=k+v;fn='jpg/'+code+'.jpg';thumb='/tmp/astra-'+code+'.jpg'
   subprocess.run(['convert',fn,'-resize','472x590','-quality','85',thumb],check=True)
   x=27+j*183
   pdf.drawImage(thumb,x,253,width=173,height=216.25)
   pdf.setFillColorRGB(1,1,1);pdf.setFont('Liberation',13)
   pdf.drawString(x,482,code+'   '+['Manifesto','Confronto','Promemoria','Domanda','Dettaglio'][j])
   t=r[['manifesto','bivio','controllo','domanda','focus'][j]]
   manifest.append([code,name,r['problema'],r['codici'],formats[j],t,r['azione'],fn])
   pdf.setFont('Liberation',12)
   words=t.split();line='';y=227
   for w in words+['']:
    if pdf.stringWidth(line+' '+w,'Liberation',12)>168 or w=='':
     pdf.drawString(x,y,line);y-=15;line=''
    line=(line+' '+w).strip()
  pdf.setFillColorRGB(.94,.94,.96);pdf.setFont('Liberation',16);pdf.drawString(26,114,r['prova'])
  pdf.setFillColorRGB(.98,.47,.21);pdf.drawString(26,82,r['azione'])
  pdf.setFont('Liberation',11);pdf.setFillColorRGB(.8,.8,.82);pdf.drawString(26,30,'Proposta personale     /     ekkecars     /     Meta 4:5     /     '+r['codici'])
  pdf.drawRightString(938,30,str(pdf.getPageNumber())+' / '+str(len(rows)));pdf.showPage()
  subprocess.run(['montage',*['/tmp/astra-'+k+v+'.jpg' for v in 'abcde'],'-background','#f4f3ef','-tile','5x1','-geometry','300x375+3+3','-quality','85','provini/'+k+'.jpg'],check=True,stderr=subprocess.DEVNULL)
pdf.save()
Path('README.md').write_text('\n'.join(intro)+'\n')
with open('indice.csv','w',encoding='utf-8-sig',newline='') as h:csv.writer(h,lineterminator='\n').writerows(manifest)
print('OK',len(ids),'JPG e',len(rows),'tavole')
