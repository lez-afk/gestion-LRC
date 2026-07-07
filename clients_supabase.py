from supabase_client import supabase

# ---------------------------------------------------------
# SELECT : récupérer tous les clients
# ---------------------------------------------------------
def get_all_clients():
    response = supabase.table("clients").select("*").order("id", desc=False).execute()
    return response.data


# ---------------------------------------------------------
# SELECT : récupérer un client par ID
# ---------------------------------------------------------
def get_client_by_id(client_id):
    response = supabase.table("clients").select("*").eq("id", client_id).execute()
    if response.data:
        return response.data[0]
    return None


# ---------------------------------------------------------
# INSERT : ajouter un client
# ---------------------------------------------------------
def add_client(data):
    """
    data = {
        "nom": "Dupont",
        "prenom": "Jean",
        "email": "jean.dupont@example.com",
        "type": "etudiant",
        "promotion": "2024"
    }
    """
    response = supabase.table("clients").insert(data).execute()
    return response.data


# ---------------------------------------------------------
# UPDATE : modifier un client
# ---------------------------------------------------------
def update_client(client_id, data):
    """
    data = { "email": "nouveau@mail.com", "promotion": "2025" }
    """
    response = supabase.table("clients").update(data).eq("id", client_id).execute()
    return response.data


# ---------------------------------------------------------
# DELETE : supprimer un client
# ---------------------------------------------------------
def delete_client(client_id):
    response = supabase.table("clients").delete().eq("id", client_id).execute()
    return response.data
