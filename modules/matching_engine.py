import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_housing(student_profile, df_hosts):
    """
    student_profile: dict (budget, preferences)
    df_hosts: DataFrame des logements
    """
    
    # 1. Filtrage par budget (Règle métier)
    # On autorise un léger dépassement (10%)
    affordable_hosts = df_hosts[df_hosts['price_per_month'] * 30 <= student_profile['budget_max'] * 1.1].copy()
    
    if affordable_hosts.empty:
        return pd.DataFrame() # Aucun résultat

    # 2. Matching IA basé sur le texte (Vibe vs Preferences)
    # On crée un corpus textuel
    affordable_hosts['features_text'] = affordable_hosts['vibes'] + " " + affordable_hosts['amenities']
    student_text = student_profile['preferences'] + " " + student_profile['description']
    
    """
    # Vectorisation
    vectorizer = TfidfVectorizer()
    # On combine le texte de l'étudiant avec celui des hôtes pour créer le vocabulaire
    all_texts = [student_text] + affordable_hosts['features_text'].tolist()
    tfidf_matrix = vectorizer.fit_transform(all_texts)
    
    # Calcul de similarité (Ligne 0 est l'étudiant, le reste sont les hôtes)
    cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])

    """
    #Vectorisation
    vectorizer = TfidfVectorizer()
    host_texts = affordable_hosts['features_text'].tolist()
    all_texts = [student_text] + host_texts
    vectorizer.fit(all_texts)                 # crée le vocabulaire à partir de l'étudiant + hôtes
    student_vec = vectorizer.transform([student_text])
    host_vecs = vectorizer.transform(host_texts)

    # Calcul de similarité
    cosine_sim = cosine_similarity(student_vec, host_vecs)


    
    # Ajout du score au DataFrame
    affordable_hosts['match_score'] = (cosine_sim[0] * 100).round(1)
    
    # Tri par meilleur score
    return affordable_hosts.sort_values(by='match_score', ascending=False).head(5)