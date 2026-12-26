import numpy as np
import pytest

import ipl


@pytest.fixture(scope="module")
def matches():
    return ipl.load()


def test_every_team_has_one_name(matches):
    names = set(matches["team1"]) | set(matches["team2"])
    assert not names & set(ipl.RENAMED)


def test_match_numbers_are_unique(matches):
    assert matches["match_number"].is_unique


def test_every_match_has_two_teams(matches):
    table = ipl.win_table(matches, min_matches=0)
    assert table["played"].sum() == 2 * len(matches)
    assert table["won"].sum() == matches["winner"].notna().sum()


def test_winner_played_the_match(matches):
    d = ipl.decided(matches)
    assert ((d["winner"] == d["team1"]) | (d["winner"] == d["team2"])).all()


def test_p_value():
    simulated = np.array([0.40, 0.49, 0.50, 0.60])
    assert ipl.p_value(simulated, 0.60) == 0.5
