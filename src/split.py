"""Découpage chronologique train / validation / test (code commun, Personne A).

Décisions : 70/15/15 dans l'ordre du temps, jamais de shuffle (Café 1) ;
purge de 6 lignes à chaque frontière (26/11), car leur cible t+1h tombe
dans le jeu suivant.
"""

import pandas as pd

from src.config import HORIZON_DUREE  # 6 pas de 10 min = 1 h (défini dans src/config.py)


def purge(part: pd.DataFrame, debut_suivant: pd.Timestamp) -> pd.DataFrame:
    """Garde seulement les lignes dont la cible (date + 1h) tombe AVANT le jeu suivant."""
    return part[part["date"] + HORIZON_DUREE < debut_suivant]


def chrono_split(df: pd.DataFrame, train_frac: float = 0.70, val_frac: float = 0.15):
    """Coupe df (trié par date, sortie de build_features) en train / validation / test.

    Renvoie (train, val, test). Aucun mélange : les lignes restent dans l'ordre du temps.
    """
    # Garde-fou : un split chronologique n'a de sens que si les dates sont triées
    assert df["date"].is_monotonic_increasing, "df doit être trié par date"

    n = len(df)
    n_train = int(n * train_frac)
    n_val = int(n * val_frac)

    # iloc découpe par POSITION : les premières lignes = le passé
    train = df.iloc[:n_train]
    val = df.iloc[n_train:n_train + n_val]
    test = df.iloc[n_train + n_val:]

    # Purge des frontières (le test n'en a pas besoin : build_features a déjà
    # supprimé les dernières lignes, celles qui n'avaient pas de cible)
    n_train_avant, n_val_avant = len(train), len(val)
    train = purge(train, val["date"].iloc[0])
    val = purge(val, test["date"].iloc[0])

    check_no_overlap(train, val, test)

    print(f"Purge : {n_train_avant - len(train)} lignes (fin du train), "
          f"{n_val_avant - len(val)} lignes (fin de la validation)")
    for nom, part in [("train", train), ("validation", val), ("test", test)]:
        print(f"  {nom:10s} {len(part):6d} lignes  {part['date'].min()} -> {part['date'].max()}")
    return train, val, test


def check_no_overlap(train, val, test) -> None:
    """Asserts anti-fuite : le programme s'arrête si l'un d'eux est faux."""
    # 1. L'ordre du temps est respecté : train < validation < test
    assert train["date"].max() < val["date"].min(), "le train déborde sur la validation"
    assert val["date"].max() < test["date"].min(), "la validation déborde sur le test"
    # 2. Aucune cible ne « tombe » dans le jeu suivant (c'est le but de la purge)
    assert (train["date"] + HORIZON_DUREE).max() < val["date"].min(), "une cible du train est dans la validation"
    assert (val["date"] + HORIZON_DUREE).max() < test["date"].min(), "une cible de la validation est dans le test"
