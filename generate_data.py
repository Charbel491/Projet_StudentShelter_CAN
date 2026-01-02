"""
Utilisation de la lirairie Faker pour générer des données factices pour les tests et le développement.
"""
import pandas as pd
from faker import Faker
import random
import numpy as np

fake = Faker('fr_FR') # Pour avoir des noms francophones/marocains simulés

def generate_students(n=100):
    data = []
    universities = ['ENSAM Meknès', 'UM6P', 'UIR', 'ENSIAS', 'ENCG', 'INPT', 'ENSAM Casablanca']
    hobbies_list = ['Football', 'Lecture', 'Gaming', 'Musique', 'Cuisine', 'Voyage', 'Calme', 'Echecs', 'Basketball']
    
    for _ in range(n):
        student = {
            'id': fake.uuid4(),
            'name': fake.name(),
            'age': random.randint(18, 26),
            'university': random.choice(universities),
            'budget_max': random.randint(1000, 2500), # En Dirhams
            'description': f"Je suis étudiant en {fake.job()}. J'aime {random.choice(hobbies_list)}.",
            'preferences': random.choice(['Calme', 'Animé', 'Non-fumeur']),
            'nationality': random.choice(['Sénégalais', 'Ivoirien', 'Marocain', 'Camerounais', 'Français', 'Togolais', 'Burkinabé', 'Malien', 'Béninois', 'Guinéen','Nigérien']),
        }
        data.append(student)
    return pd.DataFrame(data)

def generate_hosts(n=50):
    data = []
    quartiers_casa = ['Maarif', 'Sidi Bernoussi', 'Hay Mohammadi', 'Bourgogne', 'Oulfa', 'Oasis', 'Ain Sebaa', 'Anfa', 'Sidi Moumen', 'Derb Sultan']
    
    for _ in range(n):
        quartier = random.choice(quartiers_casa)
        base_price = random.randint(100, 500) # Prix par nuit
        
        # Simulation : plus c'est proche du stade, plus c'est cher
        dist_stade = random.uniform(0.5, 15.0) # Km
        price_inflation = base_price + (500 / dist_stade) 
        
        host = {
            'id': fake.uuid4(),
            'host_name': fake.name(),
            'quartier': quartier,
            'distance_stade_km': round(dist_stade, 2),
            'price_per_month': round(price_inflation, 0),
            'amenities': random.choice(['Wifi, Cuisine', 'Wifi', 'TV, AC', 'Basic']),
            'vibes': random.choice(['Familial', 'Jeune', 'Fanzone à proximité', 'Calme']),
            'lat': 33.5731 + random.uniform(-0.05, 0.05), # Coord approx Casa
            'lon': -7.5898 + random.uniform(-0.05, 0.05)
        }
        data.append(host)
    return pd.DataFrame(data)

if __name__ == "__main__":
    df_students = generate_students(100)
    df_hosts = generate_hosts(25)
    df_students.to_csv('data/students.csv', index=False)
    df_hosts.to_csv('data/hosts.csv', index=False)
    print("Données générées avec succès !")