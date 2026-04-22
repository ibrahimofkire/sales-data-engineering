import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Ventes",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Dashboard d'Analyse des Ventes")
st.markdown("---")

@st.cache_data
def load_data():
    """Charge les données depuis SQLite"""
    conn = sqlite3.connect('data/processed/sales.db')
    
    # Charger les ventes
    df = pd.read_sql_query("""
        SELECT 
            date,
            product,
            customer_city,
            quantity,
            total_amount,
            nb_transactions
        FROM daily_sales
        ORDER BY date
    """, conn)
    
    # Charger les métadonnées
    metadata = pd.read_sql_query("SELECT * FROM metadata", conn)
    
    conn.close()
    
    df['date'] = pd.to_datetime(df['date'])
    return df, metadata

# Chargement des données
with st.spinner("Chargement des données..."):
    df, metadata = load_data()

# Sidebar - Filtres
st.sidebar.header("🔍 Filtres")

# Filtre par date
min_date = df['date'].min().date()
max_date = df['date'].max().date()

date_range = st.sidebar.date_input(
    "Période",
    value=[min_date, max_date],
    min_value=min_date,
    max_value=max_date
)

# Filtre par produit
all_products = ['Tous'] + sorted(df['product'].unique().tolist())
selected_products = st.sidebar.multiselect(
    "Produits",
    options=df['product'].unique(),
    default=df['product'].unique()[:3]
)

# Filtre par ville
all_cities = ['Toutes'] + sorted(df['customer_city'].unique().tolist())
selected_cities = st.sidebar.multiselect(
    "Villes",
    options=df['customer_city'].unique(),
    default=df['customer_city'].unique()[:3]
)

# Application des filtres
mask = (df['date'].dt.date >= date_range[0]) & (df['date'].dt.date <= date_range[1])
if selected_products:
    mask &= df['product'].isin(selected_products)
if selected_cities:
    mask &= df['customer_city'].isin(selected_cities)

df_filtered = df[mask]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("💰 Chiffre d'Affaires", f"{df_filtered['total_amount'].sum():,.0f} €")

with col2:
    st.metric("📦 Quantité vendue", f"{df_filtered['quantity'].sum():,.0f}")

with col3:
    st.metric("🏷️ Produits distincts", df_filtered['product'].nunique())

with col4:
    st.metric("🏙️ Villes", df_filtered['customer_city'].nunique())

st.markdown("---")

# Graphiques
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Évolution du CA")
    daily_revenue = df_filtered.groupby('date')['total_amount'].sum().reset_index()
    fig1 = px.line(daily_revenue, x='date', y='total_amount', 
                   title="Chiffre d'affaires par jour",
                   labels={'total_amount': 'CA (€)', 'date': 'Date'})
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("🏆 Top Produits")
    product_revenue = df_filtered.groupby('product')['total_amount'].sum().sort_values(ascending=False).head(10)
    fig2 = px.bar(product_revenue, x='total_amount', y=product_revenue.index,
                  orientation='h', title="Top 10 produits par CA",
                  labels={'total_amount': 'CA (€)', 'y': 'Produit'})
    st.plotly_chart(fig2, use_container_width=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("🌍 Ventes par ville")
    city_revenue = df_filtered.groupby('customer_city')['total_amount'].sum().sort_values(ascending=False).head(10)
    fig3 = px.bar(city_revenue, x=city_revenue.index, y='total_amount',
                  title="CA par ville",
                  labels={'customer_city': 'Ville', 'total_amount': 'CA (€)'})
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    st.subheader("📊 Répartition des ventes")
    product_qty = df_filtered.groupby('product')['quantity'].sum().sort_values(ascending=False).head(8)
    fig4 = px.pie(values=product_qty.values, names=product_qty.index,
                  title="Quantité vendue par produit")
    st.plotly_chart(fig4, use_container_width=True)

# Tableau des données
st.markdown("---")
st.subheader("📋 Détail des ventes")
st.dataframe(df_filtered.sort_values('date', ascending=False), use_container_width=True)

# Métadonnées
with st.expander("ℹ️ Métadonnées du pipeline"):
    st.write(f"**Dernière mise à jour :** {metadata['processed_date'].max()}")
    st.write(f"**Fichiers traités :** {len(metadata)}")
    st.dataframe(metadata, use_container_width=True)    