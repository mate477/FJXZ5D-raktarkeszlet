# Raktárkészlet Nyilvántartó – Python Projekt

## Hallgató
- Név: Bihari Máté
- Monogram: bm
- Kurzus: Szkript nyelvek Python
- Csoport: L01

---

## Feladat leírása
A program egy grafikus felületű raktárkészlet-nyilvántartó alkalmazás.  
Lehetőség van termékek rögzítésére (név, kategória, mennyiség, ár), véletlen termék generálására, valamint a teljes készlet összértékének kiszámítására.  
A program támogatja a CSV fájlba történő mentést és betöltést.

---

## A program felépítése
Indítás: `main.py`
Fő grafikai modul: `tkinter`

---

## Modulok és függvények

### Saját modul
- **bm_modul.py**
  - `bm_Termek` (osztály)
  - `bm_keszlet_ertek` (függvény)
  - `bm_veletlen_termek` (függvény)
  - `bm_leiras` (függvény)
  - `bm_mentes` (függvény)
  - `bm_betoltes` (függvény)

---

## Osztályok
### `bm_Termek`
Adatszerkezet egy termék rögzítéséhez.  
Tartalmazza:
- név
- kategória
- mennyiség
- ár

---