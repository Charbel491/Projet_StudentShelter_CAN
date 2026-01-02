import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Import des modules que nous avons créés
from modules.ui import setup_page, display_header
from modules.matching_engine import recommend_housing
from modules.contract_gen import generate_contract_pdf

# 1. Configuration de la page
setup_page()
display_header()

# 2. Chargement des données
# On utilise @st.cache_data pour ne pas recharger le CSV à chaque clic (plus rapide)
@st.cache_data
def load_data():
    if not os.path.exists('data/hosts.csv'):
        st.error("Le fichier data/hosts.csv est introuvable. Lancez 'python generate_data.py' d'abord.")
        return pd.DataFrame()
    return pd.read_csv('data/hosts.csv')

df_hosts = load_data()

# 3. Sidebar : Profil de l'étudiant
st.sidebar.header("👤 Mon Profil Étudiant")

# On simule un formulaire pour l'utilisateur
student_name = st.sidebar.text_input("Nom & Prénom", "Karim Diop")
university = st.sidebar.selectbox("Université / École", ["ENSAM", "UM6P", "UIR", "FST", "ENCG"])
budget = st.sidebar.slider("Budget Max (DH)", 1000, 10000, 3500)
vibe_pref = st.sidebar.selectbox("Ambiance recherchée", ["Calme (Révisions)", "Animé (Rencontres)", "Fanzone (Festif)"])
desc = st.sidebar.text_area("Description courte", "J'aime le foot mais je veux du calme pour dormir.")

# Bouton de recherche
if st.sidebar.button("🔍 Trouver mon logement"):
    
    # Création du dictionnaire profil pour l'algo
    student_profile = {
        'budget_max': budget,
        'preferences': vibe_pref,
        'description': desc
    }
    
    # ---------------------------------------------------------
    # C'est ICI que l'erreur est corrigée :
    # On crée la variable 'recommendations' en appelant l'IA
    # ---------------------------------------------------------
    with st.spinner("L'IA analyse les compatibilités..."):
        recommendations = recommend_housing(student_profile, df_hosts)
    
    # 4. Affichage des résultats
    if recommendations.empty:
        st.warning("Aucun logement trouvé dans ce budget. Essayez d'augmenter un peu votre budget !")
    else:
        st.success(f"🎉 {len(recommendations)} logements correspondent à votre profil !")
        
        # --- BLOC CARTE (Le code qui posait problème) ---
        st.subheader("📍 Localisation des offres vs Stades")
        
        # On vérifie que la variable existe bien avant de l'utiliser
        fig = px.scatter_mapbox(
            recommendations, 
            lat="lat", 
            lon="lon", 
            color="match_score", 
            size="match_score",
            hover_name="quartier",
            hover_data=["price_per_month", "amenities"],
            color_continuous_scale="RdYlGn", # Rouge vers Vert
            zoom=11, 
            height=400,
            size_max=15
        )
        fig.update_layout(mapbox_style="open-street-map")
        st.plotly_chart(fig, use_container_width=True)
        # ------------------------------------------------
        
        # --- BLOC LISTE DÉTAILLÉE ---
        st.subheader("🏠 Liste des recommandations")
        
        for index, row in recommendations.iterrows():
            with st.container():
                # On crée un design style "Carte"
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    st.markdown(f"### {row['quartier']} - {row['vibes']}")
                    st.markdown(f"**Hôte :** {row['host_name']} | **Distance Stade :** {row['distance_stade_km']} km")
                    st.markdown(f"*{row['amenities']}*")
                    st.progress(int(row['match_score']), text=f"Match IA : {row['match_score']}%")
                
                with col2:
                    st.metric(label="Prix / Nuit", value=f"{int(row['price_per_month'])} DH")
                    
                    # Bouton unique pour chaque logement
                    if st.button(f"📄 Générer Bail", key=f"btn_{index}"):
                        file_path = generate_contract_pdf(
                            student_name=student_name,
                            host_name=row['host_name'],
                            address=f"{row['quartier']}, Casablanca",
                            price=row['price_per_month'] * 30 # Prix mensuel estimé
                        )
                        
                        # Lire le fichier pour permettre le téléchargement
                        with open(file_path, "rb") as pdf_file:
                            pdf_bytes = pdf_file.read()
                            
                        st.download_button(
                            label="⬇️ Télécharger PDF",
                            data=pdf_bytes,
                            file_name="Contrat_Bail_CAN2025.pdf",
                            mime="application/pdf"
                        )
                
                st.divider()

else:
    # Message d'accueil si on n'a pas encore cliqué
    st.info("👈 Remplissez votre profil dans la barre latérale et cliquez sur 'Trouver mon logement' pour lancer l'IA.")
    
    # Affichage de quelques stats pour décorer
    c1, c2, c3 = st.columns(3)
    c1.metric("Logements disponibles", len(df_hosts))
    c2.metric("Prix moyen / nuit", f"{int(df_hosts['price_per_month'].mean())} DH")
    c3.metric("Fanzones actives", "5")