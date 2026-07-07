import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import shutil
import webbrowser

class ModelesWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Modèles - Devis / Contrats")
        self.geometry("500x400")
        self.configure(bg="#F5F5F5")

        self.modeles_dir = "modeles"
        os.makedirs(self.modeles_dir, exist_ok=True)

        ttk.Label(self, text="Galerie des modèles PDF", font=("Segoe UI", 14)).pack(pady=10)

        # Zone scrollable
        container = ttk.Frame(self)
        container.pack(fill="both", expand=True, padx=10, pady=10)

        canvas = tk.Canvas(container, bg="#F5F5F5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        ttk.Button(self, text="Importer un modèle", command=self.import_modele).pack(pady=5)

        self.load_modeles()

    def load_modeles(self):
        # Nettoyage avant rechargement
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        extensions = (".pdf", ".txt", ".docx", ".odt", ".md", ".rtf")
        fichiers = [f for f in os.listdir(self.modeles_dir) if f.lower().endswith(extensions)]
        if not fichiers:
            ttk.Label(self.scrollable_frame, text="Aucun modèle importé.", foreground="#666").pack(pady=10)
            return

        for fichier in fichiers:
            frame = ttk.Frame(self.scrollable_frame)
            frame.pack(fill="x", pady=5, padx=10)

            # Bouton ouvrir
            ttk.Button(
                frame,
                text=fichier,
                command=lambda f=fichier: self.open_modele(f)
            ).pack(side="left", padx=10)

            # Bouton supprimer
            ttk.Button(
                frame,
                text="Supprimer",
                style="Danger.TButton",
                command=lambda f=fichier: self.delete_modele(f)
            ).pack(side="right", padx=10)

    def import_modele(self):
        filepath = filedialog.askopenfilename(
            title="Choisir un modèle",
            filetypes=[("Documents", "*.pdf *.txt *.docx *.odt *.md *.rtf"),
                ("PDF", "*.pdf"),
                ("Texte", "*.txt"),
                ("Word", "*.docx"),
                ("OpenDocument", "*.odt"),
                ("Markdown", "*.md"),
                ("Rich Text", "*.rtf")])
        if not filepath:
            return

        try:
            filename = os.path.basename(filepath)
            dest = os.path.join(self.modeles_dir, filename)
            shutil.copy(filepath, dest)
            messagebox.showinfo("Succès", "Modèle importé avec succès.")
            self.load_modeles()
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible d'importer le modèle.\n{e}")

    def open_modele(self, filename):
        filepath = os.path.join(self.modeles_dir, filename)
        webbrowser.open(filepath)

    def delete_modele(self, filename):
        filepath = os.path.join(self.modeles_dir, filename)

        confirm = messagebox.askyesno(
            "Confirmation",
            f"Supprimer le modèle « {filename} » ?"
        )

        if confirm:
            try:
                os.remove(filepath)
                self.load_modeles()
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible de supprimer le modèle.\n{e}")