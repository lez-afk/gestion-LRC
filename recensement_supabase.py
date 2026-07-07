from supabase_client import supabase

# ---------------------------------------------------------
# SELECT : récupérer tous les membres du recensement
# ---------------------------------------------------------
def get_all_recensement():
    response = supabase.table("recensement").select("*").order("nom", desc=False).execute()
    return response.data


# ---------------------------------------------------------
# SELECT : récupérer un membre par nom + prénom
# (utile pour double-clic dans Tkinter)
# ---------------------------------------------------------
def get_recensement_member(nom, prenom):
    response = (
        supabase.table("recensement")
        .select("*")
        .eq("nom", nom)
        .eq("prenom", prenom)
        .execute()
    )
    if response.data:
        return response.data[0]
    return None


# ---------------------------------------------------------
# INSERT : ajouter un membre
# ---------------------------------------------------------
def add_recensement_member(data):
    """
    data = {
        "nom": "Dupont",
        "prenom": "Alice",
        "mail": "alice@example.com",
        "fonction": "Etudiant",
        "credits": 12,
        "periode": "2024"
    }
    """
    response = supabase.table("recensement").insert(data).execute()
    return response.data


# ---------------------------------------------------------
# UPDATE : modifier un membre
# (nom + prénom servent d'identifiant logique)
# ---------------------------------------------------------
def update_recensement_member(nom, prenom, data):
    """
    data = { "credits": 20, "fonction": "Professeur" }
    """
    response = (
        supabase.table("recensement")
        .update(data)
        .eq("nom", nom)
        .eq("prenom", prenom)
        .execute()
    )
    return response.data


# ---------------------------------------------------------
# DELETE : supprimer un membre
# ---------------------------------------------------------
def delete_recensement_member(nom, prenom):
    response = (
        supabase.table("recensement")
        .delete()
        .eq("nom", nom)
        .eq("prenom", prenom)
        .execute()
    )
    return response.data
