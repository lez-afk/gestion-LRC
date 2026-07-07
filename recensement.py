import tkinter as tk
from tkinter import ttk
from outils import center
from outils import auto_resize_columns

# Import Supabase
from recensement_supabase import (
    get_all_recensement,
    add_recensement_member,
    update_recensement_member,
    delete_recensement_member
)


class RecensementWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Recensement - LRC")
        self.geometry("900x500")

        center(self)

        # Tableau
        self.tree = ttk.Treeview(
            self,
            columns=("nom", "prenom", "mail", "fonction", "credits", "periode"),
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
        headers = ["Nom", "Prénom", "Email", "Fonction", "Crédits", "Période"]
        for col, header in zip(self.tree["columns"], headers):
            self.tree.heading(col, text=header)
            self.tree.column(col, anchor="center", width=150)

        # Boutons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Ajouter un membre", command=self.open_add_window).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Supprimer", command=self.delete_member).grid(row=0, column=1, padx=10)

        # Charger les données
        self.load_recensement()

    def load_recensement(self):
        """Charge le recensement depuis Supabase."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = get_all_recensement()

        for i, m in enumerate(rows):
            tag = "oddrow" if i % 2 == 0 else "evenrow"
            self.tree.insert("", "end", values=(
                m["nom"],
                m["prenom"],
                m["mail"],
                m["fonction"],
                m["credits"],
                m["periode"]
            ), tags=(tag,))

    def open_add_window(self):
        AddRecensementWindow(self)

    def open_edit_window(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        values = item["values"]

        ModifyRecensementWindow(self, values)

    def delete_member(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        nom, prenom = item["values"][0], item["values"][1]

        delete_recensement_member(nom, prenom)
        self.load_recensement()


class AddRecensementWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ajouter un membre")
        self.geometry("400x400")

        center(self)

        fields = ["Nom", "Prénom", "Email", "Fonction", "Crédits", "Période"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")
            entry = ttk.Entry(self)
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.save_member).grid(row=len(fields), column=0, columnspan=2, pady=20)

        self.parent = parent

    def save_member(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "prenom": self.entries["Prénom"].get(),
            "mail": self.entries["Email"].get(),
            "fonction": self.entries["Fonction"].get(),
            "credits": int(self.entries["Crédits"].get()),
            "periode": self.entries["Période"].get()
        }

        add_recensement_member(data)
        self.parent.load_recensement()
        self.destroy()


class ModifyRecensementWindow(tk.Toplevel):
    def __init__(self, parent, values):
        super().__init__(parent)
        self.title("Modifier un membre")
        self.geometry("400x400")

        center(self)

        self.parent = parent
        self.nom = values[0]
        self.prenom = values[1]

        fields = ["Nom", "Prénom", "Email", "Fonction", "Crédits", "Période"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")
            entry = ttk.Entry(self)
            entry.insert(0, values[i])
            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.update_member).grid(row=len(fields), column=0, columnspan=2, pady=20)

    def update_member(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "prenom": self.entries["Prénom"].get(),
            "mail": self.entries["Email"].get(),
            "fonction": self.entries["Fonction"].get(),
            "credits": int(self.entries["Crédits"].get()),
            "periode": self.entries["Période"].get()
        }

        update_recensement_member(self.nom, self.prenom, data)
        self.parent.load_recensement()
        self.destroy()
