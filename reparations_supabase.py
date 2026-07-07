from supabase_client import supabase

# ---------------------------------------------------------
# SELECT : récupérer toutes les réparations
# ---------------------------------------------------------
def get_all_reparations():
    response = supabase.table("reparations").select("*").order("id", desc=False).execute()
    return response.data


# ---------------------------------------------------------
# SELECT : récupérer une réparation par ID
# ---------------------------------------------------------
def get_reparation_by_id(reparation_id):
    response = supabase.table("reparations").select("*").eq("id", reparation_id).execute()
    if response.data:
        return response.data[0]
    return None


# ---------------------------------------------------------
# INSERT : ajouter une réparation
# ---------------------------------------------------------
def add_reparation(data):
    """
    data = {
        "etat_arrivee": "...",
        "marque": "...",
        "modele": "...",
        "couleur": "...",
        "date_entree": "2024-01-15",
        "client_id": 3,
        "travaux": "...",
        "total_pieces_neuves": 0.0,
        "total_pieces_occ": 0.0,
        "sous_total_main_oeuvre": 0.0,
        "reduction_main_oeuvre": 0.0,
        "total": 0.0,
        "devis_signe": True,
        "paiement": False,
        "velo_courtoisie": False,
        "velo_retourne": False,
        "notes": ""
    }
    """
    response = supabase.table("reparations").insert(data).execute()
    return response.data


# ---------------------------------------------------------
# UPDATE : modifier une réparation
# ---------------------------------------------------------
def update_reparation(reparation_id, data):
    """
    data = { "marque": "Trek", "paiement": True, ... }
    """
    response = supabase.table("reparations").update(data).eq("id", reparation_id).execute()
    return response.data


# ---------------------------------------------------------
# DELETE : supprimer une réparation
# ---------------------------------------------------------
def delete_reparation(reparation_id):
    response = supabase.table("reparations").delete().eq("id", reparation_id).execute()
    return response.data
