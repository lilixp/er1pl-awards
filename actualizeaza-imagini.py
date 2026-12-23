# Creează imaginile WebP pentru diplomele din index.html.
# Rulare:  py actualizeaza-imagini.py            (doar imaginile lipsă)
#          py actualizeaza-imagini.py ID_DRIVE   (reface o diplomă schimbată)
# Are nevoie de Pillow:  py -m pip install pillow
import io, re, sys, time, urllib.request
from pathlib import Path
from PIL import Image

aici = Path(__file__).parent
ids = re.findall(r'\bid:"([\w-]+)"', (aici / "index.html").read_text(encoding="utf-8"))
mic, mare = aici / "img/mic", aici / "img/mare"
mic.mkdir(parents=True, exist_ok=True)
mare.mkdir(parents=True, exist_ok=True)

refacut = set(sys.argv[1:])
if refacut - set(ids):
    sys.exit("ID care nu este în index.html: " + ", ".join(refacut - set(ids)))

noi = esuate = 0
for i in ids:
    fm, fM = mic / f"{i}.webp", mare / f"{i}.webp"
    if fm.exists() and fM.exists() and i not in refacut:
        continue
    for incercare in range(3):
        try:
            url = f"https://drive.google.com/thumbnail?id={i}&sz=w1400"
            img = Image.open(io.BytesIO(urllib.request.urlopen(url, timeout=25).read())).convert("RGB")
            img.save(fM, quality=80)          # imaginea mare, din fereastră
            img.thumbnail((560, 560))
            img.save(fm, quality=78)          # miniatura din galerie
            noi += 1
            print("Gata:", i)
            break
        except Exception as e:
            eroare = e
            time.sleep(2)
    else:
        esuate += 1
        print("Eșuat:", i, eroare)

print(f"{len(ids)} diplome, {noi} imagini create, {esuate} eșuate.")
