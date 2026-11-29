"""Démo Streamlit — Prévision de la consommation énergétique (Sujet 2, IDS4).

Lancer depuis la racine du projet :
    streamlit run app/app.py

Streamlit relance ce script de haut en bas à chaque clic : tout ce qui est
coûteux (chargement des données, entraînement du modèle) est mis en cache.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

# Le script est dans app/ : on ajoute la racine du projet pour importer src/
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

# Imports après la modification du chemin (noqa : on accepte cet ordre volontaire)
from scipy.stats import mannwhitneyu  # noqa: E402

from src.baselines import HourlyMeanBaseline, PersistenceBaseline  # noqa: E402
from src.clustering import contexte_journalier, kmeans_jours, profils_journaliers  # noqa: E402
from src.config import HORIZON_DUREE, XGB_N_JOBS  # noqa: E402
from src.data import load_data  # noqa: E402
from src.evaluate import compute_metrics  # noqa: E402
from src.features import TARGET  # noqa: E402
from src.modele_final import charger_config, donnees_config, modele_retenu  # noqa: E402
from src.split import chrono_split  # noqa: E402

st.set_page_config(page_title="Prévision de la consommation", page_icon="⚡", layout="wide")


@st.cache_data
def charger_donnees() -> pd.DataFrame:
    """Charge le dataset une seule fois ; les clics suivants réutilisent le cache."""
    return load_data()


@st.cache_resource
def preparer_prevision() -> dict:
    """Entraîne le modèle final (décision 10) et les baselines, UNE seule fois.

    Le modèle n'est PAS recopié ici : il est relu dans results/config_retenue.json et construit
    par src/modele_final.py, exactement comme dans le notebook 08 (une seule source de vérité).
    Fit sur le TRAIN uniquement, prédictions sur la VALIDATION. Le test reste scellé.
    """
    config = charger_config()                 # heure légale, sans capteurs, XGBoost + réglages
    df_f, X_cols = donnees_config(config)     # features + les 11 colonnes retenues
    train, val, _test = chrono_split(df_f)    # _test : on n'y touche pas

    modele = modele_retenu(config)            # pas encore entraîné (XGB_N_JOBS fixe, décision 9)
    modele.fit(train[X_cols], train[TARGET])  # TRAIN uniquement

    # Baselines apprises sur le train elles aussi. Moyenne par heure en heure légale,
    # comme le modèle : sinon la comparaison serait injuste.
    base_cols = ["date", "Appliances"]
    moyenne_h = HourlyMeanBaseline(heure_legale=config["heure_legale"]).fit(
        train[base_cols], train[TARGET])
    persistance = PersistenceBaseline().fit(train[base_cols], train[TARGET])

    # Une ligne par instant t de la validation, avec l'instant prédit (t + 1 h)
    resultats = pd.DataFrame({
        "t": val["date"].to_numpy(),
        "instant_predit": (val["date"] + HORIZON_DUREE).to_numpy(),
        "conso_t": val["Appliances"].to_numpy(),
        "reel": val[TARGET].to_numpy(),
        "xgboost": modele.predict(val[X_cols]),
        "moyenne_heure": moyenne_h.predict(val[base_cols]),
        "persistance": persistance.predict(val[base_cols]),
    })

    # Contrôle de reproductibilité : on doit retrouver le RMSE de results/metrics.csv
    rmse_demo = compute_metrics(resultats["reel"], resultats["xgboost"])["RMSE"]
    metriques = pd.read_csv(ROOT / "results" / "metrics.csv").set_index(["model", "split"])
    rmse_attendu = metriques.loc[(f"{config['modele']} (config. retenue)", "validation"), "RMSE"]
    return {"resultats": resultats, "rmse_demo": rmse_demo, "rmse_attendu": rmse_attendu,
            "config": config, "X_cols": X_cols}


@st.cache_data
def preparer_profils() -> dict:
    """Refait les deux K-Means du notebook 04 (fonctions communes de src/clustering.py).

    Les numéros de cluster de K-Means sont arbitraires : on nomme chaque groupe d'après
    ses caractéristiques (niveau de conso, température, pression), jamais d'après son numéro.
    """
    donnees = load_data()

    # Partie A : profils de consommation, K = 2
    profils = profils_journaliers(donnees)
    lab_a, centres_a = kmeans_jours(profils, 2)
    charge = int(centres_a.mean(axis=1).idxmax())          # le centre le plus haut = « chargé »
    noms_a = {charge: "jour chargé en journée", 1 - charge: "jour ordinaire"}
    groupe_a = pd.Series([noms_a[g] for g in lab_a], index=profils.index)
    centres_a.index = [noms_a[g] for g in range(2)]

    # Partie B : contexte sans Appliances, K = 3
    contexte = contexte_journalier(donnees)
    lab_b, centres_b = kmeans_jours(contexte, 3)
    printemps = int(centres_b["T_ext"].idxmax())            # le plus doux dehors
    reste = [g for g in range(3) if g != printemps]
    gris = min(reste, key=lambda g: centres_b.loc[g, "Press_mm_hg"])  # pression basse = dépression
    sec = [g for g in reste if g != gris][0]                # pression haute = anticyclone
    noms_b = {printemps: "printemps doux", gris: "hiver gris et venteux", sec: "froid sec et calme"}
    groupe_b = pd.Series([noms_b[g] for g in lab_b], index=contexte.index)
    centres_b.index = [noms_b[g] for g in range(3)]

    return {"profils": profils, "groupe_a": groupe_a, "centres_a": centres_a,
            "contexte": contexte, "groupe_b": groupe_b, "centres_b": centres_b}


# --------------------------------------------------------------------------
# Navigation : une page = un bloc if/elif plus bas
# --------------------------------------------------------------------------
PAGES = ["Données", "Profils de journées (K-Means)", "Prévision t+1h", "Résultats finaux (test)"]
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
    st.write(
        "Deux regroupements **K-Means** des 136 jours complets (notebook 04), sans jamais "
        "utiliser la cible t+1h : par **forme de consommation**, puis par **contexte** "
        "(météo, climat intérieur, éclairage) **sans regarder la consommation**."
    )
    prof = preparer_profils()
    profils, groupe_a, groupe_b = prof["profils"], prof["groupe_a"], prof["groupe_b"]
    onglet_a, onglet_b = st.tabs(["Types de consommation (K = 2)", "Types de temps (K = 3)"])

    # --- Partie A : formes de consommation ------------------------------------
    with onglet_a:
        tailles_a = groupe_a.value_counts()
        c1, c2 = st.columns(2)
        c1.metric("Jours ordinaires", int(tailles_a["jour ordinaire"]))
        c2.metric("Jours chargés en journée", int(tailles_a["jour chargé en journée"]))

        courbes = prof["centres_a"].T.copy()
        courbes["moyenne de tous les jours"] = profils.mean().values
        courbes.index = range(24)
        courbes.index.name = "heure"
        st.line_chart(courbes, y_label="Wh moyen / 10 min")
        st.caption("Jour type de chaque groupe. Le « jour chargé » consomme beaucoup de 8 h à 18 h "
                   "(quelqu'un à la maison) ; le « jour ordinaire » n'a qu'un pic le soir. "
                   "Ce n'est pas semaine contre week-end : environ 28 % de week-ends dans chaque groupe.")

        # Explorer un jour précis
        jour_a = st.selectbox("Voir un jour précis", profils.index.date,
                              format_func=lambda d: d.strftime("%A %d/%m/%Y"))
        nom_groupe = groupe_a[pd.Timestamp(jour_a)]
        comparaison = pd.DataFrame({
            "ce jour": profils.loc[pd.Timestamp(jour_a)].values,
            f"jour type « {nom_groupe} »": prof["centres_a"].loc[nom_groupe].values,
        })
        comparaison.index.name = "heure"
        st.write(f"Groupe de ce jour : **{nom_groupe}**")
        st.line_chart(comparaison, y_label="Wh moyen / 10 min")

        st.info("Structure faible (silhouette 0,26) : les journées forment un continuum plutôt que "
                "des familles nettes. Le découpage est cependant très stable (ARI médian 1,00).")

    # --- Partie B : types de temps et consommation ------------------------------
    with onglet_b:
        st.write("Groupes formés **sans `Appliances`**, à partir de 8 variables de contexte. "
                 "On regarde la consommation **après coup** (variable externe).")
        centres_b = prof["centres_b"].rename(columns={
            "T_int": "T intérieure (°C)", "RH_int": "Humidité int. (%)", "T_ext": "T extérieure (°C)",
            "RH_ext": "Humidité ext. (%)", "Press_mm_hg": "Pression (mm Hg)",
            "Windspeed": "Vent (m/s)", "Visibility": "Visibilité (km)", "lights": "Éclairage (Wh)"})
        centres_b.insert(0, "jours", groupe_b.value_counts().reindex(centres_b.index).values)
        st.dataframe(centres_b.style.format("{:.1f}", subset=centres_b.columns[1:]))

        # Consommation de chaque groupe de contexte
        conso_jour = profils.mean(axis=1)
        st.subheader("Ces types de temps consomment-ils différemment ?")
        st.bar_chart(conso_jour.groupby(groupe_b).mean().rename("Wh moyen / 10 min"))

        # Comparaison sur la même période (janvier-mars) pour neutraliser la saison
        hiver = conso_jour.index.month <= 3
        gris = conso_jour[(groupe_b == "hiver gris et venteux").values & hiver]
        sec = conso_jour[(groupe_b == "froid sec et calme").values & hiver]
        p_val = mannwhitneyu(gris, sec, alternative="two-sided").pvalue
        st.write(f"Même période (janvier-mars) : « hiver gris » médiane **{gris.median():.0f} Wh** "
                 f"contre « froid sec » **{sec.median():.0f} Wh**, test de Mann–Whitney "
                 f"**p = {p_val:.2f}**.")
        st.info("Nous n'avons **pas détecté** d'effet du type de temps sur la consommation (un effet "
                "modeste ne peut pas être exclu avec une quarantaine de jours par groupe). C'est cohérent "
                "avec les modèles supervisés, où les capteurs pèsent très peu : la consommation semble "
                "surtout dictée par le comportement des occupants.")

        # Profil horaire par type de temps : révèle le décalage d'heure d'été
        par_temps = profils.groupby(groupe_b.values).mean().T
        par_temps.index = range(24)
        par_temps.index.name = "heure"
        st.line_chart(par_temps, y_label="Wh moyen / 10 min")
        st.caption("Au « printemps doux » (avril-mai), le pic du soir arrive 1 h plus tôt : les "
                   "horodatages du dataset ne passent pas à l'heure d'été (27/03/2016), alors que les "
                   "habitants, eux, y passent.")


# --------------------------------------------------------------------------
# Page 3 : prévision d'un scénario (baselines, puis meilleur modèle de Samir)
# --------------------------------------------------------------------------
elif page == "Prévision t+1h":
    st.title("Prévision à 1 heure")
    st.write(
        "**Scénario :** on se place à un instant *t* et on demande au modèle la consommation "
        "**une heure plus tard**. Le modèle ne voit que ce qui est connu à *t* : la consommation "
        "récente, l'éclairage et l'heure (légale) qu'il sera à *t* + 1 h. Les 24 capteurs de "
        "température et d'humidité ont été retirés : ils n'aidaient pas (ablations, notebook 07)."
    )

    with st.spinner("Entraînement du modèle (une seule fois)…"):
        prev = preparer_prevision()
    res = prev["resultats"]

    # Garde-fou : la démo doit reproduire le notebook 08 à 1 % près (décision 9 : rtol=1e-2,
    # versions fixées dans requirements.txt ; il reste un petit écart possible selon le processeur).
    if not np.isclose(prev["rmse_demo"], prev["rmse_attendu"], rtol=1e-2):
        st.error(f"Le modèle de la démo ne reproduit pas le notebook 08 "
                 f"(RMSE {prev['rmse_demo']:.2f} au lieu de {prev['rmse_attendu']:.2f}).")

    st.caption(
        "Période jouable : la **validation** (16/04 → 07/05/2016), que le modèle n'a pas vue à "
        "l'entraînement (appris sur le train seul, comme au notebook 08). Les scores sur le test, "
        "lus une seule fois au notebook 10, sont sur la page « Résultats finaux (test) »."
    )

    # --- Choix de l'instant t ---------------------------------------------
    jours_dispo = sorted(pd.Series(res["t"]).dt.date.unique())
    col_j, col_h = st.columns([2, 3])
    jour = col_j.selectbox("Jour", jours_dispo, index=min(4, len(jours_dispo) - 1),
                           format_func=lambda d: d.strftime("%A %d/%m/%Y"))
    instants_du_jour = res[pd.Series(res["t"]).dt.date == jour]
    choix_heures = pd.Series(instants_du_jour["t"]).dt.strftime("%H:%M").tolist()
    heure = col_h.select_slider("Instant t (on prédit t + 1 h)", options=choix_heures,
                                value="17:00" if "17:00" in choix_heures else choix_heures[0])
    ligne = instants_du_jour.iloc[choix_heures.index(heure)]

    # --- Résultat du scénario -----------------------------------------------
    st.subheader(f"À {ligne['t']:%H:%M}, prévision pour {ligne['instant_predit']:%H:%M}")
    c0, c1, c2, c3 = st.columns(4)
    c0.metric("Conso mesurée à t", f"{ligne['conso_t']:.0f} Wh")
    c1.metric("Réel à t + 1 h", f"{ligne['reel']:.0f} Wh")
    for col, nom, cle in [(c2, "XGBoost", "xgboost"), (c3, "Baseline moyenne par heure", "moyenne_heure")]:
        erreur = ligne[cle] - ligne["reel"]
        col.metric(nom, f"{ligne[cle]:.0f} Wh", delta=f"erreur {erreur:+.0f} Wh",
                   delta_color="off")
    st.caption(f"Persistance (« comme maintenant ») : {ligne['persistance']:.0f} Wh, "
               f"erreur {ligne['persistance'] - ligne['reel']:+.0f} Wh.")

    # --- La journée entière : réel contre prévisions -------------------------
    st.subheader("Toute la journée : réel contre prévisions")
    journee = res[pd.Series(res["instant_predit"]).dt.date == jour].set_index("instant_predit")
    st.line_chart(
        journee[["reel", "xgboost", "moyenne_heure"]].rename(columns={
            "reel": "réel", "xgboost": "XGBoost", "moyenne_heure": "moyenne par heure"}),
        y_label="Wh / 10 min",
    )
    st.caption("Chaque point = la prévision faite 1 h avant. Le modèle suit le rythme de la journée, "
               "mais ne sait pas anticiper les pics soudains : ils dépendent d'un usage qu'aucune "
               "variable n'annonce (notebook 08). Son apport sur la baseline se voit surtout de 8 h "
               "à 17 h ; le soir, la moyenne par heure fait presque aussi bien.")

    # --- Bilan sur toute la validation ----------------------------------------
    with st.expander("Bilan sur toute la période de validation"):
        bilan = pd.DataFrame({
            nom: compute_metrics(res["reel"], res[cle])
            for nom, cle in [("XGBoost", "xgboost"), ("Moyenne par heure", "moyenne_heure"),
                             ("Persistance", "persistance")]
        }).T[["MAE", "RMSE", "R2"]]
        st.dataframe(bilan.style.format("{:.2f}"))
        cfg = prev["config"]
        st.caption(f"Modèle final (results/config_retenue.json) : {cfg['modele']}, choisi par "
                   f"{cfg['choisi_par']}. Réglages : {cfg['params']}. "
                   f"{len(prev['X_cols'])} colonnes : {', '.join(prev['X_cols'])}. "
                   f"RMSE de la démo : {prev['rmse_demo']:.2f} ; results/metrics.csv : "
                   f"{prev['rmse_attendu']:.2f} (XGB_N_JOBS = {XGB_N_JOBS}).")
        st.caption("La moyenne par heure est elle aussi calculée en heure légale, comme le modèle.")


# --------------------------------------------------------------------------
# Page 4 : résultats finaux sur le test (décision 11, résultats gelés)
# --------------------------------------------------------------------------
elif page == "Résultats finaux (test)":
    st.title("Résultats finaux sur le test")
    st.write(
        "Le **test** (07/05 → 27/05/2016) a été lu **une seule fois**, au notebook 10, après avoir "
        "figé la configuration. Chaque modèle a été réentraîné sur **train + validation**. "
        "Cette page **recopie** `results/test_final.csv` : elle ne relit pas le test et ne "
        "recalcule rien."
    )

    # Lecture du procès-verbal du notebook 10 (aucun calcul sur le test ici)
    finaux = pd.read_csv(ROOT / "results" / "test_final.csv")
    final = finaux[finaux["modele_final"]].iloc[0]                       # la ligne XGBoost
    baselines = finaux[finaux["model"].str.startswith(("Persistance", "Moyenne"))]
    meilleure_base = baselines.loc[baselines["RMSE"].idxmin()]            # la plus dure à battre

    # Chiffres clés du modèle final et gain sur la meilleure baseline
    gain_rmse = 1 - final["RMSE"] / meilleure_base["RMSE"]
    gain_mae = 1 - final["MAE"] / meilleure_base["MAE"]
    c1, c2, c3 = st.columns(3)
    c1.metric(f"{final['model']} : MAE", f"{final['MAE']:.1f} Wh",
              delta=f"{-gain_mae:+.0%} vs baseline", delta_color="inverse")
    c2.metric(f"{final['model']} : RMSE", f"{final['RMSE']:.2f} Wh",
              delta=f"{-gain_rmse:+.1%} vs baseline", delta_color="inverse")
    c3.metric(f"{final['model']} : R²", f"{final['R2']:.3f}")
    st.caption(f"Baseline de référence : « {meilleure_base['model']} » "
               f"(RMSE {meilleure_base['RMSE']:.2f} Wh). {len(finaux)} modèles comparés, "
               f"{int(final['n_eval'])} instants de test, empreinte de la configuration "
               f"`{final['empreinte_config']}`.")

    # Tableau complet, trié du meilleur au moins bon RMSE
    tableau = (finaux.set_index("model")[["MAE", "RMSE", "R2", "train_time_s", "predict_time_s"]]
               .sort_values("RMSE")
               .rename(columns={"train_time_s": "entraînement (s)", "predict_time_s": "prédiction (s)"}))
    tableau.index = [f"{m} ★ modèle final" if m == final["model"] else m for m in tableau.index]
    st.dataframe(tableau.style.format({"MAE": "{:.1f}", "RMSE": "{:.2f}", "R2": "{:.3f}",
                                       "entraînement (s)": "{:.3f}", "prédiction (s)": "{:.4f}"}))

    st.subheader("RMSE sur le test (plus bas = mieux)")
    st.bar_chart(tableau["RMSE"], y_label="RMSE (Wh)", horizontal=True)

    # Validation contre test : les scores tiennent-ils hors de l'échantillon de réglage ?
    figure = ROOT / "results" / "figures" / "19_test_final.png"
    if figure.exists():
        st.subheader("Validation contre test")
        st.image(str(figure))
    st.info(
        "**Les scores tiennent** : les 5 modèles font même un peu mieux sur le test que sur la "
        "validation, avec le même classement. RandomForest est à égalité (0,05 Wh de RMSE en "
        "moins) mais le modèle final reste XGBoost : il a été choisi **avant** de lire le test, "
        "par validation croisée sur le train. Le rechoisir maintenant, ce serait utiliser le test "
        "pour régler le modèle (fuite)."
    )
