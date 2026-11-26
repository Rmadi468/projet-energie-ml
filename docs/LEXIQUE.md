# Lexique ML du projet
<!-- Format : notion — définition simple — pourquoi c'est utile dans NOTRE projet -->

## Notebook 01 — EDA

- **EDA (analyse exploratoire)** — regarder et résumer les données avant tout modèle (tailles, types, distributions, liens). — Chaque constat guide un choix : métriques, variables, modèles.
- **Série temporelle / pas de temps** — données ordonnées dans le temps ; le pas est l'écart entre deux mesures. — Ici 10 min, toujours régulier : « la mesure précédente » et « l'heure » ont un sens fiable.
- **Valeur manquante (NaN)** — case vide dans le tableau. — Aucune ici → pas d'imputation. Si on en avait, l'imputation devrait être apprise sur le train seulement.
- **Doublon** — ligne présente plusieurs fois. — Aucun ici ; un doublon à cheval sur train et test serait une fuite.
- **Distribution** — fréquence de chaque valeur d'une variable (ce que montre un histogramme). — Celle de `Appliances` dicte le choix des métriques.
- **Distribution asymétrique (skewness)** — beaucoup de petites valeurs, quelques très grandes : longue queue d'un côté. Skewness = 0 si symétrique, > 0 si queue à droite. — `Appliances` a une skewness de 3,4 : les pics rares pèsent lourd dans les erreurs.
- **Moyenne vs médiane** — la moyenne est tirée par les extrêmes, la médiane (valeur du milieu) non. — Médiane 60 Wh contre moyenne 98 Wh : la « consommation typique » est la médiane.
- **Transformation log (log1p)** — appliquer log(1 + x) pour écraser les grandes valeurs ; on revient à l'échelle d'origine avec expm1. — Rend la cible plus symétrique (skewness 3,4 → 1,2). Décision Café 1 : on modélise la cible brute d'abord, le log sera une amélioration testée ensuite (métriques toujours calculées en Wh, après expm1).
- **Valeur extrême (outlier)** — observation très éloignée des autres. — Les pics > 200 Wh (~10 %) sont de vrais usages : on les garde, ce sont eux les plus durs à prédire.
- **MAE / RMSE (rappel)** — erreur absolue moyenne / racine de l'erreur quadratique moyenne. — La RMSE met les erreurs au carré, donc elle est dominée par les pics ; d'où le fait de rapporter les deux.
- **Saisonnalité** — motif qui se répète à intervalle fixe (jour, semaine, année). — Fort cycle journalier (×4 entre 3 h et 18 h), cycle hebdomadaire faible → l'heure est une variable clé.
- **Encodage cyclique (sin/cos)** — représenter l'heure par sin(2π·h/24) et cos(2π·h/24) pour que 23 h et 0 h soient proches. — Évite que KNN/SVR croient 23 h et 0 h très éloignées.
- **Corrélation de Pearson (r)** — mesure de -1 à +1 de l'alignement de deux variables sur une droite. Ne mesure ni la causalité, ni les liens non linéaires, et est sensible aux extrêmes. — Toutes faibles avec la cible (max 0,23 pour `lights`) → besoin de modèles non linéaires.
- **Corrélation de Spearman** — corrélation calculée sur les rangs ; capte les liens « qui montent » même non linéaires, résiste aux extrêmes. — Plus élevée que Pearson ici (`lights` 0,35) : les liens existent mais ne sont pas droits.
- **Corrélation ≠ causalité** — deux variables liées peuvent avoir une cause commune. — `lights` et `Appliances` montent ensemble car les deux reflètent la présence/activité des habitants.
- **Autocorrélation** — corrélation d'une série avec elle-même décalée dans le temps. — 0,76 à 10 min : le passé récent de la cible est le meilleur indice → variables de retard + baseline de persistance.
- **Variable de retard (lag)** — valeur passée de la cible utilisée comme variable (`shift(1)` = 10 min avant, `shift(6)` = 1 h avant, `shift(144)` = 24 h avant). — Décision Café 1 : conso à t, t-1h, t-24h + moyenne glissante sur la dernière heure. Seuls les décalages positifs (le passé) sont autorisés : `shift(-k)` = fuite.
- **Redondance / multicolinéarité** — plusieurs variables portent la même information. — `T6` ≈ `T_out` (r = 0,97), humidités entre elles : gêne KNN/SVR (information comptée deux fois), peu les arbres.
- **Variable placebo (variable de contrôle aléatoire)** — variable de bruit pur, sans aucun lien avec la cible, ajoutée volontairement (comme le comprimé de sucre d'un essai médical). — `rv1` et `rv2` (vérifié : strictement identiques, r ≈ −0,009 avec la cible). On les garde : si un modèle leur donne de l'importance, il sur-apprend.
- **Fuite de données (data leakage)** — utiliser, pendant l'entraînement ou les choix, une information qu'on n'aurait pas en conditions réelles : données du test, ou valeurs du futur. Résultat : des scores trop beaux qui s'effondrent en vrai. — Chez nous, trois sources à surveiller : le shuffle (mélange passé et futur), les statistiques calculées hors train (scaler, moyenne par heure, choix de variables) et les features qui regardent après t (lags négatifs, moyenne glissante centrée).

## Café 1 — décisions

- **Horizon de prévision** — à quelle distance dans le futur on prédit. — Chez nous t+1h : à l'instant t, on prédit la consommation 6 pas plus tard (cible = `Appliances.shift(-6)`). Toutes les features doivent être connues à l'instant t.
- **Train / validation / test** — 3 parts des données : le *train* sert à apprendre, la *validation* à régler les hyperparamètres et à comparer les variantes, le *test* à donner la note finale, utilisé une seule fois. Analogie : exercices du cours / examen blanc / examen final. — Split chronologique 70/15/15 : train = janvier → mi-avril, validation et test = fin avril → mai. Ne jamais toucher au test avant la fin.
- **Features (variables explicatives)** — les informations données au modèle pour prédire la cible (les colonnes de X ; la cible est y). — Les nôtres : capteurs (T, RH, météo), calendrier (heure, jour, week-end), lags de la conso, plus `rv1`/`rv2` gardées comme témoins de bruit.
- **Moyenne glissante (rolling mean)** — moyenne des k dernières valeurs, recalculée à chaque pas. — Moyenne de la conso sur la dernière heure, c'est-à-dire les 6 mesures jusqu'à t incluse (`rolling(6)`, jamais `center=True`, qui utiliserait le futur).
- **Baseline (modèle de référence)** — prédicteur très simple qu'un vrai modèle doit battre pour être utile. — Nos deux baselines : persistance et moyenne par heure de la journée (calculée sur le train).
- **Persistance** — baseline qui prédit « dans 1 h, ce sera comme maintenant » (ŷ(t+1h) = conso à t). — Forte ici à cause de l'autocorrélation : battre la persistance est le vrai test de nos modèles.
- **Shuffle / split chronologique** — le shuffle mélange les lignes au hasard avant de découper ; le split chronologique coupe dans l'ordre du temps. — Shuffle interdit : il mettrait du futur dans le train et des voisins quasi identiques de chaque côté (fuite).
- **Ablation** — retirer ou changer un seul élément (une feature, une transformation) pour mesurer son effet. — Prévue au café 3 : cible en log, retrait des lags, retrait des variables redondantes…

## Notebook 03 — évaluation et baselines (Personne B)

- **R² (coefficient de détermination)** — 1 − (erreur² du modèle) / (erreur² de « toujours prédire la moyenne »). 1 = parfait, 0 = pas mieux que la moyenne, < 0 = pire que la moyenne. — Note sans unité pour comparer nos modèles ; un R² de 1 est presque toujours un bug ou une fuite.
- **Écart RMSE / MAE** — plus la RMSE dépasse la MAE, plus le modèle fait de grosses erreurs rares. — Avec nos pics de conso, ce rapport montre si un modèle rate les pics même s'il est bon au quotidien.
- **`fit` / `predict`** — `fit(X_train, y_train)` : le modèle apprend sur le train ; `predict(X)` : il répond sur de nouvelles données sans voir les réponses. Interface commune à tous les modèles scikit-learn. — Permet une seule fonction d'évaluation (`src/evaluate.py`) pour les 5 modèles et les baselines. Tout ce qui est « appris » (scaler, moyenne par heure) doit être `fit` sur le train uniquement, sinon fuite.
- **Temps d'entraînement / de prédiction** — durée du `fit` et durée du `predict`, mesurées avec `time.perf_counter()`. Ordres de grandeur, ils varient un peu d'une exécution à l'autre. — Critère de comparaison demandé par le sujet, en plus de la précision.
- **Apprenant paresseux (lazy learner)** — modèle dont le `fit` ne fait que mémoriser le train ; tout le calcul est fait au `predict`. — KNN : entraînement quasi instantané, prédiction lente. À l'inverse, RandomForest a un entraînement long et une prédiction rapide.
- **Baseline « moyenne par heure »** — prédit la conso moyenne du train à la même heure de la journée (l'heure de l'instant visé, t+1h). — Elle « apprend » une table heure → moyenne : cette table doit être calculée sur le train seulement, sinon elle contient de l'information de la validation/du test (fuite).
- **Purge (gap) à la frontière** — retirer les dernières lignes d'un jeu dont la cible tombe dans la période du jeu suivant. — Avec un horizon de 1 h, les 6 dernières lignes du train ont une cible située dans la validation : on les retire (choix provisoire, à valider avec Fares).
- **Double pénalité de la persistance** — quand un pic est court, la persistance le reproduit avec un retard égal à l'horizon : elle rate le pic quand il arrive puis en invente un quand il est fini. — Explique son R² négatif (−0,46) à t+1h sur la validation, malgré une forte autocorrélation à 10 min.

## Notebook 02 — preprocessing et features (Personne A)

- **Lignes de bord (NaN de démarrage / de fin)** — les premières lignes n'ont pas de passé assez long pour un lag, les dernières n'ont pas de futur pour la cible : `shift()` y met des NaN. — Chez nous, `lag_24h` vide les 144 premières lignes (le 1er jour), `target` vide les 6 dernières. On supprime ces lignes, on ne les remplit pas : inventer une valeur serait faux, et la remplir avec le futur serait une fuite.
- **Variables calendrier de l'instant prédit** — heure, jour de la semaine et week-end calculés à t+1h (l'instant qu'on cherche à prédire), pas à t. — Décision du 26/11. Ce n'est pas une fuite, car le calendrier est connu à l'avance. Exemple : dimanche 23:30 décrit lundi 00:30 (`is_weekend` = 0).
- **Test du « futur modifié » (test de perturbation)** — on remplace toutes les mesures après une date T par des valeurs absurdes, on recalcule les features et on vérifie que celles des lignes ≤ T n'ont pas bougé. — C'est la preuve, dans le notebook 02, qu'aucune de nos 36 features n'utilise le futur. Seule la cible change (les 6 dernières lignes avant T), comme prévu.
- **`assert`** — instruction Python qui arrête le programme avec un message si une condition est fausse. — Nos règles anti-fuite sont écrites en `assert` : si quelqu'un casse le code plus tard, le notebook s'arrête au lieu de donner des scores faussés.
