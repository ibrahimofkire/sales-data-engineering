import pandas as pd
import sqlite3
import os
from glob import glob
from datetime import datetime

def create_database():
    """Crée la base de données et les tables si elles n'existent pas"""
    conn = sqlite3.connect('data/processed/sales.db')
    cursor = conn.cursor()
    
    # Table des ventes quotidiennes agrégées
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS daily_sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            product TEXT,
            customer_city TEXT,
            quantity INTEGER,
            total_amount REAL,
            nb_transactions INTEGER
        )
    ''')
    
    # Table des métadonnées (pour suivre les fichiers traités)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS metadata (
            filename TEXT PRIMARY KEY,
            processed_date TEXT,
            rows_processed INTEGER
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Base de données initialisée")

def get_processed_files():
    """Récupère la liste des fichiers déjà traités"""
    conn = sqlite3.connect('data/processed/sales.db')
    df = pd.read_sql_query("SELECT filename FROM metadata", conn)
    conn.close()
    return set(df['filename'].tolist()) if not df.empty else set()

def process_file(filepath):
    """Traite un fichier CSV et l'ajoute à la base"""
    filename = os.path.basename(filepath)
    
    # 1. Extraction : lire le CSV
    df = pd.read_csv(filepath)
    
    # 2. Transformation : nettoyer et enrichir
    # Supprimer les doublons
    df = df.drop_duplicates()
    
    # Supprimer les valeurs aberrantes (prix > 2000)
    df = df[df['price'] <= 2000]
    
    # Nettoyer les noms de villes
    df['customer_city'] = df['customer_city'].str.strip().str.title()
    
    # Ajouter une colonne mois
    df['date'] = pd.to_datetime(df['date'])
    df['month'] = df['date'].dt.strftime('%Y-%m')
    
    # 3. Agrégation quotidienne par produit et ville
    daily_agg = df.groupby(['date', 'product', 'customer_city']).agg({
        'quantity': 'sum',
        'total_amount': 'sum'
    }).reset_index()
    
    # Compter le nombre de transactions
    transactions_count = df.groupby(['date', 'product', 'customer_city']).size().reset_index(name='nb_transactions')
    daily_agg = daily_agg.merge(transactions_count, on=['date', 'product', 'customer_city'])
    
    # 4. Chargement : insérer dans SQLite
    conn = sqlite3.connect('data/processed/sales.db')
    
    # Insérer les données
    daily_agg.to_sql('daily_sales', conn, if_exists='append', index=False)
    
    # Enregistrer la métadonnée
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO metadata (filename, processed_date, rows_processed) VALUES (?, ?, ?)",
        (filename, datetime.now().isoformat(), len(df))
    )
    
    conn.commit()
    conn.close()
    
    print(f"✓ Traité : {filename} ({len(df)} lignes → {len(daily_agg)} lignes agrégées)")
    return len(df)

def run_etl():
    """Exécute le pipeline ETL complet"""
    print("🚀 Démarrage du pipeline ETL...\n")
    
    # Créer la base si besoin
    os.makedirs('data/processed', exist_ok=True)
    create_database()
    
    # Récupérer les fichiers déjà traités
    processed = get_processed_files()
    
    # Trouver tous les fichiers CSV dans raw/
    files = glob('data/raw/sales_*.csv')
    files.sort()
    
    total_rows = 0
    
    for filepath in files:
        filename = os.path.basename(filepath)
        if filename in processed:
            print(f"⏭️  Déjà traité : {filename}")
            continue
        
        try:
            rows = process_file(filepath)
            total_rows += rows
        except Exception as e:
            print(f"❌ Erreur sur {filename} : {e}")
    
    print(f"\n✅ ETL terminé ! {total_rows} lignes traitées")
    
    # Afficher un résumé
    conn = sqlite3.connect('data/processed/sales.db')
    df_stats = pd.read_sql_query("""
        SELECT 
            COUNT(*) as total_records,
            COUNT(DISTINCT date) as nb_days,
            COUNT(DISTINCT product) as nb_products,
            ROUND(SUM(total_amount), 2) as total_revenue
        FROM daily_sales
    """, conn)
    conn.close()
    
    print("\n📊 Résumé de la base :")
    print(f"   - Enregistrements : {df_stats['total_records'].values[0]}")
    print(f"   - Jours : {df_stats['nb_days'].values[0]}")
    print(f"   - Produits : {df_stats['nb_products'].values[0]}")
    print(f"   - CA total : {df_stats['total_revenue'].values[0]:,.2f} €")

if __name__ == "__main__":
    run_etl()