# Projet ML IDS4 — Prévision de la consommation énergétique (Sujet 2)

## Contexte
Projet de Machine Learning en binôme (IDS4). Sujet complet : docs/sujet.pdf.
Le PDF docs/sujet.pdf contient 7 sujets : nous traitons uniquement le
Sujet 2 « Prévision de la consommation énergétique » (page 5). Les
sections I à VI (méthodes, travail commun, métriques, livrables,
calendrier) s'appliquent à tous les sujets.
Dépôt Classroom : 06/12 minuit. Soutenance : 08/12.
Planning et étapes : docs/ROADMAP.md. Historique et décisions : docs/JOURNAL.md.


## Équipe et répartition
- Personne A (Fares) : EDA, preprocessing, K-Means, démo Streamlit (notebooks 01, 02, 04, app/)
- Personne B (Samir) : baselines, 5 modèles supervisés, comparaison, ablations (notebooks 03, 05, 07)
- Ne jamais modifier le notebook de l'autre ; le code commun va dans src/.

## Décisions figées
- Dataset : Appliances Energy Prediction (UCI), cible `Appliances` (Wh / 10 min)
- Tâche : régression ; modèles : DecisionTree, KNN, SVR, RandomForest, XGBoost + baselines
  (persistance, moyenne par heure)
- Split chronologique 70/15/15, jamais de shuffle ; tuning avec TimeSeriesSplit
- Scaler ajusté sur le train uniquement, dans un Pipeline scikit-learn
- K-Means sur profils journaliers (24 valeurs horaires/jour), sans utiliser la cible pour l'entraînement
  → complété le 28/11 : on garde ce K-Means (profilage de la consommation, conforme au Sujet 2) ET on ajoute
    dans le notebook 04 un 2ᵉ K-Means sur des variables journalières SANS `Appliances` (températures,
    humidités, météo, `lights`), avec la même méthode (normalisation, coude/silhouette/Davies–Bouldin,
    stabilité), puis on examine la consommation de chaque groupe (lecture fidèle du sujet, section III.3)
- Métriques : MAE, RMSE, R² + temps d'entraînement/prédiction ; K-Means : inertie, silhouette,
  Davies–Bouldin, stabilité
- random_state = 42 partout

### Décisions du Café 1
1. Cible : `Appliances` brute ; le log (`log1p`) sera testé plus tard comme amélioration (ablation)
2. Horizon : t+1h → prédire `Appliances` 6 pas de 10 min plus tard (cible = `Appliances.shift(-6)`)
3. Split chronologique 70/15/15 (train/validation/test), jamais de shuffle
4. Features : capteurs + calendrier (heure, jour, week-end) + lags passés (conso à t, t-1h, t-24h,
   moyenne glissante sur la dernière heure) ; on garde `rv1`/`rv2` (témoins de bruit)
   → modifié au Café 2 : `rv1` seule (voir décision 8)

### Décisions tranchées après le Café 1 (26/11)
5. Purge : on retire 6 lignes à chaque frontière du split (fin du train, fin de la validation),
   car leur cible t+1h tombe dans le jeu suivant
6. Variables calendrier (heure, jour, week-end) calculées à t+1h, l'instant prédit (connu à
   l'avance, donc pas de fuite)

### Décisions du Café 2 (27/11)
7. Constantes communes dans `src/config.py` (`HORIZON = 6` pas, `HORIZON_DUREE`, `PAS`, `PURGE`,
   `RANDOM_STATE`) : définies une seule fois, importées partout (src/ et notebooks), jamais redéfinies
8. `rv1` et `rv2` étant strictement identiques, on garde uniquement `rv1` (témoin de bruit) ;
   `rv2` est retirée dans `build_features` (35 features)

### Décisions du Café 3
9. Reproductibilité : XGBoost utilise un nombre de threads **fixe**, `XGB_N_JOBS = 1` (`src/config.py`),
   jamais `n_jobs=-1` (le résultat dépendait du nombre de cœurs). Les `assert` qui comparent des métriques
   utilisent `np.isclose(..., rtol=1e-2)` (1 %), jamais une égalité exacte ; versions des bibliothèques
   fixées dans `requirements.txt` (modifié au café 3 : la tolérance était de 0,1 %, trop stricte d'un PC à l'autre)
10. Configuration retenue (ablations, notebook 07) : heure légale + sans les 24 capteurs (11 colonnes). Modèle final
   choisi par validation croisée sur le train (règle du café 2) : **XGBoost** (RandomForest quasi ex aequo). Décrite une
   seule fois dans `results/config_retenue.json`, construite par `src/modele_final.py` (notebook 08 et démo)
11. **RÉSULTATS GELÉS (29/11)** : évaluation finale faite UNE fois sur le test (notebook 10, `results/test_final.csv`),
   modèles réentraînés sur train + validation. Modèle final XGBoost : MAE 39,0 · RMSE 76,64 · R² 0,290. Ne plus modifier
   la configuration ni les réglages (verrou : empreinte `3b3d0f4a692ae096` dans le notebook 10)

## Mode apprentissage (IMPORTANT)
Nous sommes débutants en ML et voulons apprendre, pas juste livrer.
1. Avant d'implémenter une notion ML, l'expliquer simplement (analogie + pourquoi on en a besoin ici).
2. Coder par petites étapes, avec des commentaires en français.
3. Après chaque étape, poser 1 question de vérification de compréhension.
4. Ajouter chaque nouvelle notion à docs/LEXIQUE.md (définition simple + pourquoi dans ce projet).
5. Signaler tout risque de fuite de données.



## Fin de session
Toujours : mettre à jour docs/JOURNAL.md (date, qui, fait, décisions, blocages, prochaine étape),
puis commit avec un message clair.

