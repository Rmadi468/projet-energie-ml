"""Démo Streamlit — Prévision de la consommation énergétique (Sujet 2, IDS4).

Lancer depuis la racine du projet :
    streamlit run app/app.py

Streamlit relance ce script de haut en bas à chaque clic : tout ce qui est
coûteux (chargement des données, plus tard les modèles) est mis en cache.
"""

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# Le script est dans app/ : on ajoute la racine du projet pour importer src/
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.data import load_data  # noqa: E402  (import après la modification du chemin)

st.set_page_config(page_title="Prévision de la consommation", page_icon="⚡", layout="wide")


@st.cache_data
def charger_donnees() -> pd.DataFrame:
    """Charge le dataset une seule fois ; les clics suivants réutilisent le cache."""
    return load_data()


# --------------------------------------------------------------------------
# Navigation : une page = un bloc if/elif plus bas
# --------------------------------------------------------------------------
PAGES = ["Données", "Profils de journées (K-Means)", "Prévision t+1h"]
page = st.sidebar.radio("Navigation", PAGES)
st.sidebar.caption("Projet IDS4 — Sujet 2 · dataset UCI Appliances Energy Prediction")

df = charger_donnees()


# --------------------------------------------------------------------------
# Page 1 : explorer les données
# --------------------------------------------------------------------------
if page == "Données":
    st.title("⚡ Consommation des appareils d'un logement")
    st.write(
        "Mesures toutes les **10 minutes** de la consommation des appareils "
        "(`Appliances`, en Wh), avec la température et l'humidité de chaque pièce "
        "et la météo extérieure."
    )

    # Quelques chiffres clés
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Mesures", f"{len(df):,}".replace(",", " "))
    col2.metric("Début", df["date"].min().strftime("%d/%m/%Y"))
    col3.metric("Fin", df["date"].max().strftime("%d/%m/%Y"))
    col4.metric("Conso médiane", f"{df['Appliances'].median():.0f} Wh")

    # Choix d'une période à afficher (par défaut : la première semaine complète)
    jour_min = df["date"].min().date()
    jour_max = df["date"].max().date()
    debut_defaut = pd.Timestamp("2016-01-12").date()
    periode = st.date_input(
        "Période à afficher",
        value=(debut_defaut, debut_defaut + pd.Timedelta(days=6)),
        min_value=jour_min,
        max_value=jour_max,
    )

    # Tant que l'utilisateur n'a choisi qu'une date sur deux, on attend
    if isinstance(periode, tuple) and len(periode) == 2:
        debut, fin = pd.Timestamp(periode[0]), pd.Timestamp(periode[1]) + pd.Timedelta(days=1)
        extrait = df[(df["date"] >= debut) & (df["date"] < fin)]
        st.line_chart(extrait.set_index("date")["Appliances"], y_label="Wh / 10 min")
        st.caption(f"{len(extrait)} mesures affichées. Les pics courts sont de vrais usages.")
    else:
        st.info("Choisis une date de début **et** une date de fin.")

    # Rythme journalier moyen : la conso dépend fortement de l'heure
    st.subheader("Rythme journalier moyen")
    par_heure = df.groupby(df["date"].dt.hour)["Appliances"].mean()
    par_heure.index.name = "heure"
    st.bar_chart(par_heure, y_label="Wh moyen / 10 min")
    st.caption("Environ 50 Wh la nuit, pic vers 18 h : c'est ce rythme que les modèles exploitent.")


# --------------------------------------------------------------------------
# Page 2 : profils K-Means (étape suivante du squelette)
# --------------------------------------------------------------------------
elif page == "Profils de journées (K-Means)":
    st.title("Profils de journées")
    st.info("À venir : les 2 types de journées trouvés par K-Means (notebook 04).")


# --------------------------------------------------------------------------
# Page 3 : prévision d'un scénario (baselines, puis meilleur modèle de Samir)
# --------------------------------------------------------------------------
elif page == "Prévision t+1h":
    st.title("Prévision à 1 heure")
    st.info("À venir : choisir un instant et comparer la prévision à la vraie valeur.")
