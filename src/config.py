"""Constantes communes du projet (décisions figées, voir CLAUDE.md).

Règle (café 2) : une constante partagée est définie UNE SEULE FOIS, ici.
Tous les modules de src/ et tous les notebooks l'importent depuis ce fichier :
si on change l'horizon un jour, on ne le change qu'à un seul endroit.
"""

import pandas as pd

# Pas de temps du dataset : une ligne = une mesure toutes les 10 minutes
PAS = pd.Timedelta(minutes=10)

# Horizon de prévision, en nombre de pas : 6 × 10 min = t+1h (décision Café 1)
HORIZON = 6

# Le même horizon exprimé en durée (pratique pour calculer des dates : date + HORIZON_DUREE)
HORIZON_DUREE = HORIZON * PAS

# Purge : nombre de lignes retirées à chaque frontière du split (décision du 26/11).
# Égale à l'horizon : ce sont exactement les lignes dont la cible tombe dans le jeu suivant.
PURGE = HORIZON

# Passage à l'heure d'été en Belgique (café 3) : le dimanche 27/03/2016 à 02:00, les
# horloges passent à 03:00. Les horodatages du dataset, eux, restent à l'heure d'hiver
# (UTC+1 fixe). Avec l'option heure_legale de src/features.py, on ajoute 1 h à tout
# instant situé à partir de ce moment. (Retour à l'heure d'hiver le 30/10/2016 :
# après la fin des données, le 27/05, donc rien à gérer.)
CHANGEMENT_HEURE_ETE = pd.Timestamp("2016-03-27 02:00")

# Graine aléatoire unique du projet (reproductibilité)
RANDOM_STATE = 42

# Nombre de threads de XGBoost (décision café 3) : FIXE, jamais -1.
# XGBoost additionne les gradients en parallèle ; l'ordre des additions dépend du nombre
# de threads, et les arrondis changent légèrement le modèle (RMSE 80,20 à 80,37 selon n_jobs).
# Avec n_jobs=-1, ce nombre = nombre de cœurs de la machine -> résultat différent sur chaque PC.
# 1 thread = un ordre de calcul unique : le plus simple et le plus sûr, pour un coût négligeable
# (~0,3 s pour le modèle final). La parallélisation se fait au niveau de GridSearchCV.
# RandomForest n'est pas concerné : ses arbres sont indépendants, n_jobs ne change pas son résultat.
XGB_N_JOBS = 1
