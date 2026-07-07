import tkinter as tk
from tkinter import ttk
from outils import center

# Import des interfaces Supabase
from clients import ClientsWindow
from reparations import ReparationsWindow
from stock import StockWindow
from recensement import RecensementWindow

# Import des modules locaux
from factures import FacturesWindow
from modeles import ModelesWindow


class HomeWindow(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Gestion LRC")
        self.geometry("650x500")

        center(self)

        title = ttk.Label(self, text="Gestion La RoueCool", font=("Arial", 18))
        title.pack(pady=20)

        # Cadre des boutons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=20)

        # Ligne 1
        ttk.Button(btn_frame, text="Carnet d'adresses", width=35,
                   command=self.open_clients).grid(row=0, column=0, pady=10, padx=10)

        ttk.Button(btn_frame, text="Réparations", width=35,
                   command=self.open_reparations).grid(row=0, column=1, pady=10, padx=10)

        # Ligne 2
        ttk.Button(btn_frame, text="Stock", width=35,
                   command=self.open_stock).grid(row=1, column=0, pady=10, padx=10)

        ttk.Button(btn_frame, text="Recensement", width=35,
                   command=self.open_recensement).grid(row=1, column=1, pady=10, padx=10)

        # Ligne 3 — modules locaux
        ttk.Button(btn_frame, text="Factures", width=35,
                   command=self.open_factures).grid(row=2, column=0, pady=10, padx=10)

        ttk.Button(btn_frame, text="Modèles", width=35,
                   command=self.open_modeles).grid(row=2, column=1, pady=10, padx=10)

        # Quitter
        ttk.Button(self, text="Quitter", command=self.destroy).pack(pady=20)

    # --- Ouverture des modules ---
    def open_clients(self):
        ClientsWindow(self)

    def open_reparations(self):
        ReparationsWindow(self)

    def open_stock(self):
        StockWindow(self)

    def open_recensement(self):
        RecensementWindow(self)

    def open_factures(self):
        FacturesWindow(self)

    def open_modeles(self):
        ModelesWindow(self)


if __name__ == "__main__":
    app = HomeWindow()
    app.mainloop()
