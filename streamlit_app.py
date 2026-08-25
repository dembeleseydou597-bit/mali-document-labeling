import streamlit as st
import json
from PIL import Image

st.set_page_config(page_title="Mali Data Labeling Tool", layout="wide", page_icon="🇲🇱")
st.title("🎯 Outil de Labellisation et Contrôle Qualité de Documents")
st.write("Développé pour la digitalisation des entreprises au Mali.")

if "annotations" not in st.session_state:
    st.session_state.annotations = {}

st.header("1. Charger les documents (Max 10 photos/PDF)")
uploaded_files = st.file_uploader("Glissez vos fichiers ici", type=["png", "jpg", "jpeg", "pdf"], accept_multiple_files=True)

if uploaded_files:
    files_to_process = uploaded_files[:10]
    st.info(f"📁 {len(files_to_process)} document(s) chargé(s) avec succès.")
    file_names = [f.name for f in files_to_process]
    selected_file_name = st.selectbox("Sélectionnez le document à réviser :", file_names)
    selected_file = next(f for f in files_to_process if f.name == selected_file_name)
    
    col1, col2 = st.columns()
    with col1:
        st.subheader("👁️ Aperçu du document")
        try:
            image = Image.open(selected_file)
            st.image(image, use_container_width=True)
        except:
            st.error("Impossible d'afficher l'aperçu.")

    with col2:
        st.subheader("📝 Formulaire d'annotation")
        with st.form(key=f"form_{selected_file_name}"):
            doc_type = st.selectbox("Type de document :", ["Facture", "Reçu / Ticket", "Contrat", "Formulaire administratif", "Autre"])
            lang = st.selectbox("Langue du document :", ["Français", "Anglais", "Bambara", "Autre"])
            
            st.write("**Labels à activer :**")
            c1, c2, c3 = st.columns(3)
            label_entreprise = c1.checkbox("Entreprise", value=True)
            label_date = c2.checkbox("Date")
            label_montant = c3.checkbox("Montant / Total")
            
            custom_labels = st.text_input("Labels personnalisés (séparés par une virgule) :")
            doc_text = st.text_area("Texte / Contenu principal du document :")
            
            st.divider()
            st.write("**3. Contrôle qualité**")
            accuracy = st.select_slider("Précision de l'IA :", options=["Mauvais", "Moyen", "Bon", "Excellent"], value="Excellent")
            usability = st.select_slider("Facilité de correction :", options=["Difficile", "Normal", "Facile", "Très facile"], value="Très facile")
            time_spent = st.number_input("Temps estimé (en secondes) :", min_value=0, value=30)
            feedback = st.text_input("Corrections / Feedback :", value="All automatic labels were accurate and correctly placed.")
            
            submit_button = st.form_submit_button(label="💾 Sauvegarder ce document")
            if submit_button:
                labels_list = []
                if label_entreprise: labels_list.append("entreprise")
                if label_date: labels_list.append("date")
                if label_montant: labels_list.append("montant")
                if custom_labels: labels_list.extend([l.strip() for l in custom_labels.split(",")])

                st.session_state.annotations[selected_file_name] = {
                    "name": selected_file_name, "type": doc_type, "lang": lang, "labels": labels_list,
                    "content": doc_text, "accuracy": accuracy, "usability": usability, "time": time_spent, "feedback": feedback
                }
                st.success(f"Enregistré !")

    st.divider()
    st.header("📊 Résumé du lot et Exportation")
    total_files = len(files_to_process)
    reviewed_files = len(st.session_state.annotations)
    st.metric(label="Progression du traitement", value=f"{reviewed_files} / {total_files} révisés")
    
    if reviewed_files > 0:
        json_data = json.dumps(list(st.session_state.annotations.values()), indent=4, ensure_ascii=False)
        st.download_button(label="📥 EXPORTER EN FORMAT JSON", data=json_data, file_name="annotations_mali_digital.json", mime="application/json")
    else:
        st.warning("Veuillez remplir et sauvegarder au moins un document pour activer l'exportation.")
else:
    st.info("👋 Bienvenue ! Veuillez charger vos premières images.")
