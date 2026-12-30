# 📊 Sales Data Engineering Pipeline

Pipeline ETL en Python qui transforme des fichiers CSV de ventes en une base SQLite, visualisée dans un dashboard Streamlit interactif.

> Les données sont **synthétiques** : elles sont générées aléatoirement à des fins d'apprentissage.

## 🏗️ Architecture

```mermaid
flowchart LR
    A[generate_data.py] --> B[CSV quotidiens<br>data/raw/]
    B --> C[etl_pipeline.py<br>Pandas]
    C --> D[(SQLite<br>data/processed/sales.db)]
    D --> E[dashboard.py<br>Streamlit + Plotly]
```

## ✨ Fonctionnalités

- **Génération** de 30 jours de ventes (janvier 2024), de 30 à 150 ventes par jour
- **Nettoyage** : suppression des doublons exacts, filtre des prix supérieurs à 2000, normalisation des noms de villes
- **Agrégation** par date, produit et ville (quantité, montant, nombre de transactions)
- **Chargement incrémental** : les fichiers déjà traités sont ignorés
- **Dashboard** : filtres (période, produits, villes), indicateurs clés, graphiques et tableau détaillé

## 🚀 Installation

Prérequis : Python 3.10 à 3.12.

```bash
git clone https://github.com/ibrahimofkire/sales-data-engineering.git
cd sales-data-engineering

python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

## 💻 Utilisation

Lancez les commandes depuis la racine du projet.

```bash
python generate_data.py         # 1. Générer les CSV
python etl_pipeline.py          # 2. Exécuter l'ETL
streamlit run dashboard.py      # 3. Ouvrir http://localhost:8501
```

Après une nouvelle génération des CSV, supprimez `data/processed/sales.db` avant de relancer l'ETL. Sinon, les fichiers portant le même nom sont ignorés.

## 🗄️ Modèle de données

| Table | Colonnes |
|---|---|
| `daily_sales` | `id`, `date`, `product`, `customer_city`, `quantity`, `total_amount`, `nb_transactions` |
| `metadata` | `filename`, `processed_date`, `rows_processed` |

Exemple : les 5 villes au plus fort chiffre d'affaires.

```sql
SELECT customer_city, ROUND(SUM(total_amount), 2) AS revenue
FROM daily_sales
GROUP BY customer_city
ORDER BY revenue DESC
LIMIT 5;
```

## 📁 Structure

```text
sales-data-engineering/
├── generate_data.py     # Génération des données
├── etl_pipeline.py      # Extraction, transformation, chargement
├── dashboard.py         # Application Streamlit
├── data/
│   ├── raw/             # CSV bruts
│   └── processed/       # Base SQLite
├── requirements.txt
└── README.md
```

## 🔭 Pistes d'amélioration

- Ajouter des tests unitaires avec pytest
- Orchestrer le pipeline (cron ou Airflow)
- Conteneuriser avec Docker

## 👤 Auteur

**Ibrahim Ofkire** · [@ibrahimofkire](https://github.com/ibrahimofkire)
