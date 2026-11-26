"""Évaluation des modèles : métriques d'erreur (et bientôt temps + sauvegarde).

Code commun (Personne B) : utilisé par les notebooks 03 et 05.
"""

import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Fichier commun des résultats (un modèle × un jeu évalué = une ligne).
METRICS_PATH = Path(__file__).resolve().parent.parent / "results" / "metrics.csv"


def compute_metrics(y_true, y_pred) -> dict:
    """Calcule MAE, RMSE et R² entre les vraies valeurs et les prédictions.

    y_true : vraies consommations (Wh), ex. y_val
    y_pred : prédictions du modèle (Wh), même longueur et même ordre que y_true
    Renvoie un dictionnaire {"MAE": ..., "RMSE": ..., "R2": ...}.
    """
    # On convertit en tableaux numpy pour accepter aussi bien des listes
    # que des Series pandas (et éviter les surprises d'index).
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)

    # Garde-fou : chaque prédiction doit correspondre à une vraie valeur.
    if y_true.shape != y_pred.shape:
        raise ValueError(f"Tailles différentes : y_true {y_true.shape} vs y_pred {y_pred.shape}")

    # Garde-fou : un NaN (ex. bord laissé par un shift) fausserait tout.
    if np.isnan(y_true).any() or np.isnan(y_pred).any():
        raise ValueError("NaN détecté : retirer les lignes sans cible/prédiction avant d'évaluer")

    # MAE : distance moyenne entre la fléchette et le centre (en Wh).
    mae = mean_absolute_error(y_true, y_pred)

    # RMSE : on met les erreurs au carré (les gros ratés pèsent lourd),
    # on fait la moyenne, puis la racine pour revenir en Wh.
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))

    # R² : 1 - (notre erreur²) / (erreur² de « toujours prédire la moyenne »).
    r2 = r2_score(y_true, y_pred)

    return {"MAE": float(mae), "RMSE": float(rmse), "R2": float(r2)}


def evaluate_model(model, X_train, y_train, X_eval, y_eval, name: str, split: str = "validation") -> dict:
    """Entraîne `model`, prédit sur (X_eval, y_eval), renvoie métriques + temps.

    model  : tout objet avec .fit(X, y) et .predict(X) (modèle sklearn, Pipeline, baseline)
    X_train, y_train : données d'apprentissage (le train UNIQUEMENT → pas de fuite)
    X_eval, y_eval   : données sur lesquelles on note le modèle (validation ;
                       le test une seule fois, à la toute fin du projet)
    name   : nom lisible du modèle (ex. "Persistance", "KNN")
    split  : nom du jeu évalué, noté dans les résultats
    """
    # 1) Entraînement chronométré : perf_counter est l'horloge précise de Python.
    debut = time.perf_counter()
    model.fit(X_train, y_train)
    train_time = time.perf_counter() - debut

    # 2) Prédiction chronométrée : le modèle ne voit PAS y_eval ici.
    debut = time.perf_counter()
    y_pred = model.predict(X_eval)
    predict_time = time.perf_counter() - debut

    # 3) On compare les prédictions aux vraies valeurs.
    metrics = compute_metrics(y_eval, y_pred)

    # 4) Une ligne de résultats (dictionnaire) : un modèle = une ligne du futur metrics.csv.
    return {
        "model": name,
        "split": split,
        **metrics,  # ajoute MAE, RMSE, R2
        "train_time_s": train_time,
        "predict_time_s": predict_time,
        "n_train": len(y_train),
        "n_eval": len(y_eval),
    }


def save_results(rows, path: Path = METRICS_PATH) -> pd.DataFrame:
    """Enregistre une ou plusieurs lignes de résultats dans metrics.csv.

    rows : un dictionnaire (sortie de evaluate_model) ou une liste de dictionnaires
    Si une ligne avec le même (model, split) existe déjà, elle est REMPLACÉE :
    relancer un notebook ne crée donc pas de doublons.
    Renvoie le tableau complet après mise à jour.
    """
    if isinstance(rows, dict):
        rows = [rows]
    nouveaux = pd.DataFrame(rows)

    path = Path(path)
    if path.exists():
        anciens = pd.read_csv(path)
        # On retire les anciennes lignes qui vont être remplacées.
        cles_nouvelles = set(zip(nouveaux["model"], nouveaux["split"]))
        garder = [(m, s) not in cles_nouvelles for m, s in zip(anciens["model"], anciens["split"])]
        tableau = pd.concat([anciens[garder], nouveaux], ignore_index=True)
    else:
        tableau = nouveaux

    path.parent.mkdir(parents=True, exist_ok=True)
    tableau.to_csv(path, index=False)
    return tableau
