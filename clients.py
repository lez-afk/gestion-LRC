import tkinter as tk
from tkinter import ttk
from outils import center
from outils import auto_resize_columns

# Import Supabase
from clients_supabase import (
    get_all_clients,
    add_client,
    update_client,
    delete_client
)


class ClientsWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Carnet d'adresses - LRC")
        self.geometry("900x500")

        center(self)

        # Tableau
        self.tree = ttk.Treeview(
            self,
            columns=("id", "nom", "prenom", "email", "type", "promotion"),
            show="headings"
        )

        # Scrollbar horizontale
        x_scroll = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=x_scroll.set)

        # Placement
        self.tree.pack(fill="both", expand=True, pady=10)
        x_scroll.pack(fill="x")

        # Scrollbar verticale
        y_scroll = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=y_scroll.set)

        # Coloration alternée
        self.tree.tag_configure("evenrow", background="#FFFFFF")
        self.tree.tag_configure("oddrow", background="#F0F0F0")

        self.tree.bind("<Double-1>", self.open_edit_window)

        # En-têtes
        self.tree.heading("id", text="ID", anchor="center")
        self.tree.heading("nom", text="Nom", anchor="center")
        self.tree.heading("prenom", text="Prénom", anchor="center")
        self.tree.heading("email", text="Email", anchor="center")
        self.tree.heading("type", text="Type", anchor="center")
        self.tree.heading("promotion", text="Promotion", anchor="center")

        # Colonnes
        self.tree.column("id", width=10, anchor="center")
        self.tree.column("nom", width=100, anchor="center")
        self.tree.column("prenom", width=100, anchor="center")
        self.tree.column("email", anchor="center")
        self.tree.column("type", width=80, anchor="center")
        self.tree.column("promotion", width=60, anchor="center")

        # Boutons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Ajouter un client", command=self.open_add_window).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Supprimer", command=self.delete_client).grid(row=0, column=2, padx=10)

        # Charger les données
        self.load_clients()

    def load_clients(self):
        """Charge les clients depuis Supabase."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = get_all_clients()

        for i, client in enumerate(rows):
            tag = "oddrow" if i % 2 == 0 else "evenrow"
            self.tree.insert("", "end", values=(
                client["id"],
                client["nom"],
                client["prenom"],
                client["email"],
                client["type"],
                client["promotion"]
            ), tags=(tag,))

    def open_add_window(self):
        AddClientWindow(self)

    def open_edit_window(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        values = item["values"]

        ModifyClientWindow(self, values)

    def delete_client(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        client_id = item["values"][0]

        delete_client(client_id)
        self.load_clients()


class AddClientWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ajouter un client")
        self.geometry("400x400")

        center(self)

        fields = ["Nom", "Prénom", "Email", "Type", "Promotion"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")

            if label == "Type":
                entry = ttk.Combobox(self, values=["etudiant", "professeur", "autre"], state="readonly")
            else:
                entry = ttk.Entry(self)

            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.save_client).grid(row=len(fields), column=0, columnspan=2, pady=20)

        self.parent = parent

    def save_client(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "prenom": self.entries["Prénom"].get(),
            "email": self.entries["Email"].get(),
            "type": self.entries["Type"].get(),
            "promotion": self.entries["Promotion"].get()
        }

        add_client(data)
        self.parent.load_clients()
        self.destroy()


class ModifyClientWindow(tk.Toplevel):
    def __init__(self, parent, values):
        super().__init__(parent)
        self.title("Modifier un client")
        self.geometry("400x400")

        center(self)

        self.parent = parent
        self.client_id = values[0]

        fields = ["Nom", "Prénom", "Email", "Type", "Promotion"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")

            if label == "Type":
                entry = ttk.Combobox(self, values=["etudiant", "professeur", "autre"], state="readonly")
                entry.insert(0, values[i+1])
            else:
                entry = ttk.Entry(self)
                entry.insert(0, values[i+1])

            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.update_client).grid(row=len(fields), column=0, columnspan=2, pady=20)

    def update_client(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "prenom": self.entries["Prénom"].get(),
            "email": self.entries["Email"].get(),
            "type": self.entries["Type"].get(),
            "promotion": self.entries["Promotion"].get()
        }

        update_client(self.client_id, data)
        self.parent.load_clients()
        self.destroy()
