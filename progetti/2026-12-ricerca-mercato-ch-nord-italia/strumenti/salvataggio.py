"""Copia verificata dei tre archivi in locale. Eseguire tra lotti, a importazioni ferme."""
import csv, hashlib, os, sqlite3
from contextlib import closing
from datetime import datetime,timezone
import archivio as ar

def copia(root):
    ar.stato(root)
    dest=root/'00-gestione-progetto/locale/copie'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
    dest.mkdir(parents=True)
    with closing(sqlite3.connect(ar.db(root,'CH'))) as lock:
        lock.execute('BEGIN IMMEDIATE')
        for area in ar.AREE:
            path=dest/area
            path.mkdir()
            (path/'registro.csv').write_bytes(ar.registro(root,area).read_bytes())
            with closing(sqlite3.connect(ar.db(root,area))) as src, closing(sqlite3.connect(path/'archivio.sqlite')) as out:
                src.backup(out)
                ar.check(out.execute('PRAGMA integrity_check').fetchall()==[('ok',)],'Copia non valida')
                for t in ('fonti','lotti','voci','importi','codifiche'):
                    cur=out.execute('SELECT * FROM '+t)
                    with (path/(t+'.csv')).open('w',encoding='utf8',newline='') as h:
                        w=csv.writer(h)
                        w.writerow([d[0] for d in cur.description])
                        w.writerows(cur)
    with (dest/'SHA256SUMS').open('w') as h:
        for f in sorted(dest.glob('*/*')):
            h.write(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(dest))+'\n')
    return dest

if __name__=='__main__':
    os.umask(0o077)
    print(copia(ar.ROOT))
