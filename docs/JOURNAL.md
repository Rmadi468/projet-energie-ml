# Journal de bord
<!-- Une entrée par session, la plus récente en haut -->

## 2026-11-25 — Fares — distance (EDA)
- **Fait :** notebook `01_eda.ipynb` (chargement, qualité, sens des colonnes, cible, profils temporels, corrélations, conclusion) ; 4 figures dans `results/figures/` ; 20 notions ajoutées au LEXIQUE ; noms ajoutés dans CLAUDE.md (A = Fares, B = Samir).
- **Décisions :** les corrélations/autocorrélations de l'EDA sont calculées sur le train (70 %) uniquement, pour éviter une fuite. On garde les pics de consommation (vrais usages, pas des erreurs).
- **Blocages / questions :** à discuter au Café 1 : entraîner sur `log1p(Appliances)` (ablation ?) ; encodage cyclique de l'heure ; garder ou retirer les variables redondantes (`T6`/`T_out`, humidités) ; ajout de variables de retard (lags, passé uniquement).
- **Prochaine étape :** Café 1 (26-27/11) : présenter l'EDA à Samir, figer les 4 décisions ; puis notebook 02 (preprocessing).

## 2026-11-25 — Fares — distance
- **Fait :** structure du dépôt (dossiers, CLAUDE.md, README, requirements, docs/), venv + dépendances installées, `src/data.py` avec `load_data()` testé (19 735 lignes × 29 colonnes, du 11/01/2016 au 27/05/2016, pas de 10 min).
- **Décisions :** données non versionnées (`data/` dans .gitignore, téléchargées par `load_data()`) ; numérotation des notebooks 01 à 05 selon la répartition A/B du CLAUDE.md.
- **Blocages / questions :** dans le CSV UCI, date et heure sont collées (`2016-01-1117:00:00`) → corrigé dans `load_data()` avec un format explicite. `docs/sujet.pdf` est encore à ajouter.
- **Prochaine étape :** Café 1 : EDA initiale (notebook 01), valider les 4 décisions figées.

## AAAA-MM-JJ — [Prénom] — [café / distance]
- **Fait :**
- **Décisions :**
- **Blocages / questions :**
- **Prochaine étape :**
