import tkinter as tk
from tkinter import ttk, messagebox
from bm_modul import bm_Termek, bm_keszlet_ertek, bm_veletlen_termek, bm_leiras, bm_mentes, bm_betoltes


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Raktárkészlet nyilvántartó")
        self.termekek = []
        self._epit()
        self._kotesek()
        self._frissit()

    def _epit(self):
        ttk.Label(self.root, text="Raktárkészlet", font=("Arial", 16)).grid(row=0, column=0, columnspan=4, padx=8, pady=8)

        ttk.Label(self.root, text="Termék neve").grid(row=1, column=0, sticky="w", padx=8)
        self.e_nev = ttk.Entry(self.root)
        self.e_nev.grid(row=1, column=1, padx=8)

        ttk.Label(self.root, text="Kategória").grid(row=2, column=0, sticky="w", padx=8)
        self.cb_kat = ttk.Combobox(self.root, values=["Szerszám", "Anyag", "Festék", "Kiegészítő"], state="readonly")
        self.cb_kat.grid(row=2, column=1, padx=8)
        self.cb_kat.set("Szerszám")

        ttk.Label(self.root, text="Mennyiség").grid(row=3, column=0, sticky="w", padx=8)
        self.e_menny = ttk.Entry(self.root)
        self.e_menny.grid(row=3, column=1, padx=8)
        self.e_menny.insert(0, "10")

        ttk.Label(self.root, text="Egységár (Ft)").grid(row=4, column=0, sticky="w", padx=8)
        self.e_ar = ttk.Entry(self.root)
        self.e_ar.grid(row=4, column=1, padx=8)
        self.e_ar.insert(0, "1000")

        self.btn_veletlen = ttk.Button(self.root, text="Véletlen")
        self.btn_veletlen.grid(row=1, column=2, padx=8, sticky="ew")

        self.btn_hozzaad = ttk.Button(self.root, text="Hozzáadás")
        self.btn_hozzaad.grid(row=2, column=2, padx=8, sticky="ew")

        self.btn_torol = ttk.Button(self.root, text="Kijelölt törlése")
        self.btn_torol.grid(row=3, column=2, padx=8, sticky="ew")

        self.btn_mind = ttk.Button(self.root, text="Mind törlése")
        self.btn_mind.grid(row=4, column=2, padx=8, sticky="ew")

        self.btn_mentes = ttk.Button(self.root, text="Mentés fájlba")
        self.btn_mentes.grid(row=5, column=0, padx=8, sticky="ew")

        self.btn_betoltes = ttk.Button(self.root, text="Betöltés fájlból")
        self.btn_betoltes.grid(row=5, column=1, padx=8, sticky="ew")

        self.lb = tk.Listbox(self.root, height=10)
        self.lb.grid(row=6, column=0, columnspan=4, padx=8, pady=8, sticky="nsew")

        self.l_osszertek = ttk.Label(self.root, text="Összérték: 0 Ft")
        self.l_osszertek.grid(row=7, column=0, columnspan=4, padx=8, pady=4, sticky="e")

        self.root.grid_rowconfigure(6, weight=1)
        for c in range(4):
            self.root.grid_columnconfigure(c, weight=1)

    def _kotesek(self):
        self.btn_veletlen.configure(command=self._veletlen)
        self.btn_hozzaad.configure(command=self._hozzaad)
        self.btn_torol.configure(command=self._torol)
        self.btn_mind.configure(command=self._torol_mind)
        self.btn_mentes.configure(command=self._mentes)
        self.btn_betoltes.configure(command=self._betoltes)
        self.lb.bind("<Delete>", lambda e: self._torol())

    def _valid(self, nev, kat, menny, ar):
        if nev.strip() == "" or kat.strip() == "":
            return False
        try:
            if int(menny) <= 0 or int(ar) <= 0:
                return False
        except:
            return False
        return True

    def _veletlen(self):
        t = bm_veletlen_termek()
        self.e_nev.delete(0, tk.END)
        self.e_nev.insert(0, t.nev)
        self.cb_kat.set(t.kategoria)
        self.e_menny.delete(0, tk.END)
        self.e_menny.insert(0, str(t.mennyiseg))
        self.e_ar.delete(0, tk.END)
        self.e_ar.insert(0, str(t.ar))

    def _hozzaad(self):
        nev = self.e_nev.get()
        kat = self.cb_kat.get()
        menny = self.e_menny.get()
        ar = self.e_ar.get()
        if not self._valid(nev, kat, menny, ar):
            messagebox.showerror("Hiba", "Érvénytelen adatok")
            return
        t = bm_Termek(nev, kat, int(menny), int(ar))
        self.termekek.append(t)
        self._frissit()

    def _torol(self):
        s = self.lb.curselection()
        if not s:
            return
        del self.termekek[s[0]]
        self._frissit()

    def _torol_mind(self):
        self.termekek.clear()
        self._frissit()

    def _mentes(self):
        ok = bm_mentes(self.termekek, "raktar.csv")
        if ok:
            messagebox.showinfo("Mentés", "Mentve: raktar.csv")
        else:
            messagebox.showerror("Hiba", "A mentés sikertelen")

    def _betoltes(self):
        self.termekek = bm_betoltes("raktar.csv")
        self._frissit()

    def _frissit(self):
        self.lb.delete(0, tk.END)
        for t in self.termekek:
            self.lb.insert(tk.END, bm_leiras(t))
        ertek = bm_keszlet_ertek(self.termekek)
        self.l_osszertek.config(text=f"Összérték: {ertek} Ft")