"""Clustering des journées (notebook 04, Personne A) : fonctions communes.

Utilisées par la démo Streamlit (page « Profils de journées »). Elles reprennent
exactement les calculs du notebook 04 :
  - partie A : profils journaliers de consommation (24 moyennes horaires d'Appliances) ;
  - partie B : contexte journalier SANS Appliances (8 variables représentantes).
La cible t+1h n'est jamais utilisée.

⚠️ Fuite : le scaler et K-Means sont ajustés sur tous les jours (analyse exploratoire).
Si un numéro de cluster devenait une feature d'un modèle supervisé, il faudrait tout
ajuster sur les jours du train uniquement.
"""

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from src.config import RANDOM_STATE

MESURES_PAR_JOUR = 144  # 24 h x 6 mesures de 10 min

# Partie B : familles de capteurs résumées par leur moyenne (un « représentant » par idée physique)
T_INT = ["T1", "T2", "T3", "T4", "T5", "T7", "T8", "T9"]
RH_INT = ["RH_1", "RH_2", "RH_3", "RH_4", "RH_5", "RH_7", "RH_8", "RH_9"]


def jours_complets(df: pd.DataFrame) -> pd.DataFrame:
    """Ajoute les colonnes `jour` et `heure` et ne garde que les jours de 144 mesures."""
    df = df.copy()
    df["jour"] = df["date"].dt.normalize()
    df["heure"] = df["date"].dt.hour
    nb_mesures = df.groupby("jour").size()
    return df[df["jour"].isin(nb_mesures[nb_mesures == MESURES_PAR_JOUR].index)]


def profils_journaliers(df: pd.DataFrame) -> pd.DataFrame:
    """Partie A : une ligne par jour, 24 colonnes h00..h23 = conso moyenne de chaque heure."""
    profils = jours_complets(df).pivot_table(index="jour", columns="heure",
                                             values="Appliances", aggfunc="mean")
    profils.columns = [f"h{h:02d}" for h in profils.columns]
    return profils


def contexte_journalier(df: pd.DataFrame) -> pd.DataFrame:
    """Partie B : une ligne par jour, 8 variables de contexte (moyennes journalières), sans Appliances."""
    moyennes = jours_complets(df).groupby("jour").mean(numeric_only=True)
    contexte = pd.DataFrame({
        "T_int": moyennes[T_INT].mean(axis=1),
        "RH_int": moyennes[RH_INT].mean(axis=1),
        "T_ext": moyennes[["T_out", "T6"]].mean(axis=1),
        "RH_ext": moyennes[["RH_out", "RH_6"]].mean(axis=1),
        "Press_mm_hg": moyennes["Press_mm_hg"],
        "Windspeed": moyennes["Windspeed"],
        "Visibility": moyennes["Visibility"],
        "lights": moyennes["lights"],
    })
    assert "Appliances" not in contexte.columns  # la cible n'entre pas dans le clustering
    return contexte


def kmeans_jours(table: pd.DataFrame, k: int):
    """StandardScaler par colonne + K-Means (mêmes réglages que le notebook 04).

    Renvoie (etiquettes, centres) : centres en UNITÉS D'ORIGINE (Wh, °C, %…),
    une ligne par cluster, mêmes colonnes que `table`.
    """
    scaler = StandardScaler()
    X = scaler.fit_transform(table)
    km = KMeans(n_clusters=k, n_init=10, random_state=RANDOM_STATE).fit(X)
    centres = pd.DataFrame(scaler.inverse_transform(km.cluster_centers_), columns=table.columns)
    return km.labels_, centres
