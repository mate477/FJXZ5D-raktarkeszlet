from dataclasses import dataclass
import csv
import random


NEVEK = [
    "Csavar", "Kalapács", "Csőkulcs", "Fúrógép",
    "Festék", "Szög", "Fogó", "Dübel"
]

KATEGORIAK = [
    "Szerszám", "Anyag", "Festék", "Kiegészítő"
]


@dataclass
class bm_Termek:
    nev: str
    kategoria: str
    mennyiseg: int
    ar: int


def bm_keszlet_ertek(termekek) -> int:
    s = 0
    for t in termekek:
        s += t.mennyiseg * t.ar
    return s


def bm_veletlen_termek() -> bm_Termek:
    nevek = NEVEK[:]
    random.shuffle(nevek)
    katok = KATEGORIAK[:]
    random.shuffle(katok)
    nev = random.choice(nevek)
    kategoria = katok[0]
    menny = random.randint(1, 40)
    ar = random.randint(500, 10000)
    return bm_Termek(nev, kategoria, menny, ar)


def bm_leiras(t: bm_Termek) -> str:
    return f"{t.nev} | {t.kategoria} | {t.mennyiseg} db | {t.ar} Ft/db | össz: {t.mennyiseg * t.ar} Ft"


def bm_mentes(termekek, fajlnev: str) -> bool:
    try:
        with open(fajlnev, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["nev", "kategoria", "mennyiseg", "ar"])
            for t in termekek:
                w.writerow([t.nev, t.kategoria, t.mennyiseg, t.ar])
        return True
    except:
        return False


def bm_betoltes(fajlnev: str):
    l = []
    try:
        with open(fajlnev, "r", newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            for s in r:
                l.append(
                    bm_Termek(
                        s["nev"],
                        s["kategoria"],
                        int(s["mennyiseg"]),
                        int(s["ar"])
                    )
                )
    except:
        l = []
    return l