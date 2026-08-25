import streamlit as st

# Configuration de l'application Mali Tailleurs
st.set_page_config(page_title="Mali Tailleurs 🇲🇱", layout="wide", page_icon="🪡")

st.title("🇲🇱 Mali Tailleurs — La Plateforme de la Haute Couture Malienne")
st.write("Le point de rencontre entre les meilleurs tailleurs du Mali et leurs clients.")

# Base de données simulée pour les modèles et les mesures
if "designs" not in st.session_state:
    st.session_state.designs = [
        {"id": 1, "nom": "Broderie Grand Boubou", "prix": 75000, "tailleur": "Bocoum Couture (Badalabougou)", "style": "Homme - Traditionnel"},
        {"id": 2, "nom": "Bazin Riche Ajusté", "prix": 45000, "tailleur": "Moda Diarra (ACI 2000)", "style": "Femme - Moderne"},
    ]

if "mesures" not in st.session_state:
    st.session_state.mesures = {}

# Navigation par Onglets
tab1, tab2, tab3 = st.tabs(["👗 Catalogue des Modèles", "📏 Carnet de Mesures Client", "📢 Espace Tailleur (Publier)"])

# ==========================================
# ONGLET 1 : CATALOGUE DES MODÈLES
# ==========================================
with tab1:
    st.header("✨ Inspirez-vous des meilleures créations")
    search_style = st.selectbox("Filtrer par style :", ["Tous", "Homme - Traditionnel", "Femme - Moderne", "Enfants"])
    
    for design in st.session_state.designs:
        if search_style == "Tous" or design["style"] == search_style:
            with st.expander(f"🪡 {design['nom']} — {design['prix']:,} FCFA"):
                st.write(f"**Atelier :** {design['tailleur']}")
                st.write(f"**Style :** {design['style']}")
                st.write("💬 _Contactez l'atelier ou réservez votre commande directement via l'application._")
                
                if st.button(f"💳 Commander ce modèle", key=f"cmd_{design['id']}"):
                    st.info(f"Pour lancer la commande de ce modèle chez {design['tailleur']}, un acompte Orange Money / Wave sera demandé.")

# ==========================================
# ONGLET 2 : CARNET DE MESURES NUMÉRIQUE
# ==========================================
with tab2:
    st.header("📏 Gestion numérique des mesures clients")
    st.write("Tailleurs, enregistrez et retrouvez les mesures de vos clients en 1 clic.")
    
    with st.form("mesure_form", clear_on_submit=True):
        c_nom = st.text_input("Nom complet du client :")
        c_tel = st.text_input("Numéro de téléphone :")
        
        st.write("**Mesures (en cm) :**")
        colM1, colM2, colM3 = st.columns(3)
        m_cou = colM1.number_input("Tour de Cou", min_value=0, value=0)
        m_epaule = colM2.number_input("Épaule", min_value=0, value=0)
        m_poitrine = colM3.number_input("Tour de Puatrine", min_value=0, value=0)
        
        colM4, colM5, colM6 = st.columns(3)
        m_manche = colM4.number_input("Longueur Manche", min_value=0, value=0)
        m_longueur = colM5.number_input("Longueur Boubou/Robe", min_value=0, value=0)
        m_pantalon = colM6.number_input("Longueur Pantalon/Jupe", min_value=0, value=0)
        
        submit_mesure = st.form_submit_button("💾 Enregistrer dans le carnet")
        
        if submit_mesure and c_nom:
            st.session_state.mesures[c_tel] = {
                "nom": c_nom, "tel": c_tel, "cou": m_cou, "epaule": m_epaule, 
                "poitrine": m_poitrine, "manche": m_manche, "longueur": m_longueur, "pantalon": m_pantalon
            }
            st.success(f"🎉 Mesures de {c_nom} enregistrées avec succès !")

    st.divider()
    st.subheader("🔍 Retrouver les mesures d'un client")
    search_tel = st.text_input("Entrez le numéro de téléphone du client :", placeholder="ex: 70000000")
    if search_tel in st.session_state.mesures:
        m = st.session_state.mesures[search_tel]
        st.success(f"📋 Fiche client trouvée : **{m['nom']}**")
        st.write(f"• Cou: {m['cou']}cm | • Épaule: {m['epaule']}cm | • Poitrine: {m['poitrine']}cm")
        st.write(f"• Manche: {m['manche']}cm | • Longueur totale: {m['longueur']}cm | • Pantalon: {m['pantalon']}cm")
    elif search_tel:
        st.warning("Aucun client trouvé avec ce numéro dans votre carnet numérique.")

# ==========================================
# ONGLET 3 : ESPACE TAILLEUR (PUBLIER)
# ==========================================
with tab3:
    st.header("📢 Vous êtes tailleur ? Publiez vos modèles")
    with st.form("add_design_form", clear_on_submit=True):
        d_nom = st.text_input("Nom du modèle créé :", placeholder="ex: Bazin VIP Brodé Or")
        d_prix = st.number_input("Prix indicatif de la couture (FCFA) :", min_value=1000, step=5000)
        d_style = st.selectbox("Style :", ["Homme - Traditionnel", "Femme - Moderne", "Enfants"])
        d_atelier = st.text_input("Nom de votre atelier et quartier (ex: Horizon Couture à Hamdallaye) :")
        d_photo = st.file_uploader("Ajouter la photo de la tenue", type=["jpg", "png", "jpeg"])
        
        submit_design = st.form_submit_button("📢 Ajouter au catalogue public")
        if submit_design and d_nom and d_atelier:
            st.session_state.designs.append({
                "id": len(st.session_state.designs) + 1, "nom": d_nom, "prix": d_prix, "tailleur": d_atelier, "style": d_style
            })
            st.success("✨ Votre modèle est désormais visible par tous les visiteurs de Mali Tailleurs !")MALI TAILLEURS 🇲🇱
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime


# ============================================================
# MALI TAILLEURS 🇲🇱
# Application Python 3
# Tkinter + SQLite
# ============================================================

DB_NAME = "mali_tailleurs.db"


# ============================================================
# BASE DE DONNÉES
# ============================================================

def connexion():
    return sqlite3.connect(DB_NAME)


def initialiser_base():
    db = connexion()
    cur = db.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS utilisateurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            telephone TEXT,
            email TEXT,
            role TEXT DEFAULT 'client'
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tailleurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            telephone TEXT,
            ville TEXT,
            quartier TEXT,
            specialite TEXT,
            prix REAL DEFAULT 0,
            description TEXT,
            note REAL DEFAULT 0
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS modeles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tailleur_id INTEGER,
            nom TEXT,
            description TEXT,
            prix REAL,
            photo TEXT,
            FOREIGN KEY(tailleur_id) REFERENCES tailleurs(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS mesures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            utilisateur_id INTEGER,
            poitrine REAL,
            taille REAL,
            hanches REAL,
            longueur REAL,
            epaule REAL,
            manche REAL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS commandes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            utilisateur_id INTEGER,
            tailleur_id INTEGER,
            modele TEXT,
            prix REAL,
            statut TEXT DEFAULT 'En attente',
            date TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS paiements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            commande_id INTEGER,
            moyen TEXT,
            montant REAL,
            statut TEXT,
            date TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS recus (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            paiement_id INTEGER,
            numero TEXT,
            montant REAL,
            moyen TEXT,
            date TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS avis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tailleur_id INTEGER,
            client TEXT,
            note INTEGER,
            commentaire TEXT
        )
    """)

    # Ajouter quelques tailleurs de démonstration
    cur.execute("SELECT COUNT(*) FROM tailleurs")
    nombre = cur.fetchone()[0]

    if nombre == 0:
        tailleurs = [
            (
                "Mamadou Couture",
                "76000000",
                "Bamako",
                "Hamdallaye",
                "Bazin / Costume",
                15000,
                "Tailleur spécialisé dans les vêtements traditionnels et costumes.",
                4.8
            ),
            (
                "Fashion Mali",
                "77000000",
                "Bamako",
                "ACI 2000",
                "Bazin / Grand Boubou",
                20000,
                "Création de vêtements modernes et traditionnels.",
                4.6
            ),
            (
                "Chez Ibrahim Couture",
                "78000000",
                "Bamako",
                "Sogoniko",
                "Costume / Chemise",
                12000,
                "Couture homme sur mesure.",
                4.5
            )
        ]

        cur.executemany("""
            INSERT INTO tailleurs
            (nom, telephone, ville, quartier, specialite, prix, description, note)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, tailleurs)

    db.commit()
    db.close()


# ============================================================
# APPLICATION
# ============================================================

class MaliTailleurs:

    def __init__(self, root):
        self.root = root
        self.root.title("MALI TAILLEURS 🇲🇱")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)

        self.style = ttk.Style()

        try:
            self.style.theme_use("clam")
        except:
            pass

        self.style.configure(
            "Title.TLabel",
            font=("Arial", 24, "bold")
        )

        self.style.configure(
            "Menu.TButton",
            font=("Arial", 12),
            padding=10
        )

        self.style.configure(
            "Big.TButton",
            font=("Arial", 14, "bold"),
            padding=12
        )

        self.construire_interface()


    # ========================================================
    # INTERFACE PRINCIPALE
    # ========================================================

    def construire_interface(self):

        # Barre du haut
        header = tk.Frame(
            self.root,
            bg="#006B3F",
            height=75
        )
        header.pack(fill="x")

        titre = tk.Label(
            header,
            text="🇲🇱 MALI TAILLEURS",
            bg="#006B3F",
            fg="white",
            font=("Arial", 23, "bold")
        )
        titre.pack(side="left", padx=25, pady=18)

        sous = tk.Label(
            header,
            text="La plateforme des tailleurs maliens",
            bg="#006B3F",
            fg="white",
            font=("Arial", 11)
        )
        sous.pack(side="left", padx=10)

        # Menu gauche
        self.menu = tk.Frame(
            self.root,
            bg="#eeeeee",
            width=240
        )
        self.menu.pack(
            side="left",
            fill="y"
        )

        # Zone principale
        self.contenu = tk.Frame(
            self.root,
            bg="white"
        )
        self.contenu.pack(
            side="right",
            expand=True,
            fill="both"
        )

        self.creer_menu()

        self.accueil()


    # ========================================================
    # MENU
    # ========================================================

    def creer_menu(self):

        menus = [
            ("🏠 Accueil", self.accueil),
            ("🔎 Rechercher un tailleur", self.rechercher),
            ("👤 Mon compte", self.mon_compte),
            ("🧵 Espace Tailleur", self.espace_tailleur),
            ("💳 Paiement", self.paiement),
            ("🧾 Reçus", self.recus),
            ("⚙️ Administration", self.administration)
        ]

        for texte, commande in menus:

            bouton = tk.Button(
                self.menu,
                text=texte,
                command=commande,
                bg="#eeeeee",
                activebackground="#006B3F",
                activeforeground="white",
                relief="flat",
                anchor="w",
                font=("Arial", 11, "bold"),
                padx=15,
                pady=12
            )

            bouton.pack(
                fill="x",
                padx=5,
                pady=2
            )


    # ========================================================
    # NETTOYAGE
    # ========================================================

    def nettoyer(self):

        for widget in self.contenu.winfo_children():
            widget.destroy()


    # ========================================================
    # ACCUEIL
    # ========================================================

    def accueil(self):

        self.nettoyer()

        titre = tk.Label(
            self.contenu,
            text="Bienvenue sur MALI TAILLEURS 🇲🇱",
            font=("Arial", 25, "bold"),
            bg="white"
        )
        titre.pack(pady=40)

        texte = tk.Label(
            self.contenu,
            text=(
                "Trouvez facilement un tailleur au Mali,\n"
                "consultez ses modèles, ses prix et passez votre commande."
            ),
            font=("Arial", 14),
            bg="white",
            justify="center"
        )
        texte.pack(pady=10)

        boutons = tk.Frame(
            self.contenu,
            bg="white"
        )
        boutons.pack(pady=35)

        tk.Button(
            boutons,
            text="🔎 Rechercher un tailleur",
            command=self.rechercher,
            font=("Arial", 14, "bold"),
            bg="#006B3F",
            fg="white",
            padx=25,
            pady=15
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            boutons,
            text="🧵 Espace Tailleur",
            command=self.espace_tailleur,
            font=("Arial", 14, "bold"),
            bg="#F2C500",
            fg="black",
            padx=25,
            pady=15
        ).grid(row=0, column=1, padx=10)

        # Statistiques
        db = connexion()
        cur = db.cursor()

        cur.execute("SELECT COUNT(*) FROM tailleurs")
        nb_tailleurs = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM commandes")
        nb_commandes = cur.fetchone()[0]

        db.close()

        stats = tk.Frame(
            self.contenu,
            bg="white"
        )
        stats.pack(pady=40)

        self.carte_stat(
            stats,
            "🧵",
            "TAILLEURS",
            nb_tailleurs,
            0
        )

        self.carte_stat(
            stats,
            "📦",
            "COMMANDES",
            nb_commandes,
            1
        )


    def carte_stat(self, parent, emoji, titre, nombre, colonne):

        cadre = tk.Frame(
            parent,
            bg="#f5f5f5",
            width=200,
            height=120
        )

        cadre.grid(
            row=0,
            column=colonne,
            padx=20
        )

        cadre.pack_propagate(False)

        tk.Label(
            cadre,
            text=emoji,
            font=("Arial", 25),
            bg="#f5f5f5"
        ).pack()

        tk.Label(
            cadre,
            text=f"{nombre} {titre}",
            font=("Arial", 12, "bold"),
            bg="#f5f5f5"
        ).pack()


    # ========================================================
    # RECHERCHE TAILLEURS
    # ========================================================

    def rechercher(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="🔎 Rechercher un tailleur",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        recherche_frame = tk.Frame(
            self.contenu,
            bg="white"
        )
        recherche_frame.pack(pady=10)

        self.recherche_var = tk.StringVar()

        champ = tk.Entry(
            recherche_frame,
            textvariable=self.recherche_var,
            width=45,
            font=("Arial", 13)
        )
        champ.pack(side="left", padx=5)

        tk.Button(
            recherche_frame,
            text="Rechercher",
            command=self.afficher_tailleurs,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=15
        ).pack(side="left")

        self.liste_tailleurs = tk.Frame(
            self.contenu,
            bg="white"
        )
        self.liste_tailleurs.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.afficher_tailleurs()


    def afficher_tailleurs(self):

        for widget in self.liste_tailleurs.winfo_children():
            widget.destroy()

        recherche = self.recherche_var.get().strip()

        db = connexion()
        cur = db.cursor()

        if recherche:

            cur.execute("""
                SELECT id, nom, telephone, ville, quartier,
                       specialite, prix, description, note
                FROM tailleurs
                WHERE nom LIKE ?
                   OR ville LIKE ?
                   OR quartier LIKE ?
                   OR specialite LIKE ?
            """, (
                f"%{recherche}%",
                f"%{recherche}%",
                f"%{recherche}%",
                f"%{recherche}%"
            ))

        else:

            cur.execute("""
                SELECT id, nom, telephone, ville, quartier,
                       specialite, prix, description, note
                FROM tailleurs
                ORDER BY note DESC
            """)

        resultats = cur.fetchall()

        db.close()

        if not resultats:

            tk.Label(
                self.liste_tailleurs,
                text="Aucun tailleur trouvé.",
                font=("Arial", 14),
                bg="white"
            ).pack(pady=30)

            return

        for tailleur in resultats:

            self.carte_tailleur(tailleur)


    def carte_tailleur(self, tailleur):

        (
            identifiant,
            nom,
            telephone,
            ville,
            quartier,
            specialite,
            prix,
            description,
            note
        ) = tailleur

        cadre = tk.Frame(
            self.liste_tailleurs,
            bg="#f4f4f4",
            bd=1,
            relief="solid"
        )

        cadre.pack(
            fill="x",
            pady=7
        )

        gauche = tk.Frame(
            cadre,
            bg="#f4f4f4"
        )
        gauche.pack(
            side="left",
            padx=15,
            pady=12
        )

        tk.Label(
            gauche,
            text="🧵",
            font=("Arial", 30),
            bg="#f4f4f4"
        ).pack()

        centre = tk.Frame(
            cadre,
            bg="#f4f4f4"
        )
        centre.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10
        )

        tk.Label(
            centre,
            text=nom,
            font=("Arial", 15, "bold"),
            bg="#f4f4f4"
        ).pack(anchor="w")

        tk.Label(
            centre,
            text=f"📍 {ville} - {quartier}",
            bg="#f4f4f4"
        ).pack(anchor="w")

        tk.Label(
            centre,
            text=f"🧵 {specialite}",
            bg="#f4f4f4"
        ).pack(anchor="w")

        tk.Label(
            centre,
            text=f"⭐ {note}/5   |   À partir de {prix:,.0f} FCFA",
            bg="#f4f4f4"
        ).pack(anchor="w")

        tk.Button(
            cadre,
            text="Voir le profil",
            command=lambda i=identifiant: self.profil_tailleur(i),
            bg="#006B3F",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=8
        ).pack(
            side="right",
            padx=15
        )


    # ========================================================
    # PROFIL TAILLEUR
    # ========================================================

    def profil_tailleur(self, tailleur_id):

        self.nettoyer()

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT *
            FROM tailleurs
            WHERE id = ?
        """, (tailleur_id,))

        tailleur = cur.fetchone()

        cur.execute("""
            SELECT nom, description, prix
            FROM modeles
            WHERE tailleur_id = ?
        """, (tailleur_id,))

        modeles = cur.fetchall()

        db.close()

        if not tailleur:
            return

        (
            identifiant,
            nom,
            telephone,
            ville,
            quartier,
            specialite,
            prix,
            description,
            note
        ) = tailleur

        tk.Label(
            self.contenu,
            text=f"🧵 {nom}",
            font=("Arial", 25, "bold"),
            bg="white"
        ).pack(pady=20)

        tk.Label(
            self.contenu,
            text=f"📍 {ville} - {quartier}",
            font=("Arial", 12),
            bg="white"
        ).pack()

        tk.Label(
            self.contenu,
            text=f"📞 {telephone}",
            font=("Arial", 12),
            bg="white"
        ).pack()

        tk.Label(
            self.contenu,
            text=f"⭐ {note}/5",
            font=("Arial", 13, "bold"),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            self.contenu,
            text=description,
            font=("Arial", 12),
            bg="white",
            wraplength=700
        ).pack(pady=10)

        tk.Label(
            self.contenu,
            text=f"Prix à partir de : {prix:,.0f} FCFA",
            font=("Arial", 13, "bold"),
            bg="white"
        ).pack()

        tk.Label(
            self.contenu,
            text="📸 MODÈLES",
            font=("Arial", 18, "bold"),
            bg="white"
        ).pack(pady=20)

        if not modeles:

            tk.Label(
                self.contenu,
                text="Aucun modèle ajouté pour le moment.",
                bg="white"
            ).pack()

        else:

            for modele in modeles:

                cadre = tk.Frame(
                    self.contenu,
                    bg="#f4f4f4",
                    bd=1,
                    relief="solid"
                )

                cadre.pack(
                    fill="x",
                    padx=50,
                    pady=5
                )

                tk.Label(
                    cadre,
                    text=f"🧥 {modele[0]}",
                    font=("Arial", 12, "bold"),
                    bg="#f4f4f4"
                ).pack(side="left", padx=10)

                tk.Label(
                    cadre,
                    text=f"{modele[2]:,.0f} FCFA",
                    bg="#f4f4f4"
                ).pack(side="right", padx=10)

        tk.Button(
            self.contenu,
            text="✅ CHOISIR CE TAILLEUR",
            command=lambda: self.creer_commande(tailleur_id),
            bg="#006B3F",
            fg="white",
            font=("Arial", 14, "bold"),
            padx=25,
            pady=12
        ).pack(pady=25)


    # ========================================================
    # COMMANDER
    # ========================================================

    def creer_commande(self, tailleur_id):

        db = connexion()
        cur = db.cursor()

        cur.execute(
            "SELECT nom, prix FROM tailleurs WHERE id=?",
            (tailleur_id,)
        )

        tailleur = cur.fetchone()

        db.close()

        if not tailleur:
            return

        fenetre = tk.Toplevel(self.root)
        fenetre.title("Nouvelle commande")
        fenetre.geometry("450x400")

        tk.Label(
            fenetre,
            text="📦 Nouvelle commande",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tk.Label(
            fenetre,
            text=f"Tailleur : {tailleur[0]}"
        ).pack()

        tk.Label(
            fenetre,
            text="Nom du vêtement"
        ).pack(pady=(20, 5))

        modele = tk.Entry(
            fenetre,
            width=40
        )
        modele.pack()

        tk.Label(
            fenetre,
            text="Prix"
        ).pack(pady=(15, 5))

        prix = tk.Entry(
            fenetre,
            width=40
        )
        prix.insert(0, str(tailleur[1]))
        prix.pack()

        def enregistrer():

            nom_modele = modele.get().strip()

            try:
                montant = float(prix.get())
            except:
                messagebox.showerror(
                    "Erreur",
                    "Le prix est incorrect."
                )
                return

            if not nom_modele:
                messagebox.showerror(
                    "Erreur",
                    "Entrez le nom du vêtement."
                )
                return

            db = connexion()
            cur = db.cursor()

            cur.execute("""
                INSERT INTO commandes
                (utilisateur_id, tailleur_id, modele, prix, statut, date)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                1,
                tailleur_id,
                nom_modele,
                montant,
                "En attente",
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ))

            db.commit()
            db.close()

            fenetre.destroy()

            messagebox.showinfo(
                "Commande",
                "Votre commande a été enregistrée avec succès."
            )

            self.mon_compte()

        tk.Button(
            fenetre,
            text="Enregistrer la commande",
            command=enregistrer,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).pack(pady=30)


    # ========================================================
    # MON COMPTE
    # ========================================================

    def mon_compte(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="👤 Mon compte",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=25)

        boutons = [
            ("👤 Mes informations", self.mes_informations),
            ("📏 Mes mesures", self.mes_mesures),
            ("📦 Mes commandes", self.mes_commandes),
            ("💳 Mes paiements", self.paiement),
            ("🧾 Mes reçus", self.recus),
            ("💰 Mes remboursements", self.remboursements)
        ]

        cadre = tk.Frame(
            self.contenu,
            bg="white"
        )
        cadre.pack()

        for i, (texte, commande) in enumerate(boutons):

            tk.Button(
                cadre,
                text=texte,
                command=commande,
                font=("Arial", 12, "bold"),
                width=25,
                pady=12
            ).grid(
                row=i // 2,
                column=i % 2,
                padx=10,
                pady=10
            )


    # ========================================================
    # INFORMATIONS
    # ========================================================

    def mes_informations(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="👤 Mes informations",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=25)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT nom, telephone, email, role
            FROM utilisateurs
            WHERE id=1
        """)

        utilisateur = cur.fetchone()

        if not utilisateur:

            cur.execute("""
                INSERT INTO utilisateurs
                (nom, telephone, email, role)
                VALUES (?, ?, ?, ?)
            """, (
                "Client Mali",
                "",
                "",
                "client"
            ))

            db.commit()

            utilisateur = (
                "Client Mali",
                "",
                "",
                "client"
            )

        db.close()

        for nom, valeur in zip(
            ["Nom", "Téléphone", "Email", "Rôle"],
            utilisateur
        ):

            tk.Label(
                self.contenu,
                text=f"{nom} : {valeur}",
                font=("Arial", 13),
                bg="white"
            ).pack(
                anchor="w",
                padx=100,
                pady=7
            )


    # ========================================================
    # MES MESURES
    # ========================================================

    def mes_mesures(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📏 Mes mesures",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        champs = [
            ("Poitrine", "poitrine"),
            ("Taille", "taille"),
            ("Hanches", "hanches"),
            ("Longueur", "longueur"),
            ("Épaule", "epaule"),
            ("Manche", "manche")
        ]

        entries = {}

        cadre = tk.Frame(
            self.contenu,
            bg="white"
        )
        cadre.pack()

        for i, (nom, cle) in enumerate(champs):

            tk.Label(
                cadre,
                text=nom,
                bg="white",
                font=("Arial", 12)
            ).grid(
                row=i,
                column=0,
                padx=10,
                pady=7
            )

            entry = tk.Entry(
                cadre,
                width=25
            )

            entry.grid(
                row=i,
                column=1,
                pady=7
            )

            entries[cle] = entry

        def enregistrer():

            valeurs = []

            try:
                for cle in entries:
                    valeurs.append(float(entries[cle].get()))
            except:
                messagebox.showerror(
                    "Erreur",
                    "Toutes les mesures doivent être numériques."
                )
                return

            db = connexion()
            cur = db.cursor()

            cur.execute(
                "DELETE FROM mesures WHERE utilisateur_id=1"
            )

            cur.execute("""
                INSERT INTO mesures
                (utilisateur_id, poitrine, taille, hanches,
                 longueur, epaule, manche)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                1,
                *valeurs
            ))

            db.commit()
            db.close()

            messagebox.showinfo(
                "Mesures",
                "Vos mesures ont été enregistrées."
            )

        tk.Button(
            self.contenu,
            text="💾 Enregistrer",
            command=enregistrer,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10
        ).pack(pady=20)


    # ========================================================
    # COMMANDES
    # ========================================================

    def mes_commandes(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📦 Mes commandes",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT commandes.id,
                   tailleurs.nom,
                   commandes.modele,
                   commandes.prix,
                   commandes.statut,
                   commandes.date
            FROM commandes
            LEFT JOIN tailleurs
            ON commandes.tailleur_id = tailleurs.id
            WHERE commandes.utilisateur_id=1
            ORDER BY commandes.id DESC
        """)

        commandes = cur.fetchall()
        db.close()

        tableau = ttk.Treeview(
            self.contenu,
            columns=(
                "id",
                "tailleur",
                "modele",
                "prix",
                "statut",
                "date"
            ),
            show="headings"
        )

        titres = [
            ("id", "ID"),
            ("tailleur", "Tailleur"),
            ("modele", "Modèle"),
            ("prix", "Prix"),
            ("statut", "Statut"),
            ("date", "Date")
        ]

        for colonne, texte in titres:
            tableau.heading(
                colonne,
                text=texte
            )

        tableau.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        for commande in commandes:
            tableau.insert(
                "",
                "end",
                values=commande
            )


    # ========================================================
    # ESPACE TAILLEUR
    # ========================================================

    def espace_tailleur(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="🧵 Espace Tailleur",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=25)

        boutons = [
            ("🧵 Mon profil", self.profil_tailleur_admin),
            ("📸 Mes modèles", self.modeles_tailleur),
            ("➕ Ajouter une photo", self.ajouter_modele),
            ("👥 Mes clients", self.clients_tailleur),
            ("📦 Mes commandes", self.commandes_tailleur),
            ("📏 Mes mesures clients", self.mesures_clients),
            ("✅ Vêtements terminés", self.vetements_termines)
        ]

        cadre = tk.Frame(
            self.contenu,
            bg="white"
        )
        cadre.pack()

        for i, (texte, commande) in enumerate(boutons):

            tk.Button(
                cadre,
                text=texte,
                command=commande,
                width=28,
                font=("Arial", 11, "bold"),
                pady=12
            ).grid(
                row=i // 2,
                column=i % 2,
                padx=10,
                pady=10
            )


    # ========================================================
    # PROFIL TAILLEUR ADMIN
    # ========================================================

    def profil_tailleur_admin(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="🧵 Mon profil tailleur",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        champs = [
            ("Nom", "nom"),
            ("Téléphone", "telephone"),
            ("Ville", "ville"),
            ("Quartier", "quartier"),
            ("Spécialité", "specialite"),
            ("Prix minimum", "prix"),
            ("Description", "description")
        ]

        entries = {}

        cadre = tk.Frame(
            self.contenu,
            bg="white"
        )
        cadre.pack()

        for i, (nom, cle) in enumerate(champs):

            tk.Label(
                cadre,
                text=nom,
                bg="white"
            ).grid(
                row=i,
                column=0,
                padx=10,
                pady=6,
                sticky="e"
            )

            entry = tk.Entry(
                cadre,
                width=40
            )

            entry.grid(
                row=i,
                column=1,
                pady=6
            )

            entries[cle] = entry

        def enregistrer():

            valeurs = [
                entries[x].get()
                for _, x in champs
            ]

            db = connexion()
            cur = db.cursor()

            cur.execute("""
                UPDATE tailleurs
                SET nom=?,
                    telephone=?,
                    ville=?,
                    quartier=?,
                    specialite=?,
                    prix=?,
                    description=?
                WHERE id=1
            """, valeurs)

            db.commit()
            db.close()

            messagebox.showinfo(
                "Profil",
                "Profil mis à jour."
            )

        tk.Button(
            self.contenu,
            text="💾 Enregistrer",
            command=enregistrer,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10
        ).pack(pady=20)


    # ========================================================
    # MODÈLES
    # ========================================================

    def modeles_tailleur(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📸 Mes modèles",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT nom, description, prix, photo
            FROM modeles
            WHERE tailleur_id=1
        """)

        modeles = cur.fetchall()
        db.close()

        if not modeles:

            tk.Label(
                self.contenu,
                text="Aucun modèle."
            ).pack()

            return

        for modele in modeles:

            tk.Label(
                self.contenu,
                text=f"🧥 {modele[0]} - {modele[2]:,.0f} FCFA",
                font=("Arial", 13, "bold"),
                bg="white"
            ).pack(pady=5)


    def ajouter_modele(self):

        fenetre = tk.Toplevel(self.root)
        fenetre.title("Ajouter un modèle")
        fenetre.geometry("450x400")

        tk.Label(
            fenetre,
            text="➕ Ajouter un modèle",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tk.Label(
            fenetre,
            text="Nom du modèle"
        ).pack()

        nom = tk.Entry(
            fenetre,
            width=40
        )
        nom.pack(pady=5)

        tk.Label(
            fenetre,
            text="Description"
        ).pack()

        description = tk.Entry(
            fenetre,
            width=40
        )
        description.pack(pady=5)

        tk.Label(
            fenetre,
            text="Prix"
        ).pack()

        prix = tk.Entry(
            fenetre,
            width=40
        )
        prix.pack(pady=5)

        tk.Label(
            fenetre,
            text="Nom du fichier photo (facultatif)"
        ).pack()

        photo = tk.Entry(
            fenetre,
            width=40
        )
        photo.pack(pady=5)

        def enregistrer():

            try:
                montant = float(prix.get())
            except:
                messagebox.showerror(
                    "Erreur",
                    "Prix incorrect."
                )
                return

            db = connexion()
            cur = db.cursor()

            cur.execute("""
                INSERT INTO modeles
                (tailleur_id, nom, description, prix, photo)
                VALUES (?, ?, ?, ?, ?)
            """, (
                1,
                nom.get(),
                description.get(),
                montant,
                photo.get()
            ))

            db.commit()
            db.close()

            fenetre.destroy()

            messagebox.showinfo(
                "Modèle",
                "Modèle ajouté."
            )

        tk.Button(
            fenetre,
            text="Ajouter",
            command=enregistrer,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).pack(pady=20)


    # ========================================================
    # CLIENTS
    # ========================================================

    def clients_tailleur(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="👥 Mes clients",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT DISTINCT utilisateurs.nom,
                            utilisateurs.telephone
            FROM utilisateurs
            JOIN commandes
            ON utilisateurs.id=commandes.utilisateur_id
            WHERE commandes.tailleur_id=1
        """)

        clients = cur.fetchall()
        db.close()

        for client in clients:

            tk.Label(
                self.contenu,
                text=f"👤 {client[0]}   📞 {client[1]}",
                font=("Arial", 13),
                bg="white"
            ).pack(
                anchor="w",
                padx=100,
                pady=5
            )


    # ========================================================
    # COMMANDES TAILLEUR
    # ========================================================

    def commandes_tailleur(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📦 Mes commandes",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT id, modele, prix, statut, date
            FROM commandes
            WHERE tailleur_id=1
            ORDER BY id DESC
        """)

        commandes = cur.fetchall()
        db.close()

        for commande in commandes:

            tk.Label(
                self.contenu,
                text=(
                    f"Commande #{commande[0]} | "
                    f"{commande[1]} | "
                    f"{commande[2]:,.0f} FCFA | "
                    f"{commande[3]}"
                ),
                font=("Arial", 12),
                bg="white"
            ).pack(
                anchor="w",
                padx=50,
                pady=6
            )


    # ========================================================
    # MESURES CLIENTS
    # ========================================================

    def mesures_clients(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📏 Mes mesures clients",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT utilisateurs.nom,
                   mesures.poitrine,
                   mesures.taille,
                   mesures.hanches,
                   mesures.longueur,
                   mesures.epaule,
                   mesures.manche
            FROM mesures
            JOIN utilisateurs
            ON mesures.utilisateur_id=utilisateurs.id
        """)

        mesures = cur.fetchall()
        db.close()

        for m in mesures:

            texte = (
                f"👤 {m[0]} | "
                f"Poitrine: {m[1]} | "
                f"Taille: {m[2]} | "
                f"Hanches: {m[3]} | "
                f"Longueur: {m[4]} | "
                f"Épaule: {m[5]} | "
                f"Manche: {m[6]}"
            )

            tk.Label(
                self.contenu,
                text=texte,
                bg="white",
                font=("Arial", 10)
            ).pack(
                anchor="w",
                padx=20,
                pady=5
            )


    # ========================================================
    # VÊTEMENTS TERMINÉS
    # ========================================================

    def vetements_termines(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="✅ Vêtements terminés",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=30)

        tk.Label(
            self.contenu,
            text="Les commandes terminées apparaîtront ici.",
            font=("Arial", 13),
            bg="white"
        ).pack()


    # ========================================================
    # PAIEMENT
    # ========================================================

    def paiement(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="💳 Paiement",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=25)

        moyens = [
            ("🟠 Orange Money", "Orange Money"),
            ("💳 Mastercard", "Mastercard"),
            ("🔵 Moov Money", "Moov Money"),
            ("🟡 Sama Money", "Sama Money"),
            ("🟣 Weve", "Weve")
        ]

        for texte, moyen in moyens:

            tk.Button(
                self.contenu,
                text=texte,
                command=lambda m=moyen: self.effectuer_paiement(m),
                font=("Arial", 13, "bold"),
                width=30,
                pady=12
            ).pack(pady=6)


    def effectuer_paiement(self, moyen):

        fenetre = tk.Toplevel(self.root)
        fenetre.title("Paiement")
        fenetre.geometry("400x300")

        tk.Label(
            fenetre,
            text=f"💳 {moyen}",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        tk.Label(
            fenetre,
            text="Montant en FCFA"
        ).pack()

        montant = tk.Entry(
            fenetre,
            width=30
        )
        montant.pack(pady=10)

        def payer():

            try:
                valeur = float(montant.get())
            except:
                messagebox.showerror(
                    "Erreur",
                    "Montant incorrect."
                )
                return

            db = connexion()
            cur = db.cursor()

            date = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            cur.execute("""
                INSERT INTO paiements
                (commande_id, moyen, montant, statut, date)
                VALUES (?, ?, ?, ?, ?)
            """, (
                None,
                moyen,
                valeur,
                "En attente",
                date
            ))

            paiement_id = cur.lastrowid

            numero = "REC-" + datetime.now().strftime(
                "%Y%m%d%H%M%S"
            )

            cur.execute("""
                INSERT INTO recus
                (paiement_id, numero, montant, moyen, date)
                VALUES (?, ?, ?, ?, ?)
            """, (
                paiement_id,
                numero,
                valeur,
                moyen,
                date
            ))

            db.commit()
            db.close()

            fenetre.destroy()

            messagebox.showinfo(
                "Paiement",
                f"Paiement enregistré.\n\n"
                f"Moyen : {moyen}\n"
                f"Montant : {valeur:,.0f} FCFA\n"
                f"Statut : En attente\n\n"
                f"Reçu : {numero}"
            )

        tk.Button(
            fenetre,
            text="Continuer",
            command=payer,
            bg="#006B3F",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10
        ).pack(pady=20)


    # ========================================================
    # REÇUS
    # ========================================================

    def recus(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="🧾 Historique permanent des reçus",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT numero, montant, moyen, date
            FROM recus
            ORDER BY id DESC
        """)

        recus = cur.fetchall()
        db.close()

        if not recus:

            tk.Label(
                self.contenu,
                text="Aucun reçu disponible.",
                bg="white"
            ).pack(pady=30)

            return

        tableau = ttk.Treeview(
            self.contenu,
            columns=(
                "numero",
                "montant",
                "moyen",
                "date"
            ),
            show="headings"
        )

        tableau.heading(
            "numero",
            text="N° Reçu"
        )

        tableau.heading(
            "montant",
            text="Montant"
        )

        tableau.heading(
            "moyen",
            text="Paiement"
        )

        tableau.heading(
            "date",
            text="Date"
        )

        tableau.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        for recu in recus:

            tableau.insert(
                "",
                "end",
                values=(
                    recu[0],
                    f"{recu[1]:,.0f} FCFA",
                    recu[2],
                    recu[3]
                )
            )


    # ========================================================
    # REMBOURSEMENTS
    # ========================================================

    def remboursements(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="💰 Mes remboursements",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=30)

        tk.Label(
            self.contenu,
            text="Aucun remboursement pour le moment.",
            font=("Arial", 13),
            bg="white"
        ).pack()


    # ========================================================
    # ADMINISTRATION
    # ========================================================

    def administration(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="⚙️ Administration",
            font=("Arial", 24, "bold"),
            bg="white"
        ).pack(pady=25)

        boutons = [
            ("👤 Utilisateurs", self.admin_utilisateurs),
            ("🧵 Tailleurs", self.admin_tailleurs),
            ("📦 Commandes", self.admin_commandes),
            ("💳 Paiements", self.admin_paiements),
            ("💰 Remboursements", self.remboursements),
            ("📊 Statistiques", self.admin_stats)
        ]

        for texte, commande in boutons:

            tk.Button(
                self.contenu,
                text=texte,
                command=commande,
                width=30,
                font=("Arial", 12, "bold"),
                pady=10
            ).pack(pady=5)


    # ========================================================
    # ADMIN UTILISATEURS
    # ========================================================

    def admin_utilisateurs(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="👤 Utilisateurs",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT id, nom, telephone, email, role
            FROM utilisateurs
        """)

        resultats = cur.fetchall()
        db.close()

        self.creer_tableau(
            ("ID", "Nom", "Téléphone", "Email", "Rôle"),
            resultats
        )


    # ========================================================
    # ADMIN TAILLEURS
    # ========================================================

    def admin_tailleurs(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="🧵 Tailleurs",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT id, nom, telephone, ville,
                   quartier, specialite, note
            FROM tailleurs
        """)

        resultats = cur.fetchall()
        db.close()

        self.creer_tableau(
            (
                "ID",
                "Nom",
                "Téléphone",
                "Ville",
                "Quartier",
                "Spécialité",
                "Note"
            ),
            resultats
        )


    # ========================================================
    # ADMIN COMMANDES
    # ========================================================

    def admin_commandes(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📦 Toutes les commandes",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT id,
                   utilisateur_id,
                   tailleur_id,
                   modele,
                   prix,
                   statut,
                   date
            FROM commandes
        """)

        resultats = cur.fetchall()
        db.close()

        self.creer_tableau(
            (
                "ID",
                "Client",
                "Tailleur",
                "Modèle",
                "Prix",
                "Statut",
                "Date"
            ),
            resultats
        )


    # ========================================================
    # ADMIN PAIEMENTS
    # ========================================================

    def admin_paiements(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="💳 Paiements",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=20)

        db = connexion()
        cur = db.cursor()

        cur.execute("""
            SELECT id,
                   commande_id,
                   moyen,
                   montant,
                   statut,
                   date
            FROM paiements
            ORDER BY id DESC
        """)

        resultats = cur.fetchall()
        db.close()

        self.creer_tableau(
            (
                "ID",
                "Commande",
                "Moyen",
                "Montant",
                "Statut",
                "Date"
            ),
            resultats
        )


    # ========================================================
    # STATISTIQUES
    # ========================================================

    def admin_stats(self):

        self.nettoyer()

        tk.Label(
            self.contenu,
            text="📊 Statistiques",
            font=("Arial", 22, "bold"),
            bg="white"
        ).pack(pady=25)

        db = connexion()
        cur = db.cursor()

        cur.execute(
            "SELECT COUNT(*) FROM utilisateurs"
        )
        utilisateurs = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM tailleurs"
        )
        tailleurs = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM commandes"
        )
        commandes = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM paiements"
        )
        paiements = cur.fetchone()[0]

        cur.execute(
            "SELECT COALESCE(SUM(montant),0) FROM paiements"
        )
        chiffre = cur.fetchone()[0]

        db.close()

        statistiques = [
            ("👤 Utilisateurs", utilisateurs),
            ("🧵 Tailleurs", tailleurs),
            ("📦 Commandes", commandes),
            ("💳 Paiements", paiements),
            ("💰 Total paiements", f"{chiffre:,.0f} FCFA")
        ]

        for nom, valeur in statistiques:

            tk.Label(
                self.contenu,
                text=f"{nom} : {valeur}",
                font=("Arial", 15, "bold"),
                bg="white"
            ).pack(
                anchor="w",
                padx=150,
                pady=8
            )


    # ========================================================
    # TABLEAU
    # ========================================================

    def creer_tableau(self, colonnes, donnees):

        tableau = ttk.Treeview(
            self.contenu,
            columns=colonnes,
            show="headings"
        )

        for colonne in colonnes:

            tableau.heading(
                colonne,
                text=colonne
            )

            tableau.column(
                colonne,
                width=120
            )

        tableau.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        for ligne in donnees:

            tableau.insert(
                "",
                "end",
                values=ligne
            )


# ============================================================
# DÉMARRAGE
# ============================================================

if __name__ == "__main__":

    initialiser_base()

    root = tk.Tk()

    application = MaliTailleurs(root)

    root.mainloop()
