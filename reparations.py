import tkinter as tk
from tkinter import ttk
from outils import center
from outils import auto_resize_columns

# Import Supabase
from reparations_supabase import (
    get_all_reparations,
    add_reparation,
    update_reparation,
    delete_reparation
)


class ReparationsWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Réparations - LRC")
        self.geometry("1200x600")

        center(self)

        # Tableau
        self.tree = ttk.Treeview(
            self,
            columns=(
                "id", "etat_arrivee", "marque", "modele", "couleur",
                "date_entree", "client_id", "travaux",
                "total_pieces_neuves", "total_pieces_occ",
                "sous_total_main_oeuvre", "reduction_main_oeuvre",
                "total", "devis_signe", "paiement",
                "velo_courtoisie", "velo_retourne", "notes"
            ),
            show="headings"
        )

        # Scrollbars
        x_scroll = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        y_scroll = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(xscrollcommand=x_scroll.set, yscrollcommand=y_scroll.set)

        self.tree.pack(fill="both", expand=True, pady=10)
        x_scroll.pack(fill="x")
        y_scroll.pack(fill="y", side="right")

        # Coloration alternée
        self.tree.tag_configure("evenrow", background="#FFFFFF")
        self.tree.tag_configure("oddrow", background="#F0F0F0")

        self.tree.bind("<Double-1>", self.open_edit_window)

        # En-têtes
        headers = [
            "ID", "État arrivée", "Marque", "Modèle", "Couleur",
            "Date entrée", "Client ID", "Travaux",
            "Pièces neuves", "Pièces occ",
            "Main d'œuvre", "Réduction MO",
            "Total", "Devis signé", "Paiement",
            "Vélo courtoisie", "Vélo retourné", "Notes"
        ]

        for col, header in zip(self.tree["columns"], headers):
            self.tree.heading(col, text=header)
            self.tree.column(col, anchor="center", width=120)

        # Boutons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Ajouter une réparation", command=self.open_add_window).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Supprimer", command=self.delete_reparation).grid(row=0, column=1, padx=10)

        # Charger les données
        self.load_reparations()

    def load_reparations(self):
        """Charge les réparations depuis Supabase."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = get_all_reparations()

        for i, r in enumerate(rows):
            tag = "oddrow" if i % 2 == 0 else "evenrow"
            self.tree.insert("", "end", values=(
                r["id"],
                r["etat_arrivee"],
                r["marque"],
                r["modele"],
                r["couleur"],
                r["date_entree"],
                r["client_id"],
                r["travaux"],
                r["total_pieces_neuves"],
                r["total_pieces_occ"],
                r["sous_total_main_oeuvre"],
                r["reduction_main_oeuvre"],
                r["total"],
                r["devis_signe"],
                r["paiement"],
                r["velo_courtoisie"],
                r["velo_retourne"],
                r["notes"]
            ), tags=(tag,))

    def open_add_window(self):
        AddReparationWindow(self)

    def open_edit_window(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        values = item["values"]

        ModifyReparationWindow(self, values)

    def delete_reparation(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        rep_id = item["values"][0]

        delete_reparation(rep_id)
        self.load_reparations()


class AddReparationWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ajouter une réparation")
        self.geometry("500x700")

        center(self)

        fields = [
            "État arrivée", "Marque", "Modèle", "Couleur",
            "Date entrée (YYYY-MM-DD)", "Client ID", "Travaux",
            "Pièces neuves", "Pièces occ",
            "Main d'œuvre", "Réduction MO",
            "Total", "Devis signé (True/False)",
            "Paiement (True/False)", "Vélo courtoisie (True/False)",
            "Vélo retourné (True/False)", "Notes"
        ]

        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")
            entry = ttk.Entry(self)
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.save_reparation).grid(row=len(fields), column=0, columnspan=2, pady=20)

        self.parent = parent

    def save_reparation(self):
        data = {
            "etat_arrivee": self.entries["État arrivée"].get(),
            "marque": self.entries["Marque"].get(),
            "modele": self.entries["Modèle"].get(),
            "couleur": self.entries["Couleur"].get(),
            "date_entree": self.entries["Date entrée (YYYY-MM-DD)"].get(),
            "client_id": int(self.entries["Client ID"].get()),
            "travaux": self.entries["Travaux"].get(),
            "total_pieces_neuves": float(self.entries["Pièces neuves"].get()),
            "total_pieces_occ": float(self.entries["Pièces occ"].get()),
            "sous_total_main_oeuvre": float(self.entries["Main d'œuvre"].get()),
            "reduction_main_oeuvre": float(self.entries["Réduction MO"].get()),
            "total": float(self.entries["Total"].get()),
            "devis_signe": self.entries["Devis signé (True/False)"].get() == "True",
            "paiement": self.entries["Paiement (True/False)"].get() == "True",
            "velo_courtoisie": self.entries["Vélo courtoisie (True/False)"].get() == "True",
            "velo_retourne": self.entries["Vélo retourné (True/False)"].get() == "True",
            "notes": self.entries["Notes"].get()
        }

        add_reparation(data)
        self.parent.load_reparations()
        self.destroy()


class ModifyReparationWindow(tk.Toplevel):
    def __init__(self, parent, values):
        super().__init__(parent)
        self.title("Modifier une réparation")
        self.geometry("500x700")

        center(self)

        self.parent = parent
        self.rep_id = values[0]

        fields = [
            "État arrivée", "Marque", "Modèle", "Couleur",
            "Date entrée (YYYY-MM-DD)", "Client ID", "Travaux",
            "Pièces neuves", "Pièces occ",
            "Main d'œuvre", "Réduction MO",
            "Total", "Devis signé (True/False)",
            "Paiement (True/False)", "Vélo courtoisie (True/False)",
            "Vélo retourné (True/False)", "Notes"
        ]

        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")
            entry = ttk.Entry(self)
            entry.insert(0, values[i+1])
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.update_reparation).grid(row=len(fields), column=0, columnspan=2, pady=20)

    def update_reparation(self):
        data = {
            "etat_arrivee": self.entries["État arrivée"].get(),
            "marque": self.entries["Marque"].get(),
            "modele": self.entries["Modèle"].get(),
            "couleur": self.entries["Couleur"].get(),
            "date_entree": self.entries["Date entrée (YYYY-MM-DD)"].get(),
            "client_id": int(self.entries["Client ID"].get()),
            "travaux": self.entries["Travaux"].get(),
            "total_pieces_neuves": float(self.entries["Pièces neuves"].get()),
            "total_pieces_occ": float(self.entries["Pièces occ"].get()),
            "sous_total_main_oeuvre": float(self.entries["Main d'œuvre"].get()),
            "reduction_main_oeuvre": float(self.entries["Réduction MO"].get()),
            "total": float(self.entries["Total"].get()),
            "devis_signe": self.entries["Devis signé (True/False)"].get() == "True",
            "paiement": self.entries["Paiement (True/False)"].get() == "True",
            "velo_courtoisie": self.entries["Vélo courtoisie (True/False)"].get() == "True",
            "velo_retourne": self.entries["Vélo retourné (True/False)"].get() == "True",
            "notes": self.entries["Notes"].get()
        }

        update_reparation(self.rep_id, data)
        self.parent.load_reparations()
        self.destroy()
