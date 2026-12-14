"""Verifica offline degli input storici disponibili. Nessuna copia di testi o dati dei lead."""
from pathlib import Path
import csv,hashlib,io,sys
ROOT=Path(__file__).resolve().parents[1]
A=ROOT.parent/'stress test 6.3 astra statiche ekkecars'
S=ROOT.parent/'2026-12-ricerca-pain-mercato'
out=io.StringIO()
w=csv.writer(out,lineterminator='\n')
w.writerow(['percorso_dal_repo','ruolo','righe','con_codice','escluse_per_duplicato','sha256'])
data={}
for folder,role,names in [
(S,'storico',['voci-codificate']),
(A,'replica',['replica']),
(A,'partizione di replica',['fo','fo2','tp','ti','ch','ev']),
(A,'metadati storico',['lingua1','lingua2'])]:
    for name in names:
        f=folder/'fonti'/(name+'.csv')
        raw=f.read_bytes()
        z=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
        data[name]=z
        w.writerow([f.relative_to(ROOT.parents[1]),role,len(z),
          sum(bool(r.get('codici')) for r in z) if 'codici' in z[0] else '',
          sum(bool(r.get('duplicato_di')) for r in z) if 'duplicato_di' in z[0] else '',
          hashlib.sha256(raw).hexdigest()])
old=data['voci-codificate']
new=data['replica']
net=old+[r for r in new if not r['duplicato_di']]
assert len(old)==len(data['lingua1'])+len(data['lingua2'])==674
assert sum(len(data[k]) for k in ('fo','fo2','tp','ti','ch','ev'))==len(new)==672
assert len(net)==1342 and sum(bool(r['codici']) for r in net)==831
dest=ROOT/'00-gestione-progetto/inventario-storico.csv'
if '--crea' in sys.argv:
    with dest.open('x',encoding='utf8') as f:
        f.write(out.getvalue())
if dest.read_text(encoding='utf8')!=out.getvalue():
    raise SystemExit('Storico cambiato. Controllare le revisioni prima di aggiornare la base.')
print('10 file verificati. 674 + 672 - 4 = 1342 righe storiche. Nessuna importazione.')
