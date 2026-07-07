from supabase_client import supabase

# ---------------------------------------------------------
# SELECT : récupérer tout le stock
# ---------------------------------------------------------
def get_all_stock():
    response = supabase.table("stock").select("*").order("id", desc=False).execute()
    return response.data


# ---------------------------------------------------------
# SELECT : récupérer un item par ID
# ---------------------------------------------------------
def get_stock_item(item_id):
    response = supabase.table("stock").select("*").eq("id", item_id).execute()
    if response.data:
        return response.data[0]
    return None


# ---------------------------------------------------------
# INSERT : ajouter un item au stock
# ---------------------------------------------------------
def add_stock_item(data):
    """
    data = {
        "nom": "Chambre à air 700x25",
        "quantite": 10,
        "notes": "Marque Michelin",
        "etat": "neuf"
    }
    """
    response = supabase.table("stock").insert(data).execute()
    return response.data


# ---------------------------------------------------------
# UPDATE : modifier un item du stock
# ---------------------------------------------------------
def update_stock_item(item_id, data):
    """
    data = { "quantite": 15, "etat": "occasion" }
    """
    response = supabase.table("stock").update(data).eq("id", item_id).execute()
    return response.data


# ---------------------------------------------------------
# DELETE : supprimer un item du stock
# ---------------------------------------------------------
def delete_stock_item(item_id):
    response = supabase.table("stock").delete().eq("id", item_id).execute()
    return response.data


# ---------------------------------------------------------
# UPDATE : ajuster la quantité (+1 / -1)
# ---------------------------------------------------------
def adjust_quantity(item_id, delta):
    """
    delta = +1 ou -1
    """
    item = get_stock_item(item_id)
    if not item:
        return None

    new_qty = item["quantite"] + delta

    response = supabase.table("stock").update({"quantite": new_qty}).eq("id", item_id).execute()
    return response.data
