import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import shutil
import webbrowser

class FacturesWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Factures")
        self.geometry("500x300")
        self.configure(bg="#F5F5F5")

        # Création du dossier factures si inexistant
        self.factures_dir = "factures"
        os.makedirs(self.factures_dir, exist_ok=True)

        # Titre
        ttk.Label(self, text="Gestion des factures PDF", font=("Segoe UI", 14)).pack(pady=20)

        # Bouton importer PDF
        ttk.Button(self, text="Importer une facture PDF",
                   command=self.import_pdf).pack(pady=10)

        # Bouton ouvrir dossier
        ttk.Button(self, text="Ouvrir le dossier des factures",
                   command=self.open_folder).pack(pady=10)

    def import_pdf(self):
        filepath = filedialog.askopenfilename(
            title="Choisir une facture PDF",
            filetypes=[("PDF files", "*.pdf")]
        )

        if not filepath:
            return

        try:
            filename = os.path.basename(filepath)
            dest = os.path.join(self.factures_dir, filename)
            shutil.copy(filepath, dest)
            messagebox.showinfo("Succès", "Facture importée avec succès.")
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible d'importer la facture.\n{e}")

    def open_folder(self):
        webbrowser.open(self.factures_dir)