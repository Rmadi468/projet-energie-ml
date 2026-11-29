"""Modèle final du projet : un seul endroit pour le décrire et le construire (café 3, décision 10).

La configuration retenue est écrite UNE fois, par le notebook 08, dans results/config_retenue.json :
  - heure_legale  : variables heure en heure légale (option de build_features)
  - sans_capteurs : les 24 capteurs d'ambiance retirés (option de feature_columns)
  - modele        : le modèle choisi par validation croisée sur le train
  - params        : ses réglages (TimeSeriesSplit sur le train, notebook 03)

Le notebook 08 et la démo appellent les MÊMES fonctions ci-dessous : ils ont donc exactement
le même modèle, sans recopie à la main (leçon du problème n_jobs du café 3).
"""

import json
from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

from src.config import RANDOM_STATE, XGB_N_JOBS
from src.data import load_data
from src.features import build_features, feature_columns

CONFIG_PATH = Path(__file__).resolve().parent.parent / "results" / "config_retenue.json"


def nouveau_modele(nom: str, params: dict | None = None):
    """Un des 5 modèles, construit exactement comme dans le notebook 03, avec ses réglages (non entraîné).

    nom    : "DecisionTree", "KNN", "SVR", "RandomForest" ou "XGBoost"
    params : réglages à appliquer (ceux de best_params.json) ; None = réglages par défaut
    """
    modeles = {
        "DecisionTree": lambda: DecisionTreeRegressor(random_state=RANDOM_STATE),
        # KNN et SVR calculent des distances : StandardScaler DANS le Pipeline (ajusté sur le train seulement)
        "KNN": lambda: Pipeline([("scaler", StandardScaler()), ("knn", KNeighborsRegressor())]),
        "SVR": lambda: Pipeline([("scaler", StandardScaler()), ("svr", SVR())]),
        "RandomForest": lambda: RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1),
        # XGB_N_JOBS (décision 9) : nombre de threads fixe -> même résultat sur tout PC
        "XGBoost": lambda: XGBRegressor(random_state=RANDOM_STATE, n_jobs=XGB_N_JOBS,
                                        subsample=0.8, colsample_bytree=0.8),
    }
    if nom not in modeles:
        raise ValueError(f"Modèle inconnu : {nom} (attendu : {list(modeles)})")
    return modeles[nom]().set_params(**(params or {}))


def charger_config(path: Path = CONFIG_PATH) -> dict:
    """Relit la configuration retenue (écrite par le notebook 08)."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def donnees_config(config: dict):
    """Tableau des features ET liste des colonnes du X, selon la configuration retenue.

    Renvoie (df, X_cols). Le découpage reste à faire avec src.split.chrono_split(df).
    """
    df = build_features(load_data(), heure_legale=config["heure_legale"])
    X_cols = feature_columns(df, sans_capteurs=config["sans_capteurs"])
    return df, X_cols


def modele_retenu(config: dict):
    """Le modèle final, avec ses réglages, PAS encore entraîné (à entraîner sur le train uniquement)."""
    return nouveau_modele(config["modele"], config["params"])
