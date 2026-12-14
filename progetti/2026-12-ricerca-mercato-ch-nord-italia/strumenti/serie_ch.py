"""Rigenera le serie con python3 strumenti/serie_ch.py DIR_XLS DIR_OUTPUT (xlrd 2)."""
import csv
from pathlib import Path
import hashlib
import sys
import xlrd

def scrivi(folder, filename, header, rows):
    with (folder / filename).open("w", encoding="utf-8", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)

def serie(src, dest):
    libri = {}
    manifest = Path(__file__).resolve().parents[1] / "02-SVIZZERA/03-statistiche/fonti-04.csv"
    with manifest.open() as f:
        for record in csv.DictReader(f):
            name = record["file"]
            if name.endswith(".xls"):
                data = (src / name).read_bytes()
                if hashlib.sha256(data).hexdigest() != record["sha256"]:
                    raise ValueError(f"{name} versione cambiata, ricontrollare colonne e definizioni")
                libri[name[-7:-4]] = xlrd.open_workbook(file_contents=data)
    c = libri["01C"].sheet_by_index(0)
    parco = libri["04C"].sheet_by_index(0)
    assert c.cell_value(4,2) == parco.cell_value(10,1) == "Automobili"
    assert parco.cell_value(4,3) == "Svizzera" and parco.cell_value(4,11) == "Ticino"
    rows, stock = [], []
    for year in range(2018,2026):
        s = libri["03K"].sheet_by_name(str(year))
        assert s.cell_value(4,2).strip() == "Automobili"
        names = [s.cell_value(i,0).strip() for i in range(8,36)]
        counts = [s.cell_value(i,2) for i in range(8,36)]
        assert len(set(names)) == 28 and names[0] == "Svizzera" and names[-1] == "Sconosciuto"
        assert all(isinstance(x,float) and x >= 0 and x.is_integer() for x in counts)
        assert sum(counts[1:]) == counts[0]
        for name, value in zip(names,counts):
            rows.append([year,name,int(value)])
        for area,base,offset in [("Svizzera",9,3),("Ticino",46,11)]:
            i = base + year - 1990
            j = offset + year - 2018
            assert int(c.cell_value(i,0)) == int(parco.cell_value(7,j)) == year
            assert c.cell_value(i,2) == counts[names.index(area)]
            stock.append([year,area,int(parco.cell_value(10,j)),round(parco.cell_value(50,j),3)])
    dest.mkdir(parents=True,exist_ok=True)
    scrivi(dest,"nuove-automobili-04.csv","anno territorio nuove_automobili",rows)
    scrivi(dest,"parco-04.csv","anno territorio automobili_in_parco automobili_per_1000_abitanti",stock)

if __name__ == "__main__":
    serie(*map(Path,sys.argv[1:]))
