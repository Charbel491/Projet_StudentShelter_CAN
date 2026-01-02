# modules/ui.py
import streamlit as st

def setup_page():
    """Configure la page et le style CSS"""
    st.set_page_config(
        page_title="StudentShelter CAN 2025",
        page_icon="🏠",
        layout="wide"
    )

    # CSS personnalisé pour le look "Maroc / CAN"
    st.markdown("""
        <style>
        .main {
            background-color: #f5f5f5;
        }
        h1 {
            color: #c1272d; /* Rouge drapeau Maroc */
            text-align: center;
        }
        h2, h3 {
            color: #006233; /* Vert étoile Maroc */
        }
        .stButton>button {
            background-color: #c1272d;
            color: white;
            border-radius: 10px;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #a01f25;
            color: white;
        }
        .card {
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

def display_header():
    """Affiche l'en-tête de l'application"""
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.title("🏆 StudentShelter CAN 2025")
        st.markdown(
            "<h4 style='text-align: center;'>Logement éthique & sécurisé pour les étudiants pendant la CAN</h4>", 
            unsafe_allow_html=True
        )
        st.divider()