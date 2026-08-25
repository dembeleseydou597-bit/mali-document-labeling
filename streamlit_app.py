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
            st.success("✨ Votre modèle est désormais visible par tous les visiteurs de Mali Tailleurs !")

