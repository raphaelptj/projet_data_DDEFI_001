"""Chargement et nettoyage des données Strava du projet."""

from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parents[2]
DOSSIER_DONNEES = RACINE / "data" / "raw"
FICHIER_ACTIVITES = "dataset_6users_100activities.csv"
FICHIER_STREAMS = "dataset_6users_100activities_streams.csv.gz"

ALLURE_MAX_MIN_KM = 10  # au-delà : marche ou arrêts, on écarte
DISTANCE_MIN_KM = 1


def charger_activites(dossier: Path = DOSSIER_DONNEES) -> pd.DataFrame:
    """Une ligne par activité, avec distance (km), durée (min) et allure (min/km)."""
    df = pd.read_csv(dossier / FICHIER_ACTIVITES, parse_dates=["start_date"])
    df["distance_km"] = df["distance"] / 1000
    df["duree_min"] = df["moving_time"] / 60
    vitesse = df["average_speed"].where(df["average_speed"] > 0)
    df["allure_min_km"] = (1000 / vitesse) / 60
    return df


def charger_streams(dossier: Path = DOSSIER_DONNEES) -> pd.DataFrame:
    """Mesures seconde par seconde, reliées aux activités par activity_key."""
    return pd.read_csv(dossier / FICHIER_STREAMS)


def filtrer_courses(df: pd.DataFrame, allure_max_min_km: float | None = None) -> pd.DataFrame:
    """Garde les courses à pied : type Run, plus de 1 km, vitesse non nulle.

    allure_max_min_km : si donné (par ex. ALLURE_MAX_MIN_KM), écarte aussi les allures
    plus lentes (marche, arrêts).
    """
    masque = (
        (df["type"] == "Run")
        & (df["distance_km"] > DISTANCE_MIN_KM)
        & (df["average_speed"] > 0)
    )
    if allure_max_min_km is not None:
        masque &= df["allure_min_km"] < allure_max_min_km
    return df.loc[masque].copy()
