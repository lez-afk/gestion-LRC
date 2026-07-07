Atelier La RoueCool — Application de gestion (Tkinter + Supabase)
Application de gestion pour atelier vélo, développée en Python, utilisant :

Tkinter pour l’interface graphique

Supabase pour la base de données cloud

Modules locaux pour la gestion des factures et modèles PDF

Cette application permet de gérer les clients, réparations, stock, recensement, ainsi que les factures et modèles PDF.

=> Fonctionnalités
- Gestion des Clients (Supabase)
Ajout / modification / suppression

Affichage dans un tableau (Treeview)

Synchronisation cloud instantanée

- Gestion des Réparations (Supabase)
Suivi complet des réparations

Main d’œuvre, pièces neuves/occasion

Paiement, devis signé, vélo de courtoisie

Liaison avec les clients

- Gestion du Stock (Supabase)
Ajout / modification / suppression

Ajustement rapide des quantités (+1 / -1)

Notes et état (neuf / occasion)

- Gestion du Recensement (Supabase)
Suivi des membres

Fonction, crédits, période

CRUD complet

- Factures (Local)
Import de factures PDF

Stockage dans /factures/

Ouverture du dossier

- Modèles (Local)
Import de modèles PDF

Stockage dans /modeles/

Ouverture du dossier

=>  Architecture du projet
Code
/app
    homewindow.py
    main.py
    outils.py

    clients.py
    clients_supabase.py

    reparations.py
    reparations_supabase.py

    stock.py
    stock_supabase.py

    recensement.py
    recensement_supabase.py

    factures.py
    modeles.py

supabase_client.py
requirements.txt
README.md

=>  Supabase
L’application utilise Supabase pour :

stocker les données des clients

stocker les réparations

stocker le stock

stocker le recensement

Le fichier supabase_client.py contient :

l’URL Supabase

la clé service_role

l’initialisation du client

=>  Installation
1. Cloner le projet
Code
git clone https://github.com/<ton-nom>/<ton-projet>.git
cd ton-projet
2. Installer les dépendances
Code
pip install -r requirements.txt
3. Lancer l’application
Code
python main.py
requirements.txt
Code
supabase
httpx
python-dotenv
pillow

=> Utilisation
Lancer l’application ouvre la fenêtre principale :

Clients

Réparations

Stock

Recensement

Factures PDF

Modèles PDF

Chaque module s’ouvre dans une fenêtre dédiée.

=> Tests
- Tests cloud (Supabase)
Ajouter / modifier / supprimer un client

Ajouter / modifier / supprimer une réparation

Ajuster le stock

Gérer le recensement

- Tests locaux
Importer un PDF dans /factures/

Importer un PDF dans /modeles/

Ouvrir les dossiers

- Déploiement
L’application peut être déployée :

sur Streamlit Cloud

sur Raspberry Pi

en .exe Windows via PyInstaller

- Licence
Projet personnel — utilisation libre.

- Auteur
Développé par lez-afk  
La RoueCool - Logiciel de gestion pour association étudiante
