# Roadmap
> Les dates sont indicatives : seuls l'ordre des étapes et la deadline du **06/12 minuit** comptent. On peut avancer plus vite.

- [x] Café 1 (26-27/11) : structure, EDA initiale, 4 décisions figées
- [x] Distance : Fares = EDA complète + features · Samir = baselines + pipeline d'évaluation
- [x] Café 2 (prévu 29-30/11, **avancé au 27/11**) : fusion, tuning des 5 modèles, début K-Means
  - [x] fusion `partie-a` → `main` (PR #1)
  - [x] K-Means (notebook 04 : étapes 1 à 8 dont ablation, K = 2 retenu)
  - [x] tuning des 5 modèles (Samir), poussés sur `partie-b` le 27/11 au soir
- [ ] Distance : Fares = K-Means + squelette démo · Samir = tuning final + analyse des erreurs
  - [x] B : tuning final + analyse des erreurs (notebooks 03 et 05)
  - [x] A : K-Means complet, parties A (consommation, K = 2) et B (contexte sans `Appliances`, K = 3)
  - [x] A : squelette de la démo Streamlit (3 pages : Données, Profils de journées, Prévision t+1h)
- [x] Café 3 (avancé au 29/11) : ablations, amélioration, figures → RÉSULTATS GELÉS (évaluation finale sur le test, notebook 10)
- [ ] Distance : rédaction de l'article, démo, README
- [ ] Café 4 (05/12) : relecture, slides, test de reproduction → DÉPÔT 06/12 minuit
- [ ] Visio (07/12) : répétition → SOUTENANCE 08/12
