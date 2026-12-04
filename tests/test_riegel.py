import pandas as pd
import pytest

from running.riegel import DISTANCE_SEMI_M, format_hms, predire_depuis_courses, riegel


def test_meme_distance_rend_le_meme_temps():
    assert riegel(3000, 10000, 10000) == pytest.approx(3000)


def test_exposant_1_est_un_produit_en_croix():
    assert riegel(3000, 10000, 20000, exposant=1.0) == pytest.approx(6000)


def test_exposant_standard_ralentit_sur_plus_long():
    assert riegel(3000, 10000, 20000) > 6000


def test_distance_nulle_refusee():
    with pytest.raises(ValueError):
        riegel(3000, 0, 21097.5)


def test_prediction_vectorisee_identique_a_la_formule():
    courses = pd.DataFrame({"moving_time": [572.0, 5222.0], "distance": [3218.2, 21224.9]})
    attendu = [riegel(t, d, DISTANCE_SEMI_M) for t, d in zip(courses.moving_time, courses.distance)]
    assert list(predire_depuis_courses(courses, DISTANCE_SEMI_M)) == pytest.approx(attendu)


def test_format_hms():
    assert format_hms(5222) == "1h 27m"
