# Fonction de centrage des fenêtres secondaires
def center(win):
    win.update_idletasks()
    w = win.winfo_width()
    h = win.winfo_height()
    x = (win.winfo_screenwidth() // 2) - (w // 2)
    y = (win.winfo_screenheight() // 2) - (h // 2)
    win.geometry(f"{w}x{h}+{x}+{y}")

# Fonction pour ajuster la taille des colonnes à la taille de l'écran
def auto_resize_columns(tree):
    for col in tree["columns"]:
        max_width = 0

        # Largeur du titre
        title_width = len(col) * 8
        if title_width > max_width:
            max_width = title_width

        # Largeur du contenu
        for item in tree.get_children():
            text = str(tree.set(item, col))
            width = len(text) * 8
            if width > max_width:
                max_width = width

        tree.column(col, width=max_width + 20)