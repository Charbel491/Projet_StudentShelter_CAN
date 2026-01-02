# modules/contract_gen.py
from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'CONTRAT DE BAIL - ETUDIANT ETRANGER (CAN 2025)', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, 'Document généré par StudentShelter AI - Valable pour demande de titre de séjour', 0, 0, 'C')

def generate_contract_pdf(student_name, host_name, address, price, start_date="01/01/2025"):
    """
    Génère un PDF simple et retourne le chemin du fichier.
    """
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    body = f"""
    ENTRE LES SOUSSIGNÉS :
    
    Le BAILLEUR : M./Mme {host_name}
    ET
    Le LOCATAIRE (Étudiant) : M./Mme {student_name}
    
    IL A ÉTÉ CONVENU CE QUI SUIT :
    
    1. OBJET DU CONTRAT
    Le bailleur loue au locataire un logement situé à : 
    {address}, Maroc.
    
    2. DURÉE
    Ce contrat est conclu pour une durée temporaire liée à la période universitaire et à la CAN 2025.
    Date d'entrée : {start_date}
    
    3. LOYER
    Le loyer mensuel est fixé à la somme de {price} Dirhams (MAD), charges comprises.
    
    4. OBLIGATIONS
    Le locataire s'engage à respecter la tranquillité du voisinage (sauf soirs de matchs du Maroc !).
    Ce document peut servir de justificatif de domicile pour les démarches administratives.
    
    
    Fait à Casablanca, le {start_date}
    
    Signature du Bailleur                     Signature du Locataire
    """
    
    pdf.multi_cell(0, 10, body)
    
    # Créer le dossier temp s'il n'existe pas
    if not os.path.exists("temp"):
        os.makedirs("temp")
        
    filename = f"temp/Bail_{student_name.replace(' ', '_')}.pdf"
    pdf.output(filename)
    return filename