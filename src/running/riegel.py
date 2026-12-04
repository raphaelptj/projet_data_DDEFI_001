"""Modèle naïf : la formule de Riegel, T2 = T1 x (D2 / D1) ** b."""

import pandas as pd

DISTANCE_SEMI_M = 21097.5
DISTANCE_MARATHON_M = 42195.0
EXPOSANT_STANDARD = 1.06


def riegel(temps_s: float, distance_m: float, distance_cible_m: float,
           exposant: float = EXPOSANT_STANDARD) -> float:
    """Temps prédit (s) sur distance_cible_m à partir d'un effort (temps_s, distance_m)."""
    if distance_m <= 0 or temps_s <= 0:
        raise ValueError("distance et temps doivent être strictement positifs")
    return temps_s * (distance_cible_m / distance_m) ** exposant


def predire_depuis_courses(courses: pd.DataFrame, distance_cible_m: float,
                           exposant: float = EXPOSANT_STANDARD) -> pd.Series:
    """Une prédiction Riegel par course (colonnes moving_time et distance, en s et m)."""
    return courses["moving_time"] * (distance_cible_m / courses["distance"]) ** exposant


def format_hms(secondes: float) -> str:
    """Ex. : 5222 s donne 1h 27m."""
    heures, reste = divmod(int(round(secondes)), 3600)
    return f"{heures}h {reste // 60:02d}m"
