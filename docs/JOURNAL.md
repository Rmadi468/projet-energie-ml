# Journal de bord
<!-- Une entrée par session, la plus récente en haut -->

## 2026-12-06 — Samir — rapport complet (branche `partie-b`)
- **Contexte :** la professeure attend un **rapport complet** de tout le travail, pas un article court. L'article de Fares (`docs/article/`) est conservé tel quel ; le nouveau rapport est dans `docs/rapport/`.
- **Fait :**
  - `docs/rapport/` : rapport LaTeX de 55 pages (`main.tex` + `chapitres/00` à `14` + annexes), compilé avec Tectonic en `docs/rapport/rapport_complet.pdf`. Page de garde avec les logos FST/UTM et « Encadrante : Pr. Houda Alaya ». Table des matières, listes des figures et des tableaux, 20 figures de `results/figures/`, plus de 30 tableaux.
  - Chapitres : introduction ; données et travaux connexes (comparaison des protocoles avec Candanedo et al.) ; EDA ; préparation ; méthodologie ; modèles de référence (défaut, surapprentissage, réglages, grilles) ; erreurs du modèle de référence ; ablations ; modèle final ; K-Means ; évaluation finale ; reproductibilité et démo ; discussion ; conclusion ; annexes (fichiers, décisions, glossaire).
  - Corrections de la relecture de l'article intégrées : « dix semaines » d'hiver (et non sept) ; la phrase sur les notebooks qui n'utilisent que la validation est rendue exacte (l'EDA et K-Means décrivent toutes les données, sans entraîner ni choisir de modèle) ; arrondis des ablations (+0,01 et −1,77).
  - Tectonic 0.15.0 installé dans `C:\Users\berra\tools\tectonic\` (hors du dépôt). Compilation : `tectonic -X compile main.tex` depuis `docs/rapport/`.
  - `.gitignore` : logos (`docs/presentation/*.png`, `docs/rapport/logos/`) et PDF intermédiaire (`docs/rapport/main.pdf`). Le rapport compile aussi sans les logos (`\IfFileExists`).
- **Décisions :** le rapport complet remplace l'article comme livrable écrit.
- **Blocages / questions :** à valider avec Fares (ses chapitres : EDA, préparation, K-Means, démo) ; fusionner sa branche `partie-a` (article, page « Résultats finaux » de la démo, figures 20 à 22) dans `main` avant le dépôt.
- **Prochaine étape :** PR vers `main` ; dépôt Classroom du 06/12 à minuit (lien du dépôt, rapport, démo).

## 2026-11-29 — Fares — article finalisé et compilé (`docs/article/rapport.pdf`, branche `partie-a`)
- **Fait :**
  - Tous les `\afaire` sont traités (il n'en reste aucun) :
    - auteurs : Fares Rmedi, Mohamed Samir Berrached. Samir a validé le premier jet de ses sections ;
    - jeu de données : licence **CC BY 4.0**, capteurs ZigBee, compteurs M-Bus, météo de l'aéroport de Chièvres (lu sur la page UCI) ; référence au DOI du dataset ;
    - **Candanedo et al. 2017** : le script R public des auteurs (GitHub) montre un découpage **aléatoire** 75/25 (`createDataPartition`), une cible au même instant que les capteurs, sans historique, et des dates lues en UTC, sans correction de l'heure d'été. Leurs scores ($R^2$ test 0,57 pour le GBM) ne sont donc pas comparables aux nôtres, ce qui justifie notre protocole chronologique ;
    - travaux récents vérifiés sur arXiv : Pop et al. 2021 (RF + gradient boosting) et Neshat et al. 2025 (même jeu de données, ensembles évolutionnaires) ;
    - lien du dépôt GitHub ; phrase de contexte non chiffrée (pas de statistique sans source).
  - **Notebook 04** : 3 lignes `savefig` ajoutées → figures `20_kmeans_coude_silhouette.png`, `21_kmeans_jours_types.png`, `22_kmeans_contexte_profils.png`, insérées dans l'article. Notebook réexécuté en entier : les **29 sorties texte sont identiques** à avant.
  - Compilation avec **Tectonic** (installé dans le scratchpad, pas dans le projet) : 14 pages, aucune référence ni citation indéfinie. Préambule compatible pdfLaTeX (Overleaf) et XeLaTeX (correction du « œ »), tableau des hyperparamètres remis dans la marge, légende de la figure de MAE par heure corrigée.
  - `docs/article/rapport.pdf` = le PDF à déposer ; README : ligne « Rapport ».
- **Décisions :** le PDF compilé est versionné (`rapport.pdf`) pour le dépôt Classroom.
- **Blocages / questions :** aucun. Il reste à Fares à lire le PDF en entier.
- **Prochaine étape :** relecture du PDF par Fares (et Samir) ; PR `partie-a` → `main` ; slides ; test de reproduction avant le café 4.

## 2026-11-29 — Fares — premier jet complet de l'article (LaTeX, branche `partie-a`)
- **Fait :**
  - `docs/article/` : `main.tex` (mise en page), `sections/00_resume.tex` à `07_conclusion.tex` (**un fichier par section**, pour que chacun corrige les siennes sans conflit) et `references.bib` (17 références : Candanedo 2017, revues, modèles, métriques de clustering, validation temporelle).
  - Plan imposé par le sujet (section V) : résumé, introduction et problématique, travaux connexes + jeu de données, méthodologie, protocole, résultats, discussion, conclusion et perspectives, références.
  - Tous les chiffres viennent des CSV (`test_final.csv`, `ablations.csv`, `best_params.json`, `config_retenue.json`) et du JOURNAL ; le tableau des ablations a été recoupé avec `ablations.csv`. 7 figures de `results/figures/` utilisées (via `\graphicspath`).
  - Les points à vérifier ou à compléter sont marqués `\afaire{...}` (en rouge dans le PDF) : détails et scores de l'article de Candanedo (découpage aléatoire ? heure d'été ?), licence UCI, 2-3 travaux récents, nom de Samir, lien du dépôt, figures K-Means à exporter du notebook 04, relecture des sections de Samir.
- **Décisions :** article en LaTeX (choix de Fares), premier jet complet par Fares, puis Samir corrige et complète ses sections (03.4 modèles, 04 réglage, 05.1 à 05.4).
- **Blocages / questions :** LaTeX n'est pas installé sur le PC de Fares, donc le document n'a pas été compilé : à compiler sur Overleaf (importer `docs/article/` et copier les figures dans `figures/`). Seule une vérification automatique (accolades, `_`) a été faite.
- **Prochaine étape :** compiler sur Overleaf et corriger les éventuelles erreurs ; exporter les figures K-Means du notebook 04 ; lire l'article de Candanedo pour remplir les `\afaire` ; envoyer le premier jet à Samir.

## 2026-11-29 — Fares — démo : page « Résultats finaux (test) » (branche `partie-a`)
- **Fait :**
  - Synchronisation avec le travail de Samir : `partie-a` et `main` mises à jour sur `origin/main` (PR #10, notebook 10). Branche distante `cafe3-heure-legale` supprimée (déjà entièrement fusionnée dans `main`).
  - Démo (`app/app.py`) : nouvelle **page 4 « Résultats finaux (test) »**. Elle **recopie** `results/test_final.csv` sans relire le test ni rien recalculer : chiffres clés de XGBoost (MAE 39,0 · RMSE 76,64 · R² 0,290), gain sur la meilleure baseline (−15 % en MAE, −8,7 % en RMSE), tableau des 7 modèles trié par RMSE avec les temps, barres du RMSE, figure `19_test_final.png`, empreinte `3b3d0f4a692ae096`, encadré expliquant pourquoi on garde XGBoost malgré l'égalité avec RandomForest.
  - Page Prévision : légende corrigée (le test n'est plus « scellé » ; renvoi vers la page 4). Le scénario reste joué sur la validation avec le modèle appris sur le train seul (notebook 08).
  - Les 4 pages testées sans navigateur (`streamlit.testing`) : aucune exception, aucune erreur.
- **Décisions :** la démo n'évalue jamais le test elle-même ; `results/test_final.csv` est la seule source des scores finaux (pas de deuxième lecture du test).
- **Blocages / questions :** aucun. Astuce : avec `!` (bash), écrire `.venv/Scripts/streamlit run app/app.py` avec des `/`.
- **Prochaine étape :** rédaction de mes sections de l'article (EDA, preprocessing, K-Means A et B, notebook 09) ; test de reproduction sur mon PC avant le café 4.

## 2026-11-29 — Samir — café 3 (ÉVALUATION FINALE sur le test, résultats gelés, branche `partie-b`)
- **Fait :**
  - Nouveau `notebooks/10_evaluation_finale.ipynb`, le **seul** qui lit le test. Configuration gelée (heure légale, 11 colonnes, `best_params.json`), 5 modèles et 2 baselines **réentraînés sur train + validation** (16 640 lignes, purge de 6 lignes avant le test gardée), évalués **une seule fois** sur le test (2 939 lignes, 07/05 → 27/05).
  - **Test à blanc d'abord** : le même code, avec la validation à la place du test et le train seul pour apprendre. Il retrouve exactement les 7 scores du notebook 08 ; aucun bug, et le test n'a été lu qu'une fois.
  - **Verrou** : empreinte de `config_retenue.json` + `best_params.json` (`3b3d0f4a692ae096`) vérifiée au début du notebook ; le notebook s'arrête si la configuration change.
  - `results/test_final.csv`, figure `19_test_final.png` (RMSE et R², validation contre test). README : notebook 10 et tableau des résultats finaux. CLAUDE.md : décision 11 (résultats gelés). ROADMAP : café 3 coché. LEXIQUE : 5 notions.
- **Résultats (test) :** **XGBoost (modèle final) MAE 39,0 · RMSE 76,64 · R² 0,290** ; RandomForest 39,7 · 76,59 · 0,291 (égalité) ; KNN 37,7 · 78,08 · 0,263 ; DecisionTree 42,9 · 80,32 · 0,220 ; SVR 33,8 · 82,54 · 0,177 ; baseline moyenne par heure (heure légale) 46,1 · 83,92 · 0,149 ; persistance 46,4 · 101,81 · −0,252.
  - Le modèle final bat la meilleure baseline de **8,7 % en RMSE** et **15 % en MAE**.
  - **Les scores tiennent** : les 5 modèles font même un peu mieux sur le test que sur la validation (XGBoost 78,45 → 76,64), avec le même classement. Le test ressemble à la validation (médiane 60 Wh, un peu plus de pics : 8,4 % contre 7,5 %).
- **Décisions :** décision 11, **résultats gelés**. Le modèle final reste XGBoost (choisi avant le test), même si RandomForest est devant de 0,05 Wh : on ne rechoisit pas sur le test.
- **Blocages / questions :** aucun.
- **Prochaine étape :** rédaction de l'article et des slides (chiffres du README), puis café 4 : test de reproduction sur le PC de Fares (`pip install -r requirements.txt`, puis tout relancer ; tolérance de 1 %).

## 2026-11-29 — Fares — café 3 (notebook 06 finalisé, notebook 09, branche `partie-a`)
- **Fait :**
  - **Notebook 06** : il reste volontairement l'analyse du modèle de **référence** (XGBoost du 03, 35 colonnes, ligne `XGBoost (final)`). Le modèle est fixé à la main, sans choix automatique. Une cellule en tête explique son rôle dans la démarche. Les étapes « par heure » et « semaine par semaine » sont abandonnées, avec un renvoi au notebook 08 qui les fait déjà. Lecture et conclusion écrites.
  - **`src/erreurs_jours.py`** : les fonctions de l'étape 1 (`tableau_analyse`, `types_de_jours`, `erreurs_par_type`, `rmse_par_jour`, `figure_erreur_par_type`). Le 06 donne des tableaux **identiques** avant et après le déplacement (vérifié dans le même environnement).
  - Avec xgboost 3.2.0 (versions fixées), le 06 reproduit exactement `metrics.csv` (MAE 42,58 / RMSE 80,35). Les chiffres de sa lecture ont été mis à jour (avant, avec xgboost 3.4.1 : 139 / 66 / +22 ; maintenant : 138 / 66 / +21). Les conclusions sont inchangées.
  - **Nouveau notebook 09** (`09_kmeans_modele_final.ipynb`) : même analyse sur le modèle final (`src/modele_final.py`), côte à côte avec la référence, sur les mêmes jours et avec les mêmes étiquettes. Figures 17 et 18.
  - README : fil des 9 notebooks ; LEXIQUE : analyse par sous-groupe, modèle de référence / modèle final.
- **Résultats (validation, 17 jours ordinaires et 3 jours chargés) :** le modèle final fait un peu mieux partout. RMSE 66,0 → 63,9 sur les jours ordinaires, 138,2 → 136,3 sur les jours chargés. Mais **l'écart ne se réduit pas** (rapport chargé / ordinaire 2,09 → 2,13). Le gain vient du **soir** (−6 à −9 %, heure légale). De 8 h à 17 h, les jours chargés restent à ≈ 195 Wh avec les deux modèles. Le biais sur les jours chargés passe de +21 à +24 Wh, et en MAE le modèle final y fait un peu moins bien que sa baseline en heure légale (77,8 contre 76,7).
- **Décisions (Fares) :** les numéros des notebooks suivent l'ordre de la démarche. Le 06 analyse la référence, le 09 le modèle final.
- **Blocages / questions :** aucun.
- **Prochaine étape :** PR `partie-a` → `main` ; geler les résultats avec Samir, puis une seule évaluation sur le test ; préparer l'article et la soutenance (message clé : l'amélioration globale ne touche pas les journées les plus coûteuses).

## 2026-11-29 — Fares — café 3 (démo branchée sur le modèle final, branche `partie-a`)
- **Fait :**
  - `partie-a` remise à jour sur `main` (PR #8 de Samir, avance rapide sans conflit).
  - `app/app.py`, page « Prévision t+1h » : le modèle n'est plus recopié à la main. Il est construit avec `charger_config()`, `donnees_config()` et `modele_retenu()` (`src/modele_final.py`), donc heure légale, 11 colonnes, XGBoost et réglages de `config_retenue.json`. La baseline « moyenne par heure » passe en heure légale (`HourlyMeanBaseline(heure_legale=True)`) pour une comparaison juste.
  - Garde-fou à 1 % comparé à la ligne « XGBoost (config. retenue) » de `metrics.csv` ; textes de la page mis à jour (capteurs retirés, notebook 08, apport surtout de 8 h à 17 h).
  - Vérifié en mode headless (`streamlit.testing`) : aucune exception. Validation : XGBoost MAE 40,84 / RMSE **78,45** / R² 0,242, soit exactement `metrics.csv` ; moyenne par heure 46,43 / **82,46** / 0,163, également identique.
- **Décisions :** aucune nouvelle ; application de la décision 10 dans la démo.
- **Blocages / questions :** aucun.
- **Prochaine étape :** geler les résultats, puis une seule évaluation sur le test (avec Samir) ; préparer la soutenance.

## 2026-11-29 — Samir — café 3 (modèle final : choix, configuration, analyse des erreurs, branche `partie-b`)
- **Fait :**
  - **Choix par validation croisée** (TimeSeriesSplit 5 plis, `gap = 6`, réglages de `best_params.json`), 5 modèles, configuration retenue (heure légale + 11 colonnes) : XGBoost 89,19 ± 5,6 ; RandomForest 89,37 ; KNN 91,77 ; DecisionTree 94,73 ; SVR 96,06. Sur la validation, RandomForest est devant (78,01 contre 78,45) : c'est une **égalité**. On applique la règle du café 2 : **modèle final = XGBoost** (choix de Samir). KNN fait un bond sans les capteurs (validation 83,70 → 80,21).
  - `src/modele_final.py` : `nouveau_modele(nom, params)`, `charger_config()`, `donnees_config(config)`, `modele_retenu(config)`. `results/config_retenue.json` est écrit par le notebook 08 : c'est le **seul** endroit qui décrit le modèle final.
  - Nouveau `notebooks/08_analyse_erreurs_final.ipynb` (validation uniquement), même plan que le notebook 05 avec la comparaison à l'ancien XGBoost à 35 colonnes. Figures 13 à 16.
  - `metrics.csv` : 6 lignes **ajoutées** (« … (config. retenue) » et « Moyenne par heure (heure légale) ») ; aucune ancienne ligne modifiée (vérifié).
- **Résultats (validation) :** XGBoost (config. retenue) MAE 40,8 / RMSE 78,45 / R² 0,242. Ancien modèle : 42,6 / 80,35 / 0,205. Baseline en heure légale : 46,4 / 82,46 / 0,163.
  - Gain surtout **le soir** (20 h : 55,8 → 34,7) grâce à l'heure légale. Les **pics** ne progressent pas : 78 % de l'erreur au carré, et les 10 pires erreurs sont les mêmes.
  - **Le soir, la baseline corrigée fait aussi bien ou mieux** (20 h : 29,6 contre 34,7). L'apport du modèle se fait **de 8 h à 17 h** (jusqu'à −34 % à 11 h) et en semaine. Il bat l'ancien modèle 19 jours sur 22, et la baseline 16 jours sur 22. `rv1` : importance 0.
- **Décisions :** décision 10 (CLAUDE.md) : configuration retenue + XGBoost choisi par CV.
- **Blocages / questions :** pour Fares, la démo peut construire le modèle avec `charger_config()`, `donnees_config()` et `modele_retenu()` (`src/modele_final.py`), puis comparer à `HourlyMeanBaseline(heure_legale=True)` et contrôler à 1 % contre la ligne « XGBoost (config. retenue) » de `metrics.csv`.
- **Prochaine étape :** démo (Fares) ; geler les résultats ; une seule évaluation sur le test.

## 2026-11-29 — Samir — café 3 (renumérotation, fusion de main, versions fixées, branche `partie-b`)
- **Fait :**
  - Renumérotation pour éviter un doublon avec Fares (`06_analyses.ipynb` et figure 11 déjà sur `main`) : `06_ablations.ipynb` → `07_ablations.ipynb`, `11_ablations.png` → `12_ablations.png`, références mises à jour.
  - Fusion de `main` (PR #6) dans `partie-b` ; seul conflit : JOURNAL, tout gardé. `06_analyses` de Fares et `07_ablations` s'exécutent sans erreur sur le code fusionné.
  - **Reproductibilité** (problème signalé par Fares : MAE 42,29 chez lui contre 42,58, xgboost 3.4.1 contre 3.2.0) :
    - `requirements.txt` : versions exactes (`==`) de la machine qui a produit `metrics.csv` (Python 3.11, xgboost 3.2.0, scikit-learn 1.9.1, pandas 3.1.1, numpy 2.4.6…) ;
    - notebook 05 : tolérance de l'`assert` passée de 0,1 % à **1 %** (`rtol=1e-2`), comme dans la démo et le notebook 06 de Fares ; notebook réexécuté, l'`assert` passe, figures et chiffres inchangés.
  - CLAUDE.md : décision 9 mise à jour ; LEXIQUE : versions fixées, tolérance de 1 %.
- **Décisions :** décision 9 modifiée (tolérance de 1 %, versions fixées), d'accord entre Samir et Fares.
- **Blocages / questions :** **Fares doit relancer `pip install -r requirements.txt`** dans son environnement (xgboost 3.4.1 → 3.2.0), puis vérifier qu'il retrouve MAE 42,58 / RMSE 80,35.
- **Prochaine étape :** PR `partie-b` → `main` ; puis vérifier le nouveau meilleur modèle par validation croisée, créer `results/config_retenue.json`, le notebook `08_analyse_erreurs_final`, et préparer le branchement dans l'app avec Fares.

## 2026-11-29 — Samir — café 3 (élimination des colonnes inutiles, branche `partie-b`)
- **Fait :**
  - `src/features.py` : liste `CAPTEURS` (les 24 températures, humidités et variables météo) et option `feature_columns(df, sans_capteurs=False)`. **Désactivée par défaut** : comportement inchangé, 35 colonnes. Le notebook 02 et `app.py` de Fares ne sont pas affectés.
  - Notebook 07 (ablations), nouvelle section 5 : la combinaison **heure légale + sans capteurs** (11 colonnes) est vérifiée **ensemble**. XGBoost : RMSE 78,45 / R² 0,242 / MAE 40,8 (10 graines : 78,28 à 78,48). **RandomForest : RMSE 78,01 / R² 0,251 / MAE 41,2**, le meilleur résultat du projet. Baseline en heure légale : 82,46. `results/ablations.csv` compte 18 lignes ; la figure 12 est mise à jour.
  - Le retrait de la famille entière des capteurs est préféré à la sélection de 13 colonnes. Il est meilleur pour les deux modèles avec l'heure légale (XGBoost 78,38 contre 78,55 en moyenne sur 5 graines ; RandomForest 78,01 contre 78,77). Il est aussi plus solide, car il ne dépend pas d'un seuil mesuré une seule fois, et plus simple à expliquer.
- **Décisions (Samir, à valider avec Fares) :** configuration retenue = heure légale + sans les capteurs. Avec elle, RandomForest passe devant XGBoost (écart faible, 0,4 Wh).
- **Blocages / questions :** les notebooks 03 et 05 et la démo utilisent encore la configuration de départ (35 colonnes, heure des capteurs). À décider avec Fares : refaire ou non le réglage des hyperparamètres sur la nouvelle configuration, quel modèle analyser dans le notebook 05 et montrer dans la démo, puis geler les résultats.
- **Prochaine étape :** passer les notebooks 03 et 05 sur la configuration retenue, geler, puis évaluer **une seule fois** sur le test.

## 2026-11-29 — Samir — café 3 (ablations, branche `partie-b`)
- **Fait :** nouveau `notebooks/07_ablations.ipynb` (d'abord numéroté 06, renuméroté car Fares a un `06_analyses.ipynb`), validation uniquement, réglages de `best_params.json` gelés, XGBoost (final) et RandomForest (final). Résultats dans `results/ablations.csv` (16 lignes) et figure `results/figures/12_ablations.png`. Bruit de mesure : en changeant seulement la graine, la RMSE de XGBoost varie de 0,25 Wh.
- **Résultats (RMSE XGBoost, référence 80,35 ; RandomForest 81,50) :**
  1. **Cible `log1p`** (retour en Wh par `expm1`) : 82,17 (+1,8), mais MAE 42,6 → 35,5 (−17 %). Le modèle vise la conso typique et rate encore plus les pics. RandomForest : RMSE identique. **Rejeté** (critère RMSE).
  2. **Historique ou capteurs** : sans l'historique 83,53 (+3,2 ; RandomForest +3,3) ; sans les 24 capteurs 80,37 (= ; RandomForest −0,9) ; sans les deux 85,27, soit le niveau de la baseline. **Réponse à la question de recherche : l'historique de conso (avec l'heure) compte, les capteurs n'apportent rien.**
  3. **Sélection** (importance par permutation mesurée **à l'intérieur du train**, 80/20 avec purge, pour ne pas choisir sur la validation) : 13 variables sur 35 font mieux que `rv1` ; RMSE 80,27 (−0,08, dans le bruit). Même performance, modèle plus simple.
  4. **Heure légale** (`heure_legale=True`) : 78,59 (−1,77 ; R² 0,205 → 0,240 ; RandomForest −2,33). Seule vraie amélioration ; gain surtout à 19-20 h (heure légale). Justifiée par le train seul (pic du soir 18 h → 17 h après le 27/03). Mais la baseline gagne autant (85,11 → 82,46) : l'avance de XGBoost passe de 5,6 % à 4,7 %.
- **Décisions :** aucune décision figée seul. **Proposition pour Fares :** configuration finale avec l'heure légale ; retirer les capteurs en option (même erreur, plus simple). La combinaison retenue n'a pas été testée ensemble : à vérifier sur la validation avant l'évaluation unique sur le test.
- **Blocages / questions :** à trancher avec Fares : (a) heure légale seule, ou heure légale + sans capteurs ; (b) faut-il refaire le réglage des hyperparamètres avec la configuration retenue, ou garder les réglages actuels (plus simple, pas de nouvelle recherche) ; (c) mettre à jour `app.py` en conséquence.
- **Prochaine étape :** choisir la configuration finale avec Fares, la vérifier sur la validation, geler les résultats, puis évaluer **une seule fois** sur le test.

## 2026-11-29 — Fares — café 3 (notebook 06 étape 1, mise en commun avant le gel, branche `partie-a`)
- **Fait :**
  - `notebooks/06_analyses.ipynb` (nouveau, Fares), **étape 1** : erreur du meilleur modèle selon le type de jour. Le modèle se choisit dans **une seule cellule** (`VERSION`, `MODELE = "auto"` = meilleur RMSE de validation, `HEURE_LEGALE`), avec les réglages de `best_params.json` : aujourd'hui XGBoost (final).
    - K-Means principal (K = 2) **refait sur les jours du train seulement**, puis jours de la validation classés avec `predict`. Le test n'est jamais lu (le K-Means du notebook 04 avait été ajusté sur tous les jours, test compris).
    - Résultat : les jours chargés (3 en validation) ont un RMSE de 139 Wh, contre 66 Wh pour les 17 jours ordinaires, et une MAE relative de 57 % contre 43 %. Le modèle sous-estime ces jours (biais +22 Wh) et n'y fait pas mieux que la baseline (MAE 81 Wh pour les deux). Figure `11_erreur_par_type_de_jour.png`.
  - Fusion de `main` (PR #5 de Samir, `XGB_N_JOBS = 1`) dans `partie-a` ; conflit LEXIQUE résolu en gardant tout.
  - `XGB_N_JOBS` utilisé aussi dans le notebook 06 et dans `app/app.py`. Démo testée avec AppTest : 3 pages, aucune exception.
  - LEXIQUE : `predict` de K-Means, erreur relative, biais, étiquette de diagnostic.
- **Décisions :** les analyses du notebook 06 se font sur la validation uniquement et relisent le modèle dans `metrics.csv`, pour pouvoir tout relancer après le gel sans rien réécrire.
- **Blocages / questions (⚠️ à voir avec Samir avant le gel) :** même avec `XGB_N_JOBS = 1`, XGBoost **ne donne pas le même résultat** sur le PC de Fares : MAE 42,29 au lieu de 42,58 (0,7 %), RMSE 80,31 au lieu de 80,35. L'`assert` `rtol=1e-3` sur la MAE du notebook 05 échouera donc chez Fares, et sans doute chez le correcteur. Cause probable : les versions ne sont pas fixées dans `requirements.txt` (xgboost 3.4.1 chez Fares). Piste : fixer les versions (`pip freeze`), régénérer `metrics.csv` sur une seule machine et utiliser une tolérance de 1 %. En attendant, le notebook 06 et la démo tolèrent 1 %.
- **Prochaine étape :** notebook 06, étapes 2 (erreur semaine par semaine), 3 (erreur par heure) et 4 (conclusion en 5 points) ; régler la reproductibilité avec Samir ; geler les résultats.

## 2026-11-29 — Fares — café 3 (option heure légale, branche `cafe3-heure-legale`)
- **Fait :**
  - `src/config.py` : `CHANGEMENT_HEURE_ETE = 27/03/2016 02:00`.
  - `src/features.py` : nouvelle fonction `heure_de(instants, heure_legale)` et paramètre `heure_legale=False` dans `add_calendar_features` et `build_features`. Avec `True`, seules `hour`, `hour_sin` et `hour_cos` changent (+1 h à partir du changement d'heure).
  - `src/baselines.py` : `HourlyMeanBaseline(heure_legale=False)` utilise la même fonction `heure_de`, ce qui garde la comparaison juste.
  - Vérifications : par défaut, `build_features` et la baseline donnent un résultat **identique** à avant (`assert_frame_equal`) ; avec l'option, +1 h exactement à partir du 27/03 à 02:00 ; le notebook 02, exécuté en entier, passe tous ses `assert` sans erreur.
  - LEXIQUE : heure légale, option désactivée par défaut.
- **Décisions (avec Samir) :** l'option heure légale est ajoutée dans le code commun, désactivée par défaut ; Samir la teste en ablation (modèles ET baseline « moyenne par heure » en heure légale).
- **Blocages / questions :** `day_of_week` et `is_weekend` restent à l'heure d'hiver : ça ne concerne que les instants prédits entre 23 h et minuit en été, ce qui est négligeable. `n_jobs` de XGBoost n'est pas encore fixé.
- **Prochaine étape :** Samir relit et fusionne la PR, puis lance l'ablation heure légale ; ensuite on gèle les résultats et on évalue une seule fois sur le test.

## 2026-11-29 — Samir — café 3 (reproductibilité de XGBoost, branche `partie-b`)
- **Fait :**
  - `src/config.py` : nouvelle constante `XGB_N_JOBS = 1`. Elle est utilisée par tous les XGBoost des notebooks 03 et 05 (défaut, grilles, réglé, final). RandomForest garde `n_jobs=-1`, car son résultat ne dépend pas du nombre de cœurs.
  - Mesure sur le PC de Samir (16 cœurs), XGBoost final : RMSE 80,354 (1 thread), 80,289 (2), 80,201 (4), 80,263 (8), 80,372 (-1). Une valeur fixe donne toujours le même résultat. Chez Fares, avec 1 thread : 80,31, soit 0,05 % d'écart, sûrement dû au processeur ou à la version de XGBoost (non fixée dans `requirements.txt`).
  - Notebook 05 : l'`assert` exact (`< 1e-6`) est remplacé par `np.isclose(..., rtol=1e-3)` sur la MAE et la RMSE. Pas sur le R² : proche de 0,2, une tolérance relative serait pour lui bien plus sévère.
  - Notebooks 03 puis 05 réexécutés en entier, sans erreur ; l'`assert` passe. `best_params.json` est **identique** (les grilles utilisaient déjà 1 thread pour XGBoost). Seules changent les lignes XGBoost réglé (RMSE 82,5 → 83,2 ; R² 0,162 → 0,148) et final (MAE 42,4 → 42,6 ; RMSE 80,37 → 80,35 ; R² 0,205 inchangé). Le classement ne change pas. Chiffres des textes des notebooks 03 et 05 et du LEXIQUE mis à jour (pics : 76 % de l'erreur au carré, prédictions entre 54 et 250 Wh).
  - CLAUDE.md : décision 9 ; LEXIQUE : nombre de threads fixe, tolérance relative, correction de « Parallélisation ».
- **Décisions :** décision 9 (CLAUDE.md) : XGBoost avec `XGB_N_JOBS = 1`, et des `assert` de métriques avec `np.isclose(rtol=1e-3)`.
- **Blocages / questions :** pour Fares : `app/app.py` (ligne 57) construit encore XGBoost avec `n_jobs=-1` ; à remplacer par `XGB_N_JOBS` (importé de `src/config.py`) pour retrouver exactement le modèle du notebook 05. Je n'ai pas touché à son fichier. À discuter : fixer les versions dans `requirements.txt`.
- **Prochaine étape :** café 3 : ablations (sans capteurs, log1p, heure légale), puis résultats gelés et évaluation unique sur le test.

## 2026-11-28/29 — Samir — distance (relecture du projet, branche `partie-b`)
- **Fait :** relecture guidée, sans modifier le code : `src/config.py`, `data.py`, `features.py`, `split.py`, `baselines.py`, `evaluate.py`, puis notebook 03 sections 1 à 7 (baselines, 5 modèles par défaut, train vs validation). Points clarifiés : le rôle de `fit` / `predict`, le fait que c'est `evaluate_model` qui entraîne tous les modèles (baselines comprises), et la relation entre `src/` (les outils) et les notebooks (qui les appellent).
- **Piste pour le café 3 (remarquée par un ami) : le changement d'heure du 27/03/2016.** Les horodatages semblent rester à l'heure d'hiver : à partir du 27/03, tout le profil journalier recule d'une heure (pic du soir à 18 h avant, 17 h après ; pic du matin 11 h → 10 h). Le train mélange donc ~7 semaines « hiver » et ~3 semaines « été », ce qui brouille le pic, alors que validation et test sont entièrement « été ». Cohérent avec l'analyse des erreurs : presque aucun gain à 17-18 h.
  - Idée : calculer `hour`, `hour_sin`, `hour_cos` à l'**heure légale** (capteurs en UTC+1 fixe → heure de Bruxelles), en **remplacement** et non en ajout, et tester en ablation (avec / sans).
  - Appliquer la même heure à la baseline « moyenne par heure », sinon la comparaison est injuste.
  - Pas de fuite (date du changement connue à l'avance) ; la justification doit s'appuyer sur le **train seul** (mars contre avril).
  - Gain attendu : réel mais modeste (l'heure seule explique ~11 % de la variance, R² de la baseline ; l'essentiel de l'erreur vient de pics soudains).
  - Vérifier dans l'article original s'il en parle avant de l'écrire dans le rapport.
- **Décisions :** aucune ; l'heure légale touche `src/features.py` (code commun) → à décider avec Fares au café 3.
- **Fait (29/11) :** `main` (PR #2 de Fares) fusionnée dans `partie-b` ; seul conflit : JOURNAL (ajouts des deux côtés, tout gardé). `src/` inchangé côté main sauf l'ajout de `src/clustering.py`, donc les résultats des notebooks 03 et 05 restent valables. PR `partie-b` → `main` ouverte.
- **Blocages / questions :** reproductibilité signalée par Fares : le RMSE de XGBoost varie légèrement selon le nombre de cœurs (80,37 / 80,35 / 80,31), donc l'`assert` à 1e-6 du notebook 05 échoue sur une autre machine. À régler avant le test de reproduction (café 3 ou 4) : fixer `n_jobs` et/ou une tolérance.
- **Prochaine étape :** relire notebook 03 sections 8 à 10 et le notebook 05 ; café 3 : ablations (sans capteurs, log1p, heure légale), résultats gelés, évaluation unique sur le test.

## 2026-11-28 — Fares — distance (démo : page Profils de journées, fin de session)
- **Fait :**
  - `src/clustering.py` (code commun) : `jours_complets`, `profils_journaliers`, `contexte_journalier`, `kmeans_jours`. Ce sont les calculs du notebook 04, dont les résultats sont reproduits à l'identique (108 / 28 jours ; 37 / 51 / 48 jours).
  - `app/app.py`, page **Profils de journées**, en deux onglets :
    - **Types de consommation (K = 2)** : jours types, exploration d'un jour précis comparé au jour type de son groupe ;
    - **Types de temps (K = 3)** : tableau des centres en unités d'origine, consommation par groupe, Mann–Whitney recalculé en direct (p = 0,38), profils horaires (décalage d'heure d'été).
  - Les groupes sont nommés **d'après leurs caractéristiques** (niveau de conso, température, pression), jamais d'après le numéro K-Means, qui est arbitraire.
  - Les 3 pages sont testées avec AppTest, sans exception. ROADMAP : squelette de la démo coché.
  - Explication à Fares : travailler en parallèle, c'est se répartir les tâches ; la règle est de ne pas **modifier** le notebook de l'autre, et lire ou réutiliser ses résultats (`best_params.json`) est prévu. La démo se met à jour automatiquement si Samir change ses réglages ou `src/features.py`.
  - LEXIQUE : nommer les clusters par leurs caractéristiques.
- **Décisions :** aucune nouvelle.
- **Blocages / questions (à dire à Samir avant la PR de demain) :**
  1. Fares a fusionné `partie-b` **dans `partie-a`** dès le 28/11 (Samir prévoyait de fusionner au café 3). Ni `partie-b` ni `main` n'ont été modifiées.
  2. Heure d'été : variables heure décalées sur la validation et le test.
  3. Reproductibilité de XGBoost selon le nombre de cœurs (`n_jobs`) : l'`assert` du notebook 05 échoue sur d'autres machines.
  4. Si le meilleur modèle final devient RandomForest au café 3, environ 3 lignes de `app.py` sont à adapter.
- **Prochaine étape :** demain, en parler à Samir, puis PR `partie-a` → `main`. Ensuite, café 3 : ablations (dont « heure légale »), résultats gelés, évaluation unique sur le test.

## 2026-11-28 — Fares — distance (démo : page Prévision t+1h)
- **Fait :**
  - `app/app.py`, page **Prévision t+1h** : scénario jouable sur la **validation** (jour + instant t), avec la conso à t, le réel à t + 1 h, XGBoost, la moyenne par heure et la persistance, leurs erreurs, la courbe de toute la journée (réel contre prévisions) et un bilan MAE / RMSE / R² sur toute la validation.
  - XGBoost reconstruit comme dans le notebook 05 (`best_params.json`, fit sur le train uniquement), entraîné une fois (`@st.cache_resource`). Le test n'est pas utilisé.
  - Testée avec AppTest (3 pages, aucune exception). Baselines identiques à `metrics.csv` (RMSE 85,11 et 109,32).
  - LEXIQUE : scénario de prévision, `@st.cache_resource`, non-déterminisme multi-cœurs.
  - Critère RMSE validé par Fares (Samir demandait son avis).
- **Décisions :** démo jouée sur la validation uniquement. Contrôle de reproductibilité de la démo avec une tolérance de 1 %.
- **Blocages / questions :** ⚠️ **à signaler à Samir, reproductibilité** : le RMSE de XGBoost dépend du nombre de cœurs (80,37 chez Samir ; 80,35 avec `n_jobs=-1` et 80,31 avec `n_jobs=1` chez Fares). L'`assert` à 1e-6 du notebook 05 échouera sur toute autre machine, y compris celle du correcteur. Piste : fixer `n_jobs` à une constante (dans `src/config.py` ?) puis régénérer `metrics.csv`, avant le test de reproduction du café 4.
- **Prochaine étape :** démo, page Profils de journées (parties A et B du notebook 04) ; demain, PR `partie-a` → `main`.

## 2026-11-28 — Fares — distance (conclusion du notebook 04, fusion `partie-b` → `partie-a`)
- **Fait :**
  - Notebook 04 : conclusion générale (parties A et B, apport et limites du clustering) ; le plan en tête du notebook est mis à jour.
  - Fusion de `origin/partie-b` dans `partie-a`. Seuls conflits : JOURNAL et LEXIQUE (ajouts des deux côtés), résolus en gardant tout (section « Notebook 03 » du LEXIQUE placée avant « Notebook 04 »). CLAUDE.md fusionné automatiquement (décisions 7-8 de Samir et complément K-Means).
  - Notebook 04 branché sur `src/config.py` (`RANDOM_STATE` importé, décision 7). Notebooks 02 et 04 réexécutés : les `assert` passent, 35 features, et les résultats du notebook 04 sont **identiques**. App Streamlit testée, sans exception. Les notebooks 03 et 05 (Samir) n'ont pas été réexécutés.
  - ROADMAP : **Café 2 coché** (les 5 modèles sont poussés) ; sous-tâches de la période à distance détaillées.
- **Décisions :** aucune nouvelle.
- **Blocages / questions (pour Samir) :**
  1. ⚠️ **Heure d'été** : la validation et le test sont entièrement à l'heure d'été, le train surtout à l'heure d'hiver, donc les variables heure sont décalées d'1 h. Piste : variable « heure légale » (ablation ou amélioration).
  2. Valider le critère RMSE pour le réglage (de mon côté : d'accord, la MAE favorise les prédictions « écrasées » vers la médiane).
  3. Rappel de la règle : Samir a modifié mon notebook 02 (imports seulement, un `assert`), sans problème, mais à éviter ou à prévenir à l'avenir.
- **Prochaine étape :** PR `partie-a` → `main` (après accord de Samir) ; démo : page Profils de journées, puis page Prévision avec XGBoost (`results/best_params.json`).

## 2026-11-28 — Fares — distance (décision K-Means complémentaire)
- **Fait :** état des lieux. Samir a poussé sur `partie-b` les 5 modèles réglés, le notebook 05 et `src/config.py` (XGBoost : RMSE 80,4 / R² 0,205 en validation). La fusion n'est pas encore faite ; seuls JOURNAL et LEXIQUE sont en conflit.
- **Décisions :** on **garde** le K-Means actuel sur les profils de consommation (profilage, conforme au Sujet 2) **et** on **ajoute** dans le notebook 04 un K-Means sur des variables journalières **sans `Appliances`** (températures, humidités, météo, `lights`), avec la même méthode (normalisation, coude/silhouette/Davies–Bouldin, stabilité). On examine ensuite la consommation de chaque groupe. La décision est notée dans CLAUDE.md. La page « Profils de journées » de la démo attend la fin de ce travail.
- **Blocages / questions :** toujours ouverts : critère RMSE (Samir attend ma validation), meilleur modèle (XGBoost ou RandomForest), modification de mon notebook 02 par Samir (imports seulement) à évoquer.
- **Fait (suite) :** notebook 04, partie B, **étape 9** : 136 jours × 25 variables de contexte (moyennes journalières, sans `Appliances`, `rv1` ni `rv2`). Forte redondance : 11 températures avec |r| moyen = 0,81 (elles suivent la saison), 10 humidités avec |r| moyen = 0,68 ; pression, vent, visibilité et `lights` presque indépendants. LEXIQUE : variables de contexte, redondance en clustering.
- **Fait (suite) :** **étape 10**. Chaque famille est résumée par sa moyenne : 8 variables (`T_int`, `RH_int`, `T_ext`, `RH_ext`, `Press_mm_hg`, `Windspeed`, `Visibility`, `lights`) ; `Tdewpoint` est retirée (calculée à partir de T et RH). |r| moyen de 0,27. Normalisation par StandardScaler (`X_ctx`). Un axe saison demeure : corrélation avec le numéro du jour de 0,84 pour `T_int`, −0,87 pour `RH_ext`, 0,69 pour `T_ext`, −0,45 pour `lights`.
- **Décisions :** option « un représentant par famille » plutôt que 25 colonnes ou une ACP (lisibilité). La saison est une variable confondante, à vérifier à l'étape 12.
- **Fait (suite) :** **étape 11**, K de 2 à 8 sur `X_ctx`. Coude net à K = 3 (part expliquée : 26 % → 40 %, puis +5 à 6 points par groupe). Silhouette 0,225 (K = 2) ≈ 0,222 (K = 3), puis environ 0,17. DB : 1,59 (K = 2), 1,52 (K = 3). Aucun groupe d'un seul jour.
- **Décisions :** choix provisoire **K = 3** (K = 2 candidat). La structure est un peu plus marquée qu'en partie A, mais reste faible.
- **Fait (suite) :** **étape 12**.
  - K = 2 = hiver (janvier à mars) / printemps (avril-mai) ; ARI de 0,70 avec 2 blocs chronologiques, donc une simple redécoupe du calendrier.
  - K = 3 : « hiver gris et venteux » (37 jours, humide 87 %, vent 5,8, pression 753, janvier-février), « printemps doux » (51 jours, 12 °C, avril-mai), « froid sec et calme » (48 jours, 3,8 °C, pression 759, présent de **janvier à avril**). ARI de 0,33 avec 3 blocs.
  - LEXIQUE : test de confusion avec le temps.
- **Décisions :** l'interprétation renforce **K = 3**. À l'étape 14, la comparaison la plus parlante sera groupe 0 contre groupe 2 (deux types de temps sur la même période d'hiver) ; pour le groupe 1, saison et contexte sont confondus.
- **Fait (suite) :** **étape 13**, stabilité. 20 `random_state` : ARI minimum de 1,000 (K = 2) et de 0,918 (K = 3). 50 sous-échantillons : ARI médian / minimum de 0,89 / 0,39 (K = 2) et de 0,86 / **0,69** (K = 3). Jaccard pour K = 3 : 0,86 / 0,95 / **0,92** (« froid sec et calme »), aucun groupe dissous.
- **Décisions :** **K = 3 retenu pour la partie B** : coude, meilleur DB, peu confondu avec le calendrier, stable. Test de robustesse proposé après l'étape 14 : refaire le clustering sans `lights` (indicateur de présence, proche du comportement de consommation).
- **Fait (suite) :** **étape 14**, consommation des groupes de contexte (`Appliances` en variable externe).
  - Moyennes de 94,6 / 99,5 / 98,5 Wh (97,4 au global). Part de jours « chargés » (partie A) : 19 / 24 / 20 % (21 % au global).
  - Même période (janvier-mars), « hiver gris » contre « froid sec » : médianes de 96 et 92 Wh, Mann–Whitney p = 0,38. « Printemps doux » contre les autres : p = 0,92.
  - **Conclusion : le contexte (météo, climat intérieur) n'explique pas la consommation**, c'est le comportement qui la fait varier. C'est cohérent avec le notebook 05 de Samir (capteurs d'importance ≈ 0 dans XGBoost).
  - **Découverte : heure d'été.** L'horloge ne saute pas le 27/03/2016, mais le pic du soir passe de 18 h à 17 h à cette date (6 h : 52 → 72 Wh). Les horodatages sont très probablement restés à l'heure d'hiver.
  - LEXIQUE : p-valeur / Mann–Whitney, horodatage sans heure d'été.
- **Blocages / questions :** ⚠️ **à signaler à Samir** : le train est surtout à l'heure d'hiver, la validation et le test entièrement à l'heure d'été, donc `hour`, `hour_sin`, `hour_cos` et la baseline « moyenne par heure » sont décalés d'1 h sur la validation et le test. Piste d'amélioration ou d'ablation : variable « heure légale » (+1 h à partir du 27/03), sans fuite. Le test sans `lights` devient secondaire (aucun écart de consommation à expliquer).
- **Prochaine étape :** conclusion générale du notebook 04 (partie A + partie B), puis push et fusion avec `partie-b`.

## 2026-11-27 — Fares — café 2 (démo Streamlit, étape 1 + point de méthode K-Means)
- **Fait :**
  - `app/app.py` : squelette à 3 pages (Données / Profils de journées / Prévision t+1h). La page **Données** est faite : chiffres clés, courbe sur une période choisie, rythme journalier moyen. Les données sont chargées une seule fois grâce à `@st.cache_data`. Les 3 pages sont testées avec `AppTest`, sans exception.
  - Relecture de la section démo du sujet : il demande une « démonstration de **prévision pour un scénario** » (Sujet 2, point 8). La page Prévision est donc le cœur de la démo.
  - LEXIQUE : Streamlit, `@st.cache_data`, AppTest.
- **Décisions :** la page Prévision utilisera d'abord les baselines, puis le meilleur modèle de Samir dès qu'il sera poussé.
- **Blocages / questions (à trancher avec Samir) :** ⚠️ le sujet (III.3) demande d'examiner la relation des clusters « avec la cible connue, **sans utiliser cette cible pour entraîner K-Means** ». Nos profils sont construits sur `Appliances`, la variable prédite, même si la cible t+1h n'est jamais utilisée. Un correcteur peut juger la relation clusters/cible circulaire. Deux options :
  1. garder et justifier (profilage de la consommation, problématique du Sujet 2) ;
  2. ajouter un K-Means sur des variables **sans `Appliances`** (températures, humidités, météo, `lights`), puis examiner la consommation de chaque groupe.
  Recommandation : l'option 2, en complément.
- **Prochaine étape :** démo, page Profils de journées (K = 2) ; décision sur le point K-Means avec Samir.

## 2026-11-27 — Fares — café 2 (notebook 04, étape 8 : ablation de la normalisation)
- **Fait :** ablation de la normalisation par ligne (chaque jour divisé par sa moyenne : forme sans niveau). K = 2 donne « journée tournée vers le soir » (79 jours, pic à 18 h) et « journée active » (57 jours, pic à 11 h). 26 des 28 jours « chargés » de la référence tombent dans « journée active », qui contient aussi 31 jours « ordinaires » de plus bas niveau. ARI avec la référence : 0,26. Métriques moins bonnes : silhouette 0,15 (contre 0,26), DB 2,20 (contre 1,87), stabilité médiane 0,93 mais minimum 0,14. LEXIQUE : ablation, normalisation par ligne.
- **Décisions :** on garde la normalisation par colonne et K = 2. L'ablation confirme que le contraste principal porte sur le **moment** de la consommation (journée ou soir), et que le niveau suit.
- **Blocages / questions :** cluster comme feature, toujours à trancher avec Samir.
- **Prochaine étape :** squelette de la démo Streamlit (`app/`).

## 2026-11-27 — Fares — café 2 (notebook 04, étape 7 : stabilité, choix final de K)
- **Fait :** stabilité par ARI et Jaccard par groupe.
  - 20 `random_state` : ARI minimum de 1,000 pour K = 2, de 0,898 pour K = 3.
  - 50 sous-échantillons de 80 % des jours : ARI médian de 1,00 pour K = 2 (min 0,66), de 0,77 pour K = 3 (min 0,37).
  - Le groupe « jour chargé » est solide (Jaccard 0,95 avec K = 2 comme avec K = 3). Le groupe « soirée prolongée » de K = 3 est fragile : Jaccard 0,62, dissous dans 46 % des tirages.
  - Ajout d'une conclusion du notebook (tableau des 4 critères) et de 4 notions au LEXIQUE (stabilité, ARI, Jaccard, sous-échantillonnage).
- **Décisions :** **K = 2 retenu** (« jour ordinaire » / « jour chargé en journée ») : meilleure silhouette, stabilité quasi parfaite, groupes interprétables. « Soirée prolongée » sera présentée comme une tendance, pas comme un type de journée. Structure faible, à dire honnêtement à la soutenance.
- **Blocages / questions :** toujours ouvert avec Samir : utilise-t-on le cluster comme feature ? Si oui, il faut réajuster scaler et K-Means sur les jours du train uniquement.
- **Prochaine étape :** ablation possible (normalisation par ligne : forme plutôt que niveau), puis squelette de la démo Streamlit (`app/`).

## 2026-11-27 — Fares — café 2 (notebook 04, étape 6 : Davies–Bouldin)
- **Fait :** Davies–Bouldin pour K = 2 à 8, ajouté au tableau `resultats`, avec une figure silhouette + DB. Valeurs : 1,87 (K = 2), 1,76 (K = 3), 2,01 (K = 4), 1,63 (5), 1,72 (6), 1,41 (7), 1,60 (8).
- **Décisions :** les K qui ont des groupes d'un seul jour (5, 7, 8) sont écartés : leur DB est artificiellement bas. La silhouette préfère K = 2, DB préfère K = 3 ; les deux éliminent K ≥ 4. Le choix reste donc entre K = 2 et K = 3.
- **Blocages / questions :** aucun.
- **Prochaine étape :** étape 7, stabilité. On compare les découpages entre plusieurs `random_state` et sur des sous-échantillons de jours (indice de Rand ajusté) pour départager K = 2 et K = 3.

## 2026-11-27 — Fares — café 2 (notebook 04, étape 5 : interprétation des centres)
- **Fait :**
  - `04_kmeans.ipynb`, étape 5 : centres K = 2 et K = 3 ramenés en Wh (`inverse_transform`), résumé chiffré par cluster, croisement avec le calendrier (après coup, sans fuite).
  - **K = 2** : « jour ordinaire » (108 jours, ≈ 85 Wh, un pic à 18 h) / « jour chargé en journée » (28 jours, ≈ 145 Wh, haut de 8 h à 18 h, pic à 11 h).
  - **K = 3** : le groupe « chargé » est conservé (27 des 28 jours restent ensemble). Les jours ordinaires se coupent en 92 « ordinaires » et 17 « soirée prolongée » (pic ≈ 260 Wh entre 18 h et 20 h).
  - Le calendrier **n'explique pas** les groupes : 28 % de week-ends dans chaque cluster K = 2 (28 % au global). Légère tendance week-end dans « soirée prolongée » (41 %, mais sur 7 jours seulement).
  - LEXIQUE : 5 notions (interprétation des clusters, `inverse_transform`, variable externe, `crosstab`, consommation de fond).
- **Décisions :** pas encore de choix final. K = 3 est interprétable, mais sa silhouette reste plus basse (0,21 contre 0,26).
- **Blocages / questions :** au premier essai, le script d'insertion des cellules avait cassé `"
"` et `	imes`. C'est corrigé et le notebook a été réexécuté de bout en bout sans erreur.
- **Prochaine étape :** étape 6, Davies–Bouldin pour K = 2 à 8 ; puis étape 7, stabilité (plusieurs `random_state`, sous-échantillons).

## 2026-11-27 — Fares — café 2 (point d'avancement, ROADMAP)
- **Fait :** ROADMAP mise à jour : le café 2, prévu les 29-30/11, a eu lieu le **27/11**. Ses sous-tâches sont détaillées : fusion ✅, début K-Means ✅, tuning des 5 modèles ⏳.
- **Décisions :** les dates de la ROADMAP sont **indicatives**. Seuls l'ordre des étapes et la deadline du 06/12 minuit comptent, on peut aller plus vite. La case « Café 2 » sera cochée quand les 5 modèles de Samir seront poussés.
- **Blocages / questions :** côté Samir, rien de nouveau sur GitHub depuis `734cbad` (baselines) : le notebook 05 et le passage du notebook 03 sur `build_features` + `chrono_split` restent à faire.
- **Prochaine étape :** notebook 04, étape 5 : interprétation des centres K = 2 / K = 3.

## 2026-11-27 — Fares — café 2 (notebook 04 K-Means, étapes 1 à 4)
- **Fait :**
  - Git : la PR #1 `partie-a` → `main` a été fusionnée sur GitHub (`88345fd`). `git pull` sur `main`, puis `git merge main` dans `partie-a` (fast-forward, sans conflit).
  - `notebooks/04_kmeans.ipynb`, exécuté de bout en bout :
    1. notions : clustering, K-Means, centroïdes ;
    2. profils journaliers : 136 jours complets × 24 heures (moyenne horaire de `Appliances`). Le 11/01 et le 27/05, incomplets, sont retirés. La cible t+1h n'est pas utilisée ;
    3. StandardScaler par heure : l'écart-type entre les jours va d'environ 7 Wh (4 h) à environ 112 Wh (11 h). Sans normalisation, la journée écraserait la nuit ;
    4. K de 2 à 8 (`n_init=10`, `random_state=42`) : pas de coude net ; silhouette 0,26 (K=2), 0,21 (K=3), environ 0,10 dès K=4. À partir de K=5, des groupes d'un seul jour apparaissent. Structure faible : K=2 n'« explique » que 16 % de l'inertie.
  - LEXIQUE : 13 notions (non supervisé, clustering, K-Means, centroïde, `n_init`/`k-means++`, profil journalier, pivot, distance euclidienne, StandardScaler, inertie, coude, silhouette, structure faible).
- **Décisions :** choix **provisoire K = 2**, avec K = 3 comme candidat. Scaler et K-Means sont ajustés sur les 136 jours, parce que l'analyse est exploratoire.
- **Blocages / questions :** ⚠️ si le numéro de cluster devient une feature des modèles de Samir, il faudra ajuster le scaler et K-Means sur les jours du train uniquement (sinon fuite). À discuter avec Samir. Ablation possible : normaliser par ligne (forme de la journée plutôt que niveau).
- **Prochaine étape :** départager K = 2 et K = 3 : interprétation des centres (semaine/week-end, jours chargés/calmes), Davies–Bouldin, stabilité (plusieurs `random_state` / sous-échantillons).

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
