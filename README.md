[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28.0-red.svg)](https://streamlit.io)
[![Pandas](https://img.shields.io/badge/Pandas-2.1.0-green.svg)](https://pandas.pydata.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-blue.svg)](https://sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# 📊 Sales Data Engineering Pipeline

Pipeline ETL complet pour l'analyse de données de ventes avec génération de données, transformation, stockage SQLite et dashboard interactif.

## 🎯 Objectif

Construire un pipeline de données robuste capable de :
- Générer des données de ventes synthétiques
- Nettoyer et transformer les données avec Pandas
- Stocker les résultats dans une base SQLite
- Visualiser les KPIs avec un dashboard Streamlit

## 🏗️ Architecture
Sources (CSV) → Transformation (Pandas) → Stockage (SQLite) → Dashboard (Streamlit)


## 🚀 Installation

```bash
# Cloner le dépôt
git clone https://github.com/ibrahimofkire/sales-data-engineering.git
cd sales-data-engineering

# Installer les dépendances
pip install -r requirements.txt
💻 Utilisation
bash
# 1. Générer 30 jours de données
python src/generate_data.py

# 2. Exécuter le pipeline ETL
python src/etl_pipeline.py

# 3. Lancer le dashboard
streamlit run src/dashboard.py
📊 Fonctionnalités
✅ Génération automatique de 30 jours de données

✅ Nettoyage et déduplication des données

✅ Agrégation quotidienne par produit et ville

✅ Base de données SQLite

✅ Dashboard interactif avec filtres

✅ Graphiques dynamiques (Plotly)

🛠️ Stack technique
Catégorie         	Technologies
Langage          	Python 3.10+
Data                Processing	Pandas, NumPy
Base de données     SQLite
Dashboard       	Streamlit
Visualisation	    Plotly
Versionnement	    Git, GitHub
📁 Structure du projet
text
sales-data-engineering/
├── src/                    # Scripts Python
│   ├── generate_data.py    # Génération des données
│   ├── etl_pipeline.py     # Pipeline ETL
│   └── dashboard.py        # Application Streamlit
├── data/                   # Données
│   ├── raw/                # Fichiers CSV bruts
│   └── processed/          # Base SQLite
├── requirements.txt        # Dépendances
└── README.md              # Documentation
📈 Exemples de requêtes SQL
sql
-- CA par produit
SELECT product, SUM(total_amount) as revenue
FROM daily_sales
GROUP BY product
ORDER BY revenue DESC;

-- Top 5 villes par CA
SELECT customer_city, SUM(total_amount) as revenue
FROM daily_sales
GROUP BY customer_city
ORDER BY revenue DESC
LIMIT 5;
👨‍💻 Auteur
Ibrahim Ofkire

GitHub : @ibrahimofkire