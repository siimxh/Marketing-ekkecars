import sqlite3, tempfile, unittest
from contextlib import closing
from pathlib import Path
import archivio as ar

class Archivio(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        ar.init(self.root)
        for a in ar.AREE:
            with ar.registro(self.root,a).open('a') as h:
                h.write(f'{a}-F1,forum,https://example.org/{a},test,pilota,,\n')
        self.voce=dict(origine='example.org:1',testo='Test sintetico',url='https://example.org/1',
                       lingua='IT',natura='estratto',prova_area='sintetica',
                       importi=[dict(tipo='rata',originale='200 CHF',valuta='CHF',minimo_centesimi=20000,massimo_centesimi=20000)])
        self.lotto=dict(area='CH',fonte='CH-F1',id='CH-L1',data='2026-12-14',metodo='esplorativo',
                        da='',prossimo='2',anonimizzato=True,voci=[self.voce])

    def add(self,**kw):
        d=self.lotto|kw
        return ar.importa(self.root,d['area'],d)

    def test_ripresa(self):
        self.assertEqual(self.add()['nuove'],1)
        ar.init(self.root)
        self.assertEqual(self.add(),'già salvato')
        with self.assertRaises(ValueError):
            self.add(prossimo='9')
        with self.assertRaises(ValueError):
            self.add(id='CH-L2')
        self.assertEqual(self.add(id='CH-L2',da='2',prossimo='fine')['ripetute'],1)
        with closing(sqlite3.connect(ar.db(self.root,'CH'))) as c:
            self.assertEqual(c.execute('SELECT tipo,minimo_centesimi FROM importi').fetchall(),[('rata',20000)])
            self.assertEqual(c.execute('SELECT count(*) FROM codifiche').fetchone()[0],0)

    def test_interruzione(self):
        with self.assertRaises(ValueError):
            self.add(voci=[self.voce,self.voce|dict(origine='example.org:2',natura='altro')])
        self.assertEqual(self.add()['nuove'],1)

    def test_confini(self):
        self.add()
        for a in ['NI','TF']:
            with self.assertRaisesRegex(ValueError,'altro mercato'):
                self.add(area=a,id=a+'-L1',fonte=a+'-F1')
        r=self.add(area='NI',id='NI-L1',fonte='NI-F1',voci=[self.voce|dict(origine='example.org:2')])
        self.assertEqual(r,dict(nuove=1,ripetute=0,da_verificare=1))

    def test_cambio_testo(self):
        self.add()
        with self.assertRaisesRegex(ValueError,'Testo cambiato'):
            self.add(id='CH-L2',da='2',prossimo='3',voci=[self.voce|dict(testo='Altra frase')])

    def test_privacy(self):
        with self.assertRaises(ValueError):
            self.add(anonimizzato=False)
        for extras in [dict(testo='@esempio'),dict(email='vietato'),dict(testo='')]:
            with self.assertRaises(ValueError):
                self.add(voci=[self.voce|extras])

    def test_copia_e_ripresa(self):
        import salvataggio, shutil, contextlib, io
        self.add()
        with contextlib.redirect_stdout(io.StringIO()):
            path=salvataggio.copia(self.root)
        self.root=self.root/'ripristino'
        ar.init(self.root)
        for area in ar.AREE:
            shutil.copyfile(path/area/'registro.csv',ar.registro(self.root,area))
            shutil.copyfile(path/area/'archivio.sqlite',ar.db(self.root,area))
        self.assertEqual(self.add(),'già salvato')
        self.assertEqual(self.add(id='CH-L2',da='2',prossimo='fine')['ripetute'],1)

    def test_valuta(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.add(voci=[self.voce|dict(importi=[dict(tipo='rata',valuta='?',originale='200')])])

if __name__=='__main__':
    unittest.main()
