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
- **Transformation log (log1p)** — appliquer log(1 + x) pour écraser les grandes valeurs. — Rend la cible plus symétrique (skewness 3,4 → 1,2) ; entraîner sur log1p(cible) est une piste d'ablation.
- **Valeur extrême (outlier)** — observation très éloignée des autres. — Les pics > 200 Wh (~10 %) sont de vrais usages : on les garde, ce sont eux les plus durs à prédire.
- **MAE / RMSE (rappel)** — erreur absolue moyenne / racine de l'erreur quadratique moyenne. — La RMSE met les erreurs au carré, donc elle est dominée par les pics ; d'où le fait de rapporter les deux.
- **Saisonnalité** — motif qui se répète à intervalle fixe (jour, semaine, année). — Fort cycle journalier (×4 entre 3 h et 18 h), cycle hebdomadaire faible → l'heure est une variable clé.
- **Encodage cyclique (sin/cos)** — représenter l'heure par sin(2π·h/24) et cos(2π·h/24) pour que 23 h et 0 h soient proches. — Évite que KNN/SVR croient 23 h et 0 h très éloignées.
- **Corrélation de Pearson (r)** — mesure de -1 à +1 de l'alignement de deux variables sur une droite. Ne mesure ni la causalité, ni les liens non linéaires, et est sensible aux extrêmes. — Toutes faibles avec la cible (max 0,23 pour `lights`) → besoin de modèles non linéaires.
- **Corrélation de Spearman** — corrélation calculée sur les rangs ; capte les liens « qui montent » même non linéaires, résiste aux extrêmes. — Plus élevée que Pearson ici (`lights` 0,35) : les liens existent mais ne sont pas droits.
- **Corrélation ≠ causalité** — deux variables liées peuvent avoir une cause commune. — `lights` et `Appliances` montent ensemble car les deux reflètent la présence/activité des habitants.
- **Autocorrélation** — corrélation d'une série avec elle-même décalée dans le temps. — 0,76 à 10 min : le passé récent de la cible est le meilleur indice → variables de retard + baseline de persistance.
- **Variable de retard (lag)** — valeur passée de la cible utilisée comme variable (`shift(1)` = 10 min avant). — Très informative ici ; ne doit utiliser que le passé (`shift(-1)` = fuite).
- **Redondance / multicolinéarité** — plusieurs variables portent la même information. — `T6` ≈ `T_out` (r = 0,97), humidités entre elles : gêne KNN/SVR (information comptée deux fois), peu les arbres.
- **Variable de contrôle aléatoire** — bruit pur ajouté volontairement. — `rv1` = `rv2` : si un modèle les juge importantes, il sur-apprend.
- **Fuite de données (data leakage)** — utiliser, pendant l'entraînement ou les choix, une information du test ou du futur. — Corrélations et autocorrélations calculées sur le train seulement ; baseline « moyenne par heure » à calculer sur le train.
