# Cahier des charges · Prédire le temps d'un coureur amateur sur semi-marathon et marathon

## La question

Quel plan de préparation, exigeant ou prudent, le coach de l'application doit-il attribuer à chaque coureur amateur qui prépare un semi-marathon ou un marathon, à partir du temps que nous prédisons sur ses dernières courses, pour viser son vrai niveau à ± 3 minutes sur semi (± 6 minutes sur marathon) sans le pousser vers la surcharge ?

| Marqueur | Dans la phrase |
|---|---|
| Décision | attribuer un plan exigeant ou un plan prudent |
| Mesure | écart au vrai chrono (± 3 min semi, ± 6 min marathon), prédictions trop optimistes |
| Périmètre | coureurs amateurs de l'application qui préparent un semi ou un marathon |
| Responsable | le coach ; le responsable des coachs signe les seuils |

## 1. La décision

Le coach, au début de chaque cycle de préparation (environ 12 semaines avant la course) : attribuer un **plan exigeant** (allures calées sur le temps prédit) ou un **plan prudent** (allures plus lentes, volume progressif).

- **Prédiction trop optimiste** : le coureur s'entraîne au-dessus de son niveau, risque la surcharge puis la blessure, donc plusieurs semaines d'arrêt et souvent un abandon de la course. C'est l'erreur la plus coûteuse.
- **Prédiction trop prudente** : le coureur s'entraîne sous son niveau et progresse moins, sans risque physique.

Une minute d'optimisme coûte donc plus qu'une minute de prudence ; le ratio exact se fixe avec le responsable des coachs.

## 2. La cible

`temps_course_s` = `moving_time` (en secondes) d'une course à pied enregistrée sur Strava, ramené à la distance visée (21,0975 km pour le semi, 42,195 km pour le marathon).

- **Prédite** au début du cycle de préparation, à partir des X dernières courses du coureur (X est un paramètre testé).
- **Connue** le jour de la course, à l'arrivée, donc après la décision.
- **Pour évaluer sur nos données**, on cache la dernière course longue de chaque coureur (≥ 10 km) et on la prédit à partir des courses qui la précèdent dans le temps.

**Ce que la cible ne capture pas :** la météo, la fatigue, le sommeil et l'état de forme du jour ; et une sortie de 21 km à l'entraînement n'est pas un semi couru à fond. Le vrai chrono officiel n'est disponible que pour une minorité de coureurs (par exemple la sortie `user_2_a052`, 21,2 km en 1h27, proche d'un semi couru à fond).

## 3. La métrique

- **Métrique métier :** part des coureurs dont le temps prédit tombe à ± 3 min du vrai temps sur semi (± 6 min sur marathon), et part des prédictions **trop optimistes de plus de 3 min**, à garder sous 10 % (seuil à valider avec le responsable des coachs).
- **Seuil d'utilité :** le modèle n'est utile que s'il fait mieux que la formule de Riegel (exposant 1,06), qui donne environ 12 % d'erreur sur l'utilisateur 2, sur les mêmes courses cachées.
- **Métrique de modèle suivie sur la validation :** MAE en minutes et erreur relative moyenne (MAPE), avec un découpage par date (jamais de course future dans l'entraînement).

## 4. Les garde-fous

- **Fuites :** aucune activité postérieure à la date de prédiction n'entre dans le modèle ; la course à prédire est exclue de ses propres entrées. Vérifié dans le code par un découpage strict sur `start_date`.
- **Données personnelles et de santé :** identifiants pseudonymisés (`user_1` à `user_6`), aucune position GPS, aucun nom. La fréquence cardiaque est une donnée de santé : utilisée seulement en agrégé, jamais publiée. Les données brutes ne sont pas versées sur le dépôt GitHub.
- **Personnes à protéger :** les débutants et les coureurs qui reprennent après une blessure, pour qui une prédiction optimiste est la plus dangereuse. Avec moins de 5 courses récentes (moins de 6 semaines), sans sortie de plus de 10 km ou sans fréquence cardiaque, le modèle ne donne pas de chrono : il donne une fourchette avec un indice de confiance faible, ou refuse de prédire.
- **Décision humaine :** le modèle n'attribue jamais un plan seul, le coach décide. Signé : le responsable des coachs, qui peut suspendre le modèle.

## 5. Les données

- **Source :** export de l'API Strava d'une application de running (6 utilisateurs, 100 dernières activités chacun), transmis par un membre de l'équipe de l'application. Deux fichiers reliés par `activity_key` : `dataset_6users_100activities.csv` (une ligne par activité, 32 colonnes) et `dataset_6users_100activities_streams.csv.gz` (mesures seconde par seconde : fréquence cardiaque, vitesse, altitude, puissance).
- **Licence et accès :** usage limité au cadre de ce projet d'école, avec l'accord de l'application (accord écrit du 16 octobre 2026) ; données anonymisées, non republiées, soumises aux conditions de l'API Strava. **Plan B public :** le jeu Kaggle *Marathon Time Predictions* (87 coureurs du marathon de Prague 2017, allure et volume d'entraînement, temps réel), licence à vérifier sur la page Kaggle.
- **Période :** du 23 août 2025 au 24 septembre 2026 ; 600 activités, dont 360 courses exploitables ; environ 1,5 million de lignes de streams.
- **Ce qui manque :** fréquence cardiaque absente sur 12 % des activités et puissance sur 61 % ; aucune donnée météo ; presque aucun chrono officiel de semi ou de marathon ; 6 coureurs seulement, plutôt réguliers (biais de sélection). Nous écartons les activités qui ne sont pas des courses (vélo, natation, randonnée…), les allures au-delà de 10 min/km (marche, arrêts) et la course `user_5_a043`, qui n'a pas de streams.

## 6. Le plan

- **Naïf :** formule de Riegel (exposant 1,06), moyennée sur les X dernières courses.
- **Meilleur raisonnable :** régression linéaire (OLS) sur le log du temps, avec la distance, le dénivelé, la fréquence cardiaque moyenne et le volume récent ; un exposant de Riegel propre à chaque coureur.
- **Lourd :** gradient boosting (XGBoost ou LightGBM) avec des variables tirées des streams (dérive cardiaque, régularité de l'allure).
- **Jalons :** 16 décembre 2026, cahier des charges et Riegel reproductible dans le dépôt ; 29 janvier 2027, OLS avec validation par date (jalon 2) ; veille de la soutenance (février 2027), boosting, comparaison des trois modèles et présentation.
- **Rôles :** Raphael Données, Tristan Modèle, Tom Revue au jalon 1, puis rotation à chaque jalon.

## Qui nous sommes

### La persona

L'équipe data de l'application de running dont proviennent nos données. Elle travaille pour les **coachs** de l'application, qui attribuent les plans de préparation. Le **responsable des coachs** signe les seuils, les garde-fous et la mise en service.

### Les vraies personnes

| Membre | Parcours | Métier visé | Pourquoi ce track | Centres d'intérêt |
|---|---|---|---|---|
| Raphael Petitjean | Centrale Méditerranée, option DDEFI, track Data | Project manager aéronautique | pour travailler dans la data | course à pied, basket, musculation |
| Tristan Semet | Centrale Méditerranée, option DDEFI, track Finance | Analyste Transaction Services | pour travailler dans la finance | course à pied, football |
| Tom Le Bras | Centrale Méditerranée (prépa MPSI-PSI), option DDEFI, track Finance ; stages en M&A (boutique small-cap), en conseil financier et en recherche en économétrie | Analyste M&A | pour travailler dans la finance | course à pied, musculation, JJB |

Nous avons choisi ce sujet parce que la course à pied est notre passion commune, et pour travailler sur des données réelles d'utilisateurs plutôt que sur un jeu d'école.
