"""Baselines (modèles de référence) à battre par les vrais modèles.

Elles ont la même interface que scikit-learn (.fit / .predict) pour passer
dans src.evaluate.evaluate_model comme n'importe quel modèle.

X attendu : un DataFrame avec au moins
  - "date"       : l'instant t de la ligne (datetime)
  - "Appliances" : la consommation mesurée à t (connue à t, donc pas de fuite)
y : la cible = consommation à t + horizon (Appliances.shift(-6) pour t+1h).
"""

import numpy as np
import pandas as pd

from src.config import HORIZON_DUREE  # t+1h, défini une seule fois dans src/config.py
from src.features import heure_de     # même calcul de l'heure que les features


class PersistenceBaseline:
    """« Dans 1 h, ce sera comme maintenant » : ŷ(t+1h) = Appliances(t)."""

    def fit(self, X, y=None):
        # Rien à apprendre : la persistance ne regarde que la valeur actuelle.
        return self

    def predict(self, X):
        # On prend la conso à t de la MÊME ligne (et surtout pas shift(-6) = fuite).
        return X["Appliances"].to_numpy(dtype=float)


class HourlyMeanBaseline:
    """Prédit la conso moyenne observée, dans le train, à la même heure de la journée.

    L'heure utilisée est celle de l'instant prédit (t + horizon) : à 17:00 on
    prédit 18:00, donc on renvoie la moyenne des 18 h du train. Le calendrier
    est connu à l'avance, ce n'est pas une fuite.
    ATTENTION fuite : la table des moyennes doit être apprise (fit) sur le
    train UNIQUEMENT, jamais sur la validation ou le test.

    heure_legale (café 3, False par défaut) : True = heure légale (+1 h à partir
    du 27/03/2016), la même que build_features(..., heure_legale=True). Si on
    compare les modèles en heure légale, la baseline doit l'être aussi, sinon la
    comparaison est injuste.
    """

    def __init__(self, horizon: pd.Timedelta = HORIZON_DUREE, heure_legale: bool = False):
        self.horizon = horizon
        self.heure_legale = heure_legale

    def _target_hour(self, X):
        # Heure (0-23) de l'instant que l'on cherche à prédire (même fonction que les features).
        return heure_de(pd.to_datetime(X["date"]) + self.horizon, self.heure_legale)

    def fit(self, X, y):
        heures = self._target_hour(X).to_numpy()
        y = np.asarray(y, dtype=float)
        # Table « heure -> conso moyenne » calculée sur les seules données reçues (le train).
        self.hourly_mean_ = pd.Series(y).groupby(heures).mean()
        # Valeur de secours si une heure n'existait pas dans le train.
        self.global_mean_ = float(y.mean())
        return self

    def predict(self, X):
        heures = self._target_hour(X)
        return heures.map(self.hourly_mean_).fillna(self.global_mean_).to_numpy(dtype=float)
