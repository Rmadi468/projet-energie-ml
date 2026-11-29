"""Erreurs d'un modèle selon le TYPE DE JOURNÉE (K-Means, K = 2) : fonctions communes.

Utilisées par le notebook 06 (modèle de référence, celui du notebook 03) et le notebook 09
(modèle final, src/modele_final.py), pour que les deux analyses soient faites EXACTEMENT
de la même façon et puissent être comparées côte à côte.

Règles :
  - on travaille sur la VALIDATION uniquement ; le test n'est jamais lu ;
  - ⚠️ fuite : le K-Means du notebook 04 était ajusté sur TOUS les jours (test compris).
    Ici, le scaler et le K-Means sont ajustés sur les jours du TRAIN seulement, puis les jours
    de la validation sont classés avec `predict` (centre le plus proche, rien n'est réappris) ;
  - le type d'un jour se calcule avec la conso de TOUTE la journée : c'est une étiquette de
    diagnostic (connue après coup), jamais une variable à donner au modèle.

Convention : résidu = réel − prédit (positif = le modèle a SOUS-estimé).
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from src.clustering import profils_journaliers
from src.config import HORIZON_DUREE, RANDOM_STATE

# Les deux types, toujours dans cet ordre (tableaux et figures)
ORDRE_TYPES = ["jour ordinaire", "jour chargé"]


def rmse(erreurs) -> float:
    """Racine de l'erreur quadratique moyenne d'une série d'erreurs (réel − prédit)."""
    return float(np.sqrt(np.mean(np.square(erreurs))))


def tableau_analyse(val: pd.DataFrame, pred, pred_base, cible: str) -> pd.DataFrame:
    """Une ligne par instant t de la validation : instant visé (t + 1 h), réel, prédictions, résidu.

    val       : la validation (sortie de chrono_split), avec la colonne "date" (instant t)
    pred      : prédictions du modèle sur val
    pred_base : prédictions de la baseline sur val
    cible     : nom de la colonne cible (TARGET)
    """
    ana = pd.DataFrame({
        "date_predite": (val["date"] + HORIZON_DUREE).to_numpy(),   # l'instant visé, t + 1 h
        "reel": val[cible].to_numpy(),
        "pred": pred,
        "pred_base": pred_base,
    })
    ana["jour"] = ana["date_predite"].dt.normalize()   # le jour de l'instant visé
    ana["residu"] = ana["reel"] - ana["pred"]
    return ana


def types_de_jours(brut: pd.DataFrame, fin_train, debut_val, fin_val, k: int = 2) -> dict:
    """Refait le K-Means principal du notebook 04, ajusté sur les jours du TRAIN seulement.

    brut               : données brutes (load_data()), pour calculer les profils journaliers
    fin_train          : dernier instant du train (train["date"].max())
    debut_val, fin_val : premier et dernier instant VISÉ de la validation (ana["date_predite"])

    Renvoie un dict : type_train, type_val (Series jour -> nom du type), centres (Wh, une ligne
    par type), noms (numéro -> nom).
    """
    # Profils journaliers (24 moyennes horaires), uniquement sur des jours COMPLETS (144 mesures)
    profils_train = profils_journaliers(brut[brut["date"] <= fin_train])
    profils_val = profils_journaliers(brut[(brut["date"] >= debut_val) & (brut["date"] <= fin_val)])

    # Même recette que le notebook 04, mais ajustée sur le TRAIN seulement
    scaler = StandardScaler().fit(profils_train)
    km = KMeans(n_clusters=k, n_init=10, random_state=RANDOM_STATE).fit(scaler.transform(profils_train))

    # Nommer les groupes d'après leurs caractéristiques, jamais d'après le numéro (arbitraire)
    centres = pd.DataFrame(scaler.inverse_transform(km.cluster_centers_), columns=profils_train.columns)
    charge = int(centres.mean(axis=1).idxmax())          # centre le plus haut = « jour chargé »
    noms = {charge: "jour chargé", 1 - charge: "jour ordinaire"}

    type_train = pd.Series(km.labels_, index=profils_train.index).map(noms)
    # predict : chaque jour de validation va au centre le plus proche (aucun réapprentissage)
    type_val = pd.Series(km.predict(scaler.transform(profils_val)), index=profils_val.index).map(noms)
    return {"type_train": type_train, "type_val": type_val,
            "centres": centres.rename(index=noms), "noms": noms}


def erreurs_par_type(ana: pd.DataFrame, col_pred: str = "pred", col_base: str = "pred_base") -> pd.DataFrame:
    """Tableau des erreurs par type de jour (modèle contre baseline).

    ana doit contenir la colonne "type_jour" (les instants sans type sont mis de côté).
    col_pred / col_base : colonnes des prédictions du modèle et de la baseline.
    """
    classes = ana.dropna(subset=["type_jour"])
    par_type = classes.groupby("type_jour").apply(lambda g: pd.Series({
        "jours": g["jour"].nunique(),
        "instants": len(g),
        "conso moyenne (Wh)": g["reel"].mean(),
        "MAE modèle": (g["reel"] - g[col_pred]).abs().mean(),
        "RMSE modèle": rmse(g["reel"] - g[col_pred]),
        "MAE baseline": (g["reel"] - g[col_base]).abs().mean(),
        "RMSE baseline": rmse(g["reel"] - g[col_base]),
        "résidu moyen (biais)": (g["reel"] - g[col_pred]).mean(),
    }), include_groups=False)
    # Erreur RELATIVE : la MAE rapportée au niveau de conso du groupe (comparer des jours de niveaux différents)
    par_type["MAE relative (%)"] = 100 * par_type["MAE modèle"] / par_type["conso moyenne (Wh)"]
    par_type["gain RMSE vs baseline (%)"] = 100 * (1 - par_type["RMSE modèle"] / par_type["RMSE baseline"])
    return par_type


def rmse_par_jour(ana: pd.DataFrame, col_pred: str = "pred") -> pd.DataFrame:
    """RMSE de chaque jour classé : montre si l'écart entre les types est net ou noyé dans la variabilité."""
    classes = ana.dropna(subset=["type_jour"])
    return classes.groupby(["jour", "type_jour"]).apply(
        lambda g: rmse(g["reel"] - g[col_pred]), include_groups=False).rename("RMSE").reset_index()


def figure_erreur_par_type(par_type: pd.DataFrame, par_jour: pd.DataFrame, nom: str,
                           c_modele: str, c_baseline: str, c_reel: str):
    """Figure en 2 panneaux : (a) MAE/RMSE par type, modèle contre baseline ; (b) RMSE de chaque jour.

    Renvoie la figure matplotlib (à enregistrer et afficher dans le notebook).
    """
    import matplotlib.pyplot as plt   # import local : src/ reste utilisable sans matplotlib

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.3), gridspec_kw={"width_ratios": [1.3, 1]})

    # (a) MAE et RMSE par type de jour, modèle contre baseline
    x, w = np.arange(2), 0.2
    for i, (col, couleur, motif, lab) in enumerate([
            ("MAE modèle", c_modele, None, f"MAE {nom}"), ("MAE baseline", c_baseline, None, "MAE baseline"),
            ("RMSE modèle", c_modele, "//", f"RMSE {nom}"), ("RMSE baseline", c_baseline, "//", "RMSE baseline")]):
        vals = par_type.loc[ORDRE_TYPES, col]
        barres = ax1.bar(x + (i - 1.5) * w, vals, w, color=couleur if motif is None else "white",
                         edgecolor=couleur, hatch=motif, lw=1.2, label=lab)
        ax1.bar_label(barres, fmt="%.0f", fontsize=8, padding=2)
    ax1.set_xticks(x, [f"{t}\n({int(par_type.loc[t, 'jours'])} jours)" for t in ORDRE_TYPES])
    ax1.set_ylabel("Erreur (Wh)")
    ax1.set_title("(a) Erreur par type de jour — validation")
    ax1.legend(frameon=False, fontsize=8, ncol=2)

    # (b) un point = un jour de la validation
    for i, t in enumerate(ORDRE_TYPES):
        v = par_jour.loc[par_jour["type_jour"] == t, "RMSE"]
        ax2.scatter(np.full(len(v), i) + np.linspace(-0.12, 0.12, len(v)), v, s=28, color=c_modele, alpha=0.7)
        ax2.hlines(v.median(), i - 0.25, i + 0.25, color=c_reel, lw=2)
    ax2.set_xticks([0, 1], ORDRE_TYPES)
    ax2.set_xlim(-0.6, 1.6)
    ax2.set_ylabel(f"RMSE du jour (Wh), {nom}")
    ax2.set_title("(b) RMSE de chaque jour (trait = médiane)")

    fig.tight_layout()
    return fig
