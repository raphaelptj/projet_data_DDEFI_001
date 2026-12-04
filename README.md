# Prédire le temps d'un coureur amateur sur semi-marathon et marathon

Projet data du cours DDEFI · Data en Entreprise (Centrale Méditerranée, 2026-2027).
Équipe : Raphael Petitjean, Tristan Semet, Tom Le Bras.

À partir des séances Strava d'un coureur, on prédit son temps sur semi-marathon et marathon, pour que son coach lui attribue un plan de préparation exigeant ou prudent. Le cadrage complet (question, décision, cible, métrique, garde-fous, données, plan, équipe) est dans **[docs/cahier-des-charges.md](docs/cahier-des-charges.md)**.

## Contenu du dépôt

```
├── docs/cahier-des-charges.md          jalon 1 : cadrage du projet
├── notebooks/01_exploration_baseline.ipynb
│                                       exploration des données + modèle naïf (Riegel)
├── src/running/
│   ├── data.py                         chargement et filtrage des activités et streams
│   └── riegel.py                       formule de Riegel (modèle naïf)
├── tests/test_riegel.py                tests unitaires
└── data/raw/                           données (non versionnées, voir plus bas)
```

## Les données

Elles viennent de l'export Strava d'une application de running (6 utilisateurs pseudonymisés, 600 activités) et ne sont **pas publiées** sur ce dépôt. Pour faire tourner le code, placez les deux fichiers reçus dans `data/raw/` :

- `dataset_6users_100activities.csv`
- `dataset_6users_100activities_streams.csv.gz`

## Lancer le projet

```bash
pip install -r requirements.txt
python -m pytest                     # tests
cd notebooks && jupyter notebook     # ouvrir 01_exploration_baseline.ipynb
```

## Où en est-on

| Jalon | Date | Contenu |
|---|---|---|
| Jalon 1 | 16 déc. 2026 | cahier des charges, modèle naïf de Riegel (≈ 12 % d'erreur sur l'utilisateur 2) |
| Jalon 2 | 29 janv. 2027 | régression linéaire (OLS) avec validation par date |
| Final | février 2027 | gradient boosting, comparaison des trois modèles, soutenance |
