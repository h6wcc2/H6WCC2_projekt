import tkinter as H6WCC2_KD_TK
from tkinter import simpledialog
import math
from datetime import datetime
import os

FILENAME = "Jatekosok.txt"

class Vonat_H6WCC2_KD:
    def __init__(self, pontok_szama):
        self.pozicio = 0
        self.pontok_szama = pontok_szama
    def elore_H6WCC2_KD(self):
        self.pozicio = (self.pozicio + 1) % self.pontok_szama
    def reset_H6WCC2_KD(self):
        self.pozicio = 0

class VasutiGUI_H6WCC2_KD:
    def __init__(self, master, pontok_szama=100):
        self.master = master
        self.vonat = Vonat_H6WCC2_KD(pontok_szama)
        self.pontok_szama = pontok_szama
        self.anim_id = None
        self.light_id = None
        self.countdown_id = None
        self.automata = False
        self.feny_index = 0
        self.countdown = None
        self.player_name = ""
        self.nevlista = []
        self.load_name_list_H6WCC2_KD()

        self.canvas = H6WCC2_KD_TK.Canvas(self.master, width=400, height=470, bg="white")
        self.canvas.pack(pady=10)
        self.light_coords = [(100,40), (200,40), (300,40)]
        self.light_colors = ["green", "blue", "red"]

        self.ask_player_name_H6WCC2_KD()

        self.nev_label = H6WCC2_KD_TK.Label(self.master, text=self.player_name, fg="black", font=("Arial", 14))
        self.nev_label.pack(pady=(0,2))

        self.countdown_label = H6WCC2_KD_TK.Label(self.master, text="", fg="red", font=("Arial", 12))
        self.countdown_label.pack()

        self.lista_label = H6WCC2_KD_TK.Label(self.master, text="Előző játékosok:", font=("Arial", 11))
        self.lista_label.pack()
        self.lista_box = H6WCC2_KD_TK.Listbox(self.master, height=5, width=60)
        self.lista_box.pack(pady=(0,10))

        btn_frame = H6WCC2_KD_TK.Frame(self.master)
        btn_frame.pack(pady=10)
        self.forw_btn = H6WCC2_KD_TK.Button(btn_frame, text="Indulááás(csak a vonat) ", command=self.indit_elore_H6WCC2_KD, width=20)
        self.forw_btn.grid(row=0, column=0, padx=8)
        self.auto_btn = H6WCC2_KD_TK.Button(btn_frame, text="10mp játék", command=self.indit_auto_H6WCC2_KD, width=15)
        self.auto_btn.grid(row=0, column=1, padx=8)
        self.stop_btn = H6WCC2_KD_TK.Button(btn_frame, text="Állj", command=self.allj_H6WCC2_KD, width=8)
        self.stop_btn.grid(row=0, column=2, padx=8)

        self.rajzolj_H6WCC2_KD()
        self.update_name_list_H6WCC2_KD()

    def load_name_list_H6WCC2_KD(self):
        if os.path.exists(FILENAME):
            with open(FILENAME, "r", encoding="utf-8") as f:
                self.nevlista = [line.strip() for line in f if line.strip()]
        else:
            self.nevlista = []

    def save_name_H6WCC2_KD(self, nev_record):
        with open(FILENAME, "a", encoding="utf-8") as f:
            f.write(nev_record + "\n")

    def ask_player_name_H6WCC2_KD(self):
        nev = simpledialog.askstring("Ki fog játszani a vonattal?", "Írd be a neved:")
        if not nev:
            nev = "Ismeretlen"
        self.player_name = nev
        most = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        sor = f"{most} - {nev}"
        self.nevlista.append(sor)
        self.save_name_H6WCC2_KD(sor)

    def update_name_list_H6WCC2_KD(self):
        self.lista_box.delete(0, H6WCC2_KD_TK.END)
        for sor in self.nevlista:
            self.lista_box.insert(H6WCC2_KD_TK.END, sor)
        self.lista_box.yview(H6WCC2_KD_TK.END)

    def rajzolj_H6WCC2_KD(self):
        self.canvas.delete("all")
        cx, cy = 200, 240
        r = 120
        pontok = []
        for i in range(self.pontok_szama):
            angle = 2 * math.pi * i / self.pontok_szama
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            pontok.append((x, y))
            if i % (self.pontok_szama // 20) == 0:
                self.canvas.create_oval(x-2, y-2, x+2, y+2, fill="black")
        self.canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline="black", width=4)
        x_vonat, y_vonat = pontok[self.vonat.pozicio]
        self.canvas.create_oval(x_vonat-10, y_vonat-10, x_vonat+10, y_vonat+10, fill="red")
        for i, (x,y) in enumerate(self.light_coords):
            szin = self.light_colors[i] if self.automata and i==self.feny_index else "#777"
            self.canvas.create_oval(x-18, y-18, x+18, y+18, fill=szin, outline="#444", width=2)
        self.nev_label.config(text=self.player_name)
        if self.automata and self.countdown is not None:
            self.countdown_label.config(text=f"Visszaszámláló: {self.countdown}")
        else:
            self.countdown_label.config(text="")

    def indit_elore_H6WCC2_KD(self):
        self.allj_H6WCC2_KD()
        self.automata = False
        self.feny_index = 0
        self.countdown = None
        self.forw_btn.config(state="disabled")
        self.auto_btn.config(state="normal")
        self.leptet_simple_H6WCC2_KD()

    def leptet_simple_H6WCC2_KD(self):
        self.vonat.elore_H6WCC2_KD()
        self.rajzolj_H6WCC2_KD()
        self.anim_id = self.master.after(120, self.leptet_simple_H6WCC2_KD)

    def indit_auto_H6WCC2_KD(self):
        self.allj_H6WCC2_KD()
        self.automata = True
        self.feny_index = 0
        self.countdown = 10
        self.forw_btn.config(state="normal")
        self.auto_btn.config(state="disabled")
        self.leptet_auto_H6WCC2_KD()
        self.feny_valtas_H6WCC2_KD()
        self.countdown_tick()

    def leptet_auto_H6WCC2_KD(self):
        self.vonat.elore_H6WCC2_KD()
        self.rajzolj_H6WCC2_KD()
        self.anim_id = self.master.after(120, self.leptet_auto_H6WCC2_KD)

    def feny_valtas_H6WCC2_KD(self):
        self.feny_index = (self.feny_index+1)%3
        self.rajzolj_H6WCC2_KD()
        if self.automata:
            self.light_id = self.master.after(1000, self.feny_valtas_H6WCC2_KD)

    def countdown_tick(self):
        if self.automata and self.countdown is not None:
            if self.countdown > 0:
                self.countdown -= 1
                self.rajzolj_H6WCC2_KD()
                self.countdown_id = self.master.after(1000, self.countdown_tick)
            else:
                self.allj_H6WCC2_KD()
                self.countdown = None
                self.rajzolj_H6WCC2_KD()

    def allj_H6WCC2_KD(self):
        if self.anim_id is not None:
            self.master.after_cancel(self.anim_id)
            self.anim_id = None
        if self.light_id is not None:
            self.master.after_cancel(self.light_id)
            self.light_id = None
        if self.countdown_id is not None:
            self.master.after_cancel(self.countdown_id)
            self.countdown_id = None
        self.automata = False
        self.forw_btn.config(state="normal")
        self.auto_btn.config(state="normal")
        self.feny_index = 0
        self.countdown = None
        self.rajzolj_H6WCC2_KD()

if __name__ == '__main__':
    root = H6WCC2_KD_TK.Tk()
    root.title("Kisvasút")
    app = VasutiGUI_H6WCC2_KD(root)
    root.mainloop()
