import pandas as pd
import random
from datetime import datetime, timedelta
import os

def generate_sales_data(date):
    """Génère un fichier CSV de ventes pour une date donnée"""
    products = ['Laptop', 'Souris', 'Clavier', 'Écran', 'Casque', 'Webcam', 'Disque dur']
    cities = ['Paris', 'Lyon', 'Marseille', 'Bordeaux', 'Lille', 'Toulouse', 'Nice']
    
    data = []
    nb_ventes = random.randint(30, 150)
    
    for _ in range(nb_ventes):
        quantity = random.randint(1, 5)
        price = round(random.uniform(15, 1200), 2)
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'product': random.choice(products),
            'quantity': quantity,
            'price': price,
            'total_amount': round(quantity * price, 2),
            'customer_city': random.choice(cities),
            'payment_method': random.choice(['CB', 'PayPal', 'Virement'])
        })
    
    df = pd.DataFrame(data)
    
    # Créer le dossier raw s'il n'existe pas
    os.makedirs('data/raw', exist_ok=True)
    
    # Sauvegarder le fichier
    filename = f'data/raw/sales_{date.strftime("%Y%m%d")}.csv'
    df.to_csv(filename, index=False)
    print(f"✓ Généré : {filename} ({nb_ventes} ventes)")
    
    return df

def generate_historical_data(days=30):
    """Génère plusieurs jours de données historiques"""
    start_date = datetime(2024, 1, 1)
    
    for i in range(days):
        date = start_date + timedelta(days=i)
        generate_sales_data(date)
    
    print(f"\n✅ {days} jours de données générés dans le dossier data/raw/")

if __name__ == "__main__":
    generate_historical_data(30)