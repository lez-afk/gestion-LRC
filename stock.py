import tkinter as tk
from tkinter import ttk
from outils import center
from outils import auto_resize_columns

# Import Supabase
from stock_supabase import (
    get_all_stock,
    add_stock_item,
    update_stock_item,
    delete_stock_item,
    adjust_quantity
)


class StockWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Stock - LRC")
        self.geometry("900x500")

        center(self)

        # Tableau
        self.tree = ttk.Treeview(
            self,
            columns=("id", "nom", "quantite", "notes", "etat"),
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
        headers = ["ID", "Nom", "Quantité", "Notes", "État"]
        for col, header in zip(self.tree["columns"], headers):
            self.tree.heading(col, text=header)
            self.tree.column(col, anchor="center", width=150)

        # Boutons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)

        ttk.Button(btn_frame, text="Ajouter un item", command=self.open_add_window).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Supprimer", command=self.delete_item).grid(row=0, column=1, padx=10)
        ttk.Button(btn_frame, text="Quantité +1", command=lambda: self.adjust_qty(+1)).grid(row=0, column=2, padx=10)
        ttk.Button(btn_frame, text="Quantité -1", command=lambda: self.adjust_qty(-1)).grid(row=0, column=3, padx=10)

        # Charger les données
        self.load_stock()

    def load_stock(self):
        """Charge le stock depuis Supabase."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = get_all_stock()

        for i, item in enumerate(rows):
            tag = "oddrow" if i % 2 == 0 else "evenrow"
            self.tree.insert("", "end", values=(
                item["id"],
                item["nom"],
                item["quantite"],
                item["notes"],
                item["etat"]
            ), tags=(tag,))

    def open_add_window(self):
        AddStockWindow(self)

    def open_edit_window(self, event):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        values = item["values"]

        ModifyStockWindow(self, values)

    def delete_item(self):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        item_id = item["values"][0]

        delete_stock_item(item_id)
        self.load_stock()

    def adjust_qty(self, delta):
        selected = self.tree.selection()
        if not selected:
            return

        item = self.tree.item(selected[0])
        item_id = item["values"][0]

        adjust_quantity(item_id, delta)
        self.load_stock()


class AddStockWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ajouter un item au stock")
        self.geometry("400x400")

        center(self)

        fields = ["Nom", "Quantité", "Notes", "État (neuf/occasion)"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")

            if label == "État (neuf/occasion)":
                entry = ttk.Combobox(self, values=["neuf", "occasion"], state="readonly")
            else:
                entry = ttk.Entry(self)

            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.save_item).grid(row=len(fields), column=0, columnspan=2, pady=20)

        self.parent = parent

    def save_item(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "quantite": int(self.entries["Quantité"].get()),
            "notes": self.entries["Notes"].get(),
            "etat": self.entries["État (neuf/occasion)"].get()
        }

        add_stock_item(data)
        self.parent.load_stock()
        self.destroy()


class ModifyStockWindow(tk.Toplevel):
    def __init__(self, parent, values):
        super().__init__(parent)
        self.title("Modifier un item")
        self.geometry("400x400")

        center(self)

        self.parent = parent
        self.item_id = values[0]

        fields = ["Nom", "Quantité", "Notes", "État (neuf/occasion)"]
        self.entries = {}

        for i, label in enumerate(fields):
            ttk.Label(self, text=label).grid(row=i, column=0, pady=5, padx=10, sticky="w")

            if label == "État (neuf/occasion)":
                entry = ttk.Combobox(self, values=["neuf", "occasion"], state="readonly")
                entry.insert(0, values[i+1])
            else:
                entry = ttk.Entry(self)
                entry.insert(0, values[i+1])

            entry.grid(row=i, column=1, pady=5, padx=10)
            self.entries[label] = entry

        ttk.Button(self, text="Enregistrer", command=self.update_item).grid(row=len(fields), column=0, columnspan=2, pady=20)

    def update_item(self):
        data = {
            "nom": self.entries["Nom"].get(),
            "quantite": int(self.entries["Quantité"].get()),
            "notes": self.entries["Notes"].get(),
            "etat": self.entries["État (neuf/occasion)"].get()
        }

        update_stock_item(self.item_id, data)
        self.parent.load_stock()
        self.destroy()
