# Journal de bord
<!-- Une entrée par session, la plus récente en haut -->

## 2026-11-28/29 — Samir — distance (relecture du projet, branche `partie-b`)
- **Fait :** relecture guidée, sans modifier le code : `src/config.py`, `data.py`, `features.py`, `split.py`, `baselines.py`, `evaluate.py`, puis notebook 03 sections 1 à 7 (baselines, 5 modèles par défaut, train vs validation). Points clarifiés : le rôle de `fit` / `predict`, le fait que c'est `evaluate_model` qui entraîne tous les modèles (baselines comprises), et la relation entre `src/` (les outils) et les notebooks (qui les appellent).
- **Piste pour le café 3 (remarquée par un ami) : le changement d'heure du 27/03/2016.** Les horodatages semblent rester à l'heure d'hiver : à partir du 27/03, tout le profil journalier recule d'une heure (pic du soir à 18 h avant, 17 h après ; pic du matin 11 h → 10 h). Le train mélange donc ~7 semaines « hiver » et ~3 semaines « été », ce qui brouille le pic, alors que validation et test sont entièrement « été ». Cohérent avec l'analyse des erreurs : presque aucun gain à 17-18 h.
  - Idée : calculer `hour`, `hour_sin`, `hour_cos` à l'**heure légale** (capteurs en UTC+1 fixe → heure de Bruxelles), en **remplacement** et non en ajout, et tester en ablation (avec / sans).
  - Appliquer la même heure à la baseline « moyenne par heure », sinon la comparaison est injuste.
  - Pas de fuite (date du changement connue à l'avance) ; la justification doit s'appuyer sur le **train seul** (mars contre avril).
  - Gain attendu : réel mais modeste (l'heure seule explique ~11 % de la variance, R² de la baseline ; l'essentiel de l'erreur vient de pics soudains).
  - Vérifier dans l'article original s'il en parle avant de l'écrire dans le rapport.
- **Décisions :** aucune ; l'heure légale touche `src/features.py` (code commun) → à décider avec Fares au café 3.
- **Blocages / questions :** aucun.
- **Prochaine étape :** relire notebook 03 sections 8 à 10 et le notebook 05 ; café 3 : ablations (sans capteurs, log1p, heure légale), fusion `partie-b` → `main`, évaluation unique sur le test.

## 2026-11-27 (soir) — Samir — distance (tuning final + analyse des erreurs, branche `partie-b`)
- **Fait :**
  - `partie-b` poussée sur GitHub (pas de PR : fusion prévue au café 3) ; stash inutile de `main` supprimé.
  - Notebook 03, section 9 « tuning final » : grilles poussées du côté où les meilleurs réglages touchaient le bord, même juge (TimeSeriesSplit sur le train, `gap=PURGE`, RMSE). Les 5 modèles s'améliorent en CV et en validation. Réglages gagnants enregistrés dans `results/best_params.json`.
  - Nouveau `notebooks/05_analyse_erreurs.ipynb` sur XGBoost (final), validation uniquement : prédit/réel, erreur par heure, semaine/week-end, pics/normal, 10 pires erreurs, erreur par jour, importance par permutation. Figures `06` à `10` dans `results/figures/`.
  - LEXIQUE : tuning final, `min_child_weight`, résidu, analyse des erreurs, prédictions écrasées, importance par permutation.
- **Résultats (validation, final) :** **XGBoost RMSE 80,4 / R² 0,205 / MAE 42,4** (meilleur, CV 90,1) ; RandomForest 81,5 / 0,182 ; KNN 83,7 / 0,137 ; SVR 84,2 / 0,126 ; DecisionTree 85,7 / 0,095. Baseline : 85,1 / 0,108. 4 modèles sur 5 la battent.
  - Analyse : les pics > 200 Wh = 7,5 % des lignes mais 77 % de l'erreur au carré ; le modèle ne prédit jamais plus de 242 Wh ; les pires erreurs sont des pics soudains (30 Wh → 780 Wh en 1 h). Gain net en milieu de journée et en semaine, presque nul aux heures de pics et le week-end. Le modèle utilise la conso récente et l'heure ; capteurs ≈ 0 ; `rv1` = 0.
- **Décisions :** meilleur modèle actuel = XGBoost (final), devant RandomForest (écart faible) — à confirmer avec Fares au café 3. Pas d'ablation ce soir (prévues au café 3).
- **Blocages / questions :** quelques réglages encore au bord (XGBoost profondeur 2 / 100 arbres, SVR ε = 20) : arrêt volontaire, gains devenus minimes.
- **Prochaine étape :** café 3 : fusion `partie-b` → `main`, ablations (sans capteurs, cible `log1p`, éventuellement lags plus fins avec Fares), puis résultats gelés et évaluation unique sur le test.

## 2026-11-27 — Samir — café 2 (corrections communes + 5 modèles, branche `partie-b`)
- **Fait :**
  - Git : `main` à jour ; `partie-b` mise à jour avec `main` (fast-forward, récupère `features.py`/`split.py`). Une modif sans contenu du notebook 03 sur `main` (numéros d'exécution) est restée dans `git stash`.
  - `src/config.py` : `HORIZON = 6`, `HORIZON_DUREE`, `PAS`, `PURGE`, `RANDOM_STATE` ; remplace les 3 définitions de l'horizon (features, split, baselines) ; notebooks 02 et 03 branchés dessus (notebook 02 de Fares : imports seulement + un assert `rv2` absent, tous les assert passent).
  - `rv2` retirée dans `build_features` (doublon de `rv1`) → 35 features.
  - Notebook 03 : split provisoire remplacé par `build_features` + `chrono_split` ; baselines recalculées (Persistance MAE 50,4 / R² −0,47 ; Moyenne par heure MAE 47,7 / RMSE 85,1 / R² 0,108).
  - 5 modèles par défaut (KNN et SVR en Pipeline avec StandardScaler) : aucun ne bat la moyenne par heure ; scores train vs validation → fort surapprentissage des arbres (DecisionTree R² train 1,00 / val −1,55), sous-apprentissage du SVR.
  - Réglage avec `GridSearchCV` + `TimeSeriesSplit(n_splits=5, gap=PURGE)` sur le train, critère RMSE, petites grilles, `n_jobs=-1` (solution à la lenteur du SVR, C plafonné à 300). 7 min.
  - `results/metrics.csv` : 22 lignes (défaut/réglé × validation/train + baselines), aucune ligne test.
  - LEXIQUE : 5 modèles, StandardScaler, Pipeline, sur/sous-apprentissage, CV, TimeSeriesSplit, gap, GridSearchCV, régularisation, bord de grille, dérive de saison.
- **Résultats (validation, réglés) :** RandomForest RMSE 82,2 / R² 0,168 (meilleur) ; XGBoost 82,5 / 0,162 ; KNN 83,8 / 0,136 ; SVR 85,1 / 0,109 (meilleure MAE 35,7) ; DecisionTree 86,0 / 0,089. 4 modèles sur 5 battent la moyenne par heure sur les 3 métriques, gain modeste.
- **Décisions :** critère de réglage = RMSE (la MAE favorise le modèle « prudent » qui prédit ≈ médiane) — à valider avec Fares. Décisions 7 et 8 ajoutées dans CLAUDE.md (config.py, rv1 seule).
- **Blocages / questions :**
  - les capteurs de la maison font surapprendre les arbres (changement de saison hiver → printemps) : test exploratoire sans capteurs → RF MAE 42,7 / R² 0,20 ;
  - meilleurs réglages au bord des grilles (côté prudent) ;
  - `n_train` absent des lignes `train` de metrics.csv (cosmétique).
- **Prochaine étape :** relecture complète du projet avec Samir (métriques, démarche, résultats) ; puis notebook 05 : ablations (sans capteurs, cible `log1p`, grilles élargies), avec Fares.

## 2026-11-27 — Fares — café 2 (fusion `partie-a` → `main`)
- **Fait :**
  - État des branches : `partie-b` = `main` (734cbad, le travail de Samir est déjà fusionné) ; `partie-a` a 2 commits d'avance (features, split, notebook 02, réexécution du notebook 01).
  - `git merge main` dans `partie-a` : « Already up to date » (`main` était déjà ancêtre de `partie-a`).
  - Notebooks 02 et 03 réexécutés de bout en bout (nbconvert) : **tous les `assert` passent** ; les métriques des baselines (MAE, RMSE, R²) sont identiques au chiffre près, seuls les temps changent (`results/metrics.csv` non recommité).
  - `partie-a` poussée sur GitHub, prête pour la Pull Request `partie-a` → `main`.
- **Décisions :** aucune nouvelle.
- **Blocages / questions :** toujours ouverts : horizon défini à 3 endroits ; notebook 03 à basculer sur `build_features` + `chrono_split` ; `rv1`/`rv2` en double.
- **Prochaine étape :** Samir relit et approuve la PR, puis fusion ; ensuite chacun repart de `main` à jour (notebook 04 K-Means pour Fares, notebook 05 modèles pour Samir).

## 2026-11-26 — Fares — distance (features + split, branche `partie-a`)
- **Fait :**
  - `src/features.py` : `add_lag_features` (`lag_1h`, `lag_24h`, `rolling_1h`, avec un contrôle du pas régulier de 10 min), `add_calendar_features` (`hour`, `day_of_week`, `is_weekend`, `hour_sin`/`hour_cos` de l'instant prédit), `add_target` (seul `shift(-6)` du projet), `build_features` (enchaîne tout et supprime 150 lignes de bord : 144 au début, 6 à la fin) et `feature_columns` (36 features, sans `date` ni `target`).
  - `src/split.py` : `chrono_split` 70/15/15 avec purge de 6 lignes à chaque frontière et 4 `assert` anti-fuite. Train 13 703 lignes (12/01 → 16/04), validation 2 931 (16/04 → 07/05), test 2 939 (07/05 → 27/05).
  - `notebooks/02_preprocessing.ipynb` : chaque colonne vérifiée par sa date et **test du futur modifié** (toutes les mesures après T remplacées par 9999 → les 36 features restent identiques avant T, seules les 6 cibles de la dernière heure changent). Tous les `assert` passent.
  - Relecture du code de Samir (baselines, evaluate, notebook 03) : **cohérent** avec les deux décisions (sa purge retire bien 6 lignes par frontière ; la moyenne par heure utilise l'heure de t+1h).
  - LEXIQUE : lignes de bord, calendrier de l'instant prédit, test du futur modifié, `assert`.
- **Décisions (ajoutées dans CLAUDE.md) :** purge de 6 lignes à chaque frontière ; variables calendrier calculées à t+1h. Ajout proposé : encodage cyclique `hour_sin`/`hour_cos` en plus de `hour` (à valider avec Samir, ablation possible).
- **Blocages / questions (pour le café 2) :**
  - l'horizon est défini à 3 endroits (`baselines.HORIZON`, `STEPS` du notebook 03, `features.HORIZON_STEPS`) → n'en garder qu'un ;
  - le notebook 03 doit passer à `build_features` + `chrono_split` + `feature_columns` (ses frontières vont légèrement bouger, il faudra recalculer les baselines) ;
  - `rv1` et `rv2` étant identiques, elles comptent double dans les features (gênant pour KNN et SVR) ;
  - Samir a poussé son travail directement sur `main` et pas sur `partie-b`.
- **Prochaine étape :** café 2 (29-30/11) : fusion de `partie-a`, puis branchement du notebook 03 sur `src/split.py` ; ensuite, côté A, K-Means sur les profils journaliers (notebook 04).

## 2026-11-26 — Samir — distance (évaluation + baselines)
- **Fait :**
  - `src/evaluate.py` : `compute_metrics` (MAE, RMSE, R², garde-fous tailles/NaN), `evaluate_model` (fit/predict chronométrés), `save_results` (écrit `results/metrics.csv`, remplace la ligne d'un même modèle/jeu → pas de doublons).
  - `src/baselines.py` : `PersistenceBaseline` (ŷ = conso à t) et `HourlyMeanBaseline` (moyenne du train à l'heure de t+1h), interface fit/predict comme scikit-learn.
  - `notebooks/03_supervised.ipynb` : cible t+1h, split chronologique provisoire 70/15/15 avec purge, asserts anti-fuite, baselines évaluées sur la validation, figure `results/figures/05_baselines_semaine.png`.
  - LEXIQUE (R², fit/predict, temps, lazy learner, purge, double pénalité…) ; questions de compréhension notées localement.
- **Résultats (validation) :** Persistance MAE 51,8 / RMSE 111,6 / R² −0,46 ; Moyenne par heure MAE 48,6 / RMSE 87,3 / R² 0,11. La persistance est pénalisée deux fois par les pics courts (reproduits avec 1 h de retard). **Barre à battre : MAE < 48,6, RMSE < 87,3, R² > 0,11.**
- **Décisions (provisoires, à valider au café 2) :** purge des 6 lignes de frontière train/val et val/test (cible t+1h dans le jeu suivant) ; la moyenne par heure utilise l'heure de l'instant prédit (t+1h), connue à l'avance → pas de fuite.
- **Blocages / questions :** split provisoire à remplacer par `src/split.py` de Fares ; trancher purge oui/non et calendrier à t ou t+1h.
- **Prochaine étape :** séance de compréhension ; ajouter éventuellement une baseline « même heure la veille » (t−24h) ; café 2 : fusion avec `partie-a`, puis tuning des 5 modèles.


## 2026-11-25 — Fares & Samir — café 1
- **Fait :**
  - Présentation et relecture de l'EDA (`notebooks/01_eda.ipynb`, 4 figures dans `results/figures/`).
  - 4 décisions figées, ajoutées dans CLAUDE.md ; LEXIQUE complété (horizon, train/validation/test, features, lag, moyenne glissante, fuite de données, log, variables placebo…).
- **Décisions :**
  1. Cible : `Appliances` brute ; le log sera testé plus tard comme amélioration.
  2. Horizon : t+1h (prédire la consommation 6 pas de 10 min plus tard).
  3. Split chronologique 70/15/15, jamais de shuffle.
  4. Features : capteurs + calendrier (heure, jour, week-end) + lags passés (conso à t, t-1h, t-24h, moyenne glissante sur 1h) ; on garde `rv1`/`rv2`.
- **Conclusions de l'EDA (5 points) :**
  1. Données propres et régulières : 19 735 mesures du 11/01 au 27/05/2016, pas fixe de 10 min, 0 valeur manquante, 0 doublon.
  2. Cible très asymétrique : médiane 60 Wh, moyenne 98, max 1 080, ~10 % de pics > 200 Wh (skewness 3,4 → 1,2 après log) ; mesurée par paliers de 10 Wh. On garde les pics (vrais usages).
  3. Fort rythme journalier (~48 Wh à 3 h → ~190 Wh à 18 h) ; effet du jour de la semaine faible.
  4. Corrélations linéaires faibles avec les variables (max r = 0,23 pour `lights`), mais forte autocorrélation (0,76 à 10 min) → les lags et la persistance seront forts.
  5. Variables redondantes : `T6` ≈ `T_out` (r = 0,97), humidités entre elles (0,85–0,90) → scaler dans un Pipeline pour KNN/SVR.
- **Vérification rv1 == rv2 :** `(df["rv1"] == df["rv2"]).all()` → **True**. Les deux colonnes sont strictement identiques (une seule variable placebo, dupliquée), corrélation avec la cible ≈ −0,009 (bruit pur). On les garde comme témoins de sur-apprentissage.
- **Répartition jusqu'au café 2 :**
  - **Personne A (Fares) — branche `partie-a` :**
    - `src/features.py` : variables calendrier (heure, jour, week-end), lags passés (t, t-1h, t-24h, moyenne glissante 1h) avec `shift()`, cible décalée t+1h, suppression des lignes vides
    - `src/split.py` : découpage chronologique 70/15/15
    - `notebooks/02_preprocessing.ipynb` qui les utilise et **vérifie** qu'aucune feature n'utilise d'information future
  - **Personne B (Samir) — branche `partie-b` :**
    - `src/evaluate.py` : MAE, RMSE, R², temps d'entraînement et de prédiction, sauvegarde dans `results/metrics.csv`
    - `notebooks/03_supervised.ipynb` avec les 2 baselines (persistance et moyenne par heure de la journée)
    - en attendant `src/features.py`, utiliser un split chronologique simple, à remplacer ensuite
- **Blocages / questions :** à trancher : retirer ou non les 6 lignes à la frontière train/validation (leur cible t+1h tombe dans la validation) ; variables calendrier calculées à t ou à t+1h.
- **Prochaine étape :** chacun sur sa branche ; fusion au café 2 (29-30/11).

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
