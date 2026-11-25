# Projet energie-ml — Prédiction de la consommation des appareils électroménagers

## Objectif
Prédire la consommation énergétique des appareils d'un logement (colonne `Appliances`, en Wh)
à partir des conditions intérieures/extérieures, avec le dataset UCI
[Appliances Energy Prediction](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction).

## Installation
```bash
python -m venv .venv
# Windows : .venv\Scripts\activate    |    Linux/macOS : source .venv/bin/activate
pip install -r requirements.txt
```

Les données sont téléchargées automatiquement au premier appel de `src.data.load_data()`
et mises en cache dans `data/energydata_complete.csv` (non versionné).

## Ordre d'exécution des notebooks
1. `notebooks/01_eda.ipynb` — exploration des données (A)
2. `notebooks/02_preprocessing.ipynb` — preprocessing et features (A)
3. `notebooks/03_supervised.ipynb` — baselines (persistance, moyenne par heure) et pipeline d'évaluation (B)
4. `notebooks/04_kmeans.ipynb` — clustering K-Means des profils journaliers (A)
5. `notebooks/05_modeles.ipynb` — 5 modèles supervisés, comparaison, ablations (B)

Les figures finales sont enregistrées dans `results/figures/`.

Démo : `streamlit run app/app.py`
