# Projet energie-ml — Prédiction de la consommation des appareils électroménagers

Projet de Machine Learning — Licence IDS4, Faculté des Sciences de Tunis (Université de Tunis El Manar).
Sujet 2 : prévision de la consommation énergétique.

- **Auteurs :** Fares Rmedi et Mohamed Samir Berrached
- **Encadrante :** Pr. Houda Alaya

## Livrables
| Livrable | Où le trouver |
|---|---|
| **Rapport complet** (55 pages) | [`docs/rapport/rapport_complet.pdf`](docs/rapport/rapport_complet.pdf) — sources LaTeX dans `docs/rapport/` |
| Code commun | `src/` |
| Notebooks (avec leurs résultats affichés) | `notebooks/01` à `10`, dans l'ordre ci-dessous |
| Résultats chiffrés et figures | `results/` (`metrics.csv`, `ablations.csv`, `test_final.csv`, `figures/`) |
| Démonstration | `streamlit run app/app.py` |

## Objectif
Prédire, **une heure à l'avance**, la consommation des appareils d'un logement (colonne `Appliances`, en Wh),
avec le dataset UCI
[Appliances Energy Prediction](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction),
puis distinguer des profils de journées par K-Means.

## Installation
```bash
python -m venv .venv
# Windows : .venv\Scripts\activate    |    Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
```

Les données sont téléchargées automatiquement au premier appel de `src.data.load_data()`
et mises en cache dans `data/energydata_complete.csv` (non versionné).

## Ordre d'exécution des notebooks (le fil de la démarche)
Les numéros suivent l'ordre de notre travail : chaque notebook répond à une question posée par le précédent.

1. `01_eda.ipynb` (Fares) — **À quoi ressemblent les données ?** La conso suit l'heure et son propre passé, avec des pics brutaux ; les capteurs y sont peu liés.
2. `02_preprocessing.ipynb` (Fares) — **Comment en faire un problème d'apprentissage sans tricher ?** Features, cible t+1h, test anti-fuite, split chronologique 70/15/15 avec purge.
3. `03_supervised.ipynb` (Samir) — **Quel modèle prévoit le mieux ?** 2 baselines, 5 modèles, réglages par TimeSeriesSplit. Modèle de **référence** : XGBoost (RMSE validation 80,35).
4. `04_kmeans.ipynb` (Fares) — **Existe-t-il des types de journées ?** K-Means sur les profils de conso (jour ordinaire / jour chargé) et sur le contexte sans `Appliances` : la météo n'explique pas la conso.
5. `05_analyse_erreurs.ipynb` (Samir) — **Où et pourquoi le modèle de référence se trompe-t-il ?** Heure, semaine, pics, importance des variables : des hypothèses d'amélioration.
6. `06_analyses.ipynb` (Fares) — **Le modèle de référence se trompe-t-il plus sur les jours chargés ?** Oui, 2,1 fois plus, sans battre la baseline sur ces jours.
7. `07_ablations.ipynb` (Samir) — **Les hypothèses tiennent-elles ?** `log1p`, sans capteurs, sélection, heure légale → configuration retenue (heure légale, 11 colonnes).
8. `08_analyse_erreurs_final.ipynb` (Samir) — **Quel modèle final, et a-t-il progressé ?** XGBoost choisi par validation croisée (`results/config_retenue.json`), RMSE 78,45 ; gain surtout le soir.
9. `09_kmeans_modele_final.ipynb` (Fares) — **Le modèle final fait-il mieux sur les jours chargés ?** Un peu mieux partout, mais l'écart ne se réduit pas : la difficulté des jours chargés (usages en journée) reste entière.
10. `10_evaluation_finale.ipynb` (Samir) — **Les scores tiennent-ils sur des données jamais vues ?** Évaluation unique sur le test, modèles réentraînés sur train + validation : oui, et le classement ne change pas.

Les notebooks 01 à 09 travaillent sur la **validation** ; le test n'est lu qu'**une seule fois**, dans le notebook 10, après le gel des résultats.
Fonctions communes dans `src/` (`modele_final.py` pour le modèle final, `erreurs_jours.py` pour les analyses par type de journée des notebooks 06 et 09).

## Résultats finaux (test, évaluation unique)
Prévision de `Appliances` à t+1h. Configuration gelée : heure légale, 11 colonnes (historique de conso, calendrier,
`lights`, `rv1`), réglages choisis par `TimeSeriesSplit` sur le train. Apprentissage sur train + validation
(16 640 lignes, 12/01 → 07/05/2016), test sur 2 939 lignes (07/05 → 27/05/2016). Détail : `results/test_final.csv`.

| Modèle | MAE (Wh) | RMSE (Wh) | R² | Entraînement (s) | Prédiction (s) |
|---|---|---|---|---|---|
| **XGBoost ★ modèle final** | **39,0** | **76,6** | **0,290** | 1,95 | 0,005 |
| RandomForest | 39,7 | 76,6 | 0,291 | 0,31 | 0,03 |
| KNN | 37,7 | 78,1 | 0,263 | 0,04 | 0,60 |
| DecisionTree | 42,9 | 80,3 | 0,220 | 0,04 | 0,001 |
| SVR | 33,8 | 82,5 | 0,177 | 3,34 | 1,01 |
| *Baseline : moyenne par heure (heure légale)* | *46,1* | *83,9* | *0,149* | — | — |
| *Baseline : persistance* | *46,4* | *101,8* | *−0,252* | — | — |

- Le modèle final (choisi **avant** le test, par validation croisée) bat la meilleure baseline de **8,7 % en RMSE** et
  **15 % en MAE**. RandomForest est à égalité (0,05 Wh d'écart).
- Les scores de validation se confirment sur le test (RMSE validation 78,45 → test 76,64 pour XGBoost) ; même classement.
- Limite : R² ≈ 0,29. L'essentiel de l'erreur vient de **pics soudains** (décisions humaines) que rien n'annonce 1 h avant.
- Réponse à la question de recherche (notebook 07) : c'est l'**historique de consommation** (avec l'heure) qui compte,
  pas les capteurs de température, d'humidité ou de météo.

Les figures sont enregistrées dans `results/figures/` (comparaison finale : `19_test_final.png`).

Démo : `streamlit run app/app.py`

Rapport complet : `docs/rapport/rapport_complet.pdf` (sources LaTeX dans `docs/rapport/`, un chapitre par fichier).
