"""Construction des features et de la cible (code commun, Personne A).

Règle d'or anti-fuite :
  - shift(k) avec k > 0  -> on regarde le PASSÉ  -> autorisé pour les features
  - shift(-k) avec k > 0 -> on regarde le FUTUR  -> réservé à la CIBLE

Les colonnes "date" et "Appliances" (conso à t) sont conservées :
les baselines de src/baselines.py en ont besoin.
"""

import numpy as np
import pandas as pd

from src.config import CHANGEMENT_HEURE_ETE, HORIZON, PAS  # constantes communes : définies une seule fois

STEPS_1H = 6                    # 1 h   = 6 pas de 10 min (taille des lags, pas l'horizon)
STEPS_24H = 144                 # 24 h  = 144 pas de 10 min


def check_regular_time(df: pd.DataFrame) -> None:
    """Vérifie que les lignes sont triées et espacées de 10 min exactement.

    Indispensable : shift() décale des LIGNES, pas des heures. S'il manquait
    une mesure, « 6 lignes avant » ne voudrait plus dire « 1 h avant ».
    """
    ecarts = df["date"].diff().dropna()
    if not (ecarts == PAS).all():
        raise ValueError("Pas de temps irrégulier : les lags par shift() seraient faux")


def add_lag_features(df: pd.DataFrame) -> pd.DataFrame:
    """Ajoute les features de retard, calculées UNIQUEMENT avec le passé.

    - lag_1h      : conso à t-1h
    - lag_24h     : conso à t-24h (même heure la veille)
    - rolling_1h  : moyenne de la conso sur la dernière heure (t et les 5 pas d'avant)
    """
    check_regular_time(df)
    df = df.copy()  # on ne modifie pas le DataFrame de l'appelant
    conso = df["Appliances"]

    # shift POSITIF : chaque ligne reçoit une valeur du passé
    df["lag_1h"] = conso.shift(STEPS_1H)
    df["lag_24h"] = conso.shift(STEPS_24H)

    # rolling(6) : fenêtre des 6 dernières lignes, la ligne courante comprise
    # (la conso à t est connue à t, donc pas de fuite)
    df["rolling_1h"] = conso.rolling(STEPS_1H).mean()
    return df


def heure_de(instants: pd.Series, heure_legale: bool = False) -> pd.Series:
    """Heure (0-23) de chaque instant.

    - heure_legale=False (défaut) : l'heure telle qu'elle est écrite dans le dataset,
      c'est-à-dire à l'heure d'hiver toute l'année.
    - heure_legale=True (café 3) : l'heure que vivent les habitants. On ajoute 1 h
      à partir du passage à l'heure d'été (CHANGEMENT_HEURE_ETE, le 27/03/2016 à 02:00).
      Pas de fuite : la date du changement d'heure est connue des années à l'avance.

    Fonction commune aux features (hour, hour_sin, hour_cos) et à la baseline
    « moyenne par heure », pour que les deux utilisent exactement la même heure.
    """
    instants = pd.to_datetime(instants)
    if heure_legale:
        # Pandas compare chaque instant à la date du changement (True ou False) ;
        # True devient 1 h de décalage, False 0 h.
        en_ete = instants >= CHANGEMENT_HEURE_ETE
        instants = instants + pd.to_timedelta(en_ete.astype(int), unit="h")
    return instants.dt.hour


def add_calendar_features(df: pd.DataFrame, horizon_steps: int = HORIZON,
                          heure_legale: bool = False) -> pd.DataFrame:
    """Ajoute les variables calendrier de l'INSTANT PRÉDIT (t + horizon).

    Décision du 26/11 : on décrit l'instant que l'on cherche à prédire.
    Pas de fuite : le calendrier est connu à l'avance (à 18:00 on sait
    qu'il sera 19:00 dans 1 h), on n'utilise aucune MESURE du futur.

    - hour          : heure (0-23) de t+1h (en heure légale si heure_legale=True)
    - day_of_week   : jour de la semaine de t+1h (0 = lundi ... 6 = dimanche)
    - is_weekend    : 1 si t+1h tombe un samedi ou un dimanche, sinon 0
    - hour_sin/cos  : l'heure placée sur un cercle, pour que 23 h et 0 h soient voisines

    heure_legale (café 3, False par défaut) : seules hour, hour_sin et hour_cos
    changent ; day_of_week et is_weekend restent calculés comme avant.
    """
    df = df.copy()
    instant_predit = df["date"] + horizon_steps * PAS  # ex. 17:00 -> 18:00

    df["hour"] = heure_de(instant_predit, heure_legale)
    df["day_of_week"] = instant_predit.dt.day_of_week
    df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

    # Encodage cyclique : un tour complet de cercle = 24 h
    angle = 2 * np.pi * df["hour"] / 24
    df["hour_sin"] = np.sin(angle)
    df["hour_cos"] = np.cos(angle)
    return df


def add_target(df: pd.DataFrame, horizon_steps: int = HORIZON) -> pd.DataFrame:
    """Ajoute la cible : la conso à t + horizon (par défaut t+1h).

    C'est le SEUL endroit du projet où l'on a le droit d'écrire shift(-k).
    """
    df = df.copy()
    df["target"] = df["Appliances"].shift(-horizon_steps)
    return df


# Colonnes créées par ce module (utile pour les vérifications et les ablations)
LAG_COLS = ["lag_1h", "lag_24h", "rolling_1h"]
CALENDAR_COLS = ["hour", "day_of_week", "is_weekend", "hour_sin", "hour_cos"]
TARGET = "target"

# Colonnes brutes retirées (café 2) : rv2 est une copie exacte de rv1 (vérifié dans le
# notebook 01). On garde rv1 seule comme témoin de bruit ; rv2 n'apporterait rien de plus.
DROP_COLS = ["rv2"]


def build_features(df: pd.DataFrame, heure_legale: bool = False) -> pd.DataFrame:
    """Chaîne complète : lags + calendrier + cible, puis suppression des lignes de bord.

    Renvoie un DataFrame sans NaN, trié par date, qui garde "date" et
    "Appliances" (utiles aux baselines et au split).

    heure_legale : False par défaut (comportement inchangé). True = variables heure
    en heure légale (ablation du café 3, voir heure_de).
    """
    df = df.drop(columns=DROP_COLS)  # rv2 = doublon de rv1
    df = add_lag_features(df)       # passé uniquement
    df = add_calendar_features(df, heure_legale=heure_legale)  # calendrier de t+1h (connu à l'avance)
    df = add_target(df)             # futur : uniquement la cible

    # Lignes de bord : le 1er jour n'a pas de lag_24h, la dernière heure n'a pas de cible.
    # On les SUPPRIME (les remplir inventerait des valeurs, voire utiliserait le futur).
    n_avant = len(df)
    df = df.dropna(subset=LAG_COLS + [TARGET]).reset_index(drop=True)
    print(f"build_features : {n_avant - len(df)} lignes de bord supprimées, {len(df)} restantes")
    return df


# Capteurs d'ambiance (café 3, ablation 2 du notebook 06) : températures et humidités des pièces + météo.
# Les retirer ne change pas l'erreur (XGBoost) ou l'améliore (RandomForest) : ils n'apportent rien.
CAPTEURS = (
    [f"T{i}" for i in range(1, 10)] + [f"RH_{i}" for i in range(1, 10)]
    + ["T_out", "Press_mm_hg", "RH_out", "Windspeed", "Visibility", "Tdewpoint"]
)


def feature_columns(df: pd.DataFrame, sans_capteurs: bool = False) -> list:
    """Colonnes à donner aux modèles (le X) : tout sauf la date et la cible.

    - "date" : un datetime, que scikit-learn ne sait pas lire (son info est dans le calendrier)
    - "target" : c'est la réponse ! La laisser dans X serait la pire des fuites.

    sans_capteurs (café 3, False par défaut = comportement inchangé, 35 colonnes) :
    True retire les 24 CAPTEURS -> 11 colonnes (historique de conso, calendrier, lights, rv1).
    """
    exclues = {"date", TARGET} | (set(CAPTEURS) if sans_capteurs else set())
    return [c for c in df.columns if c not in exclues]
