"""Load and analyse IPL results. The notebook tells the story with these functions."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BLUE, ORANGE, GREY = "#257de0", "#f47230", "#c3c8d4"

# Four teams have two spellings or names in the data
RENAMED = {
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
}


def load(path: str = "data/ipl_matches.csv") -> pd.DataFrame:
    m = pd.read_csv(path, parse_dates=["match_date"])
    cols = ["team1", "team2", "toss_winner", "winner"]
    m[cols] = m[cols].replace(RENAMED)
    m["city"] = m["city"].replace({"Bangalore": "Bengaluru"})
    m["season"] = m["match_date"].dt.year
    return m


def win_table(m: pd.DataFrame, min_matches: int = 60) -> pd.DataFrame:
    """Matches played and won per team. Ties and no-results count as played."""
    t = pd.DataFrame(
        {
            "played": pd.concat([m["team1"], m["team2"]]).value_counts(),
            "won": m["winner"].value_counts(),
        }
    )
    t["won"] = t["won"].fillna(0).astype(int)
    t["win_%"] = (t["won"] / t["played"] * 100).round(1)
    return t[t["played"] >= min_matches].sort_values("win_%", ascending=False)


def decided(m: pd.DataFrame) -> pd.DataFrame:
    """Matches with a winner, and whether the toss winner was the one."""
    d = m[m["result"] == "Win"].copy()
    d["toss_helped"] = d["toss_winner"] == d["winner"]
    return d


def toss_simulation(n_matches: int, worlds: int = 10_000, seed: int = 11) -> np.ndarray:
    """Share of matches won by the toss winner in worlds where the toss has no effect."""
    return np.random.default_rng(seed).binomial(n_matches, 0.5, worlds) / n_matches


def p_value(simulated: np.ndarray, real: float) -> float:
    return float((abs(simulated - 0.5) >= abs(real - 0.5)).mean())


def _style(ax, title):
    ax.set_title(title, loc="left", weight="bold")
    ax.spines[["top", "right"]].set_visible(False)


def plot_wins(table: pd.DataFrame):
    s = table["win_%"].sort_values()
    fig, ax = plt.subplots(figsize=(8, 4.2))
    bars = ax.barh(s.index, s, color=[BLUE if v >= 50 else GREY for v in s])
    ax.bar_label(bars, fmt="%.0f%%", padding=4)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    _style(ax, "Share of matches won (blue: half or more), teams with 60+ matches")
    fig.tight_layout()
    return fig


def plot_toss(simulated: np.ndarray, real: float, n_matches: int):
    # Every bar covers four whole matches, otherwise the bars look ragged
    low = np.floor(simulated.min() * n_matches)
    edges = np.arange(low - 0.5, simulated.max() * n_matches + 4, 4) / n_matches * 100
    fig, ax = plt.subplots(figsize=(8, 3.4))
    ax.hist(simulated * 100, bins=edges, color="#c3d9f3", edgecolor="white")
    ax.axvline(real * 100, color=ORANGE, linewidth=2.5)
    ax.text(real * 100 + 0.15, ax.get_ylim()[1] * 0.92, f"Real IPL: {real:.1%}", weight="bold")
    ax.set(xlabel="Matches won by the toss winner (%)", ylabel="Simulated histories")
    _style(ax, "10,000 simulated IPL histories in which the toss does not matter")
    fig.tight_layout()
    return fig


def plot_field_first(m: pd.DataFrame):
    f = (m["toss_decision"] == "field").groupby(m["season"]).mean() * 100
    fig, ax = plt.subplots(figsize=(8, 3.4))
    ax.plot(f.index, f, marker="o", linewidth=2.4, color=BLUE)
    ax.axhline(50, color=GREY, linestyle="--", linewidth=1)
    ax.set(ylabel="Chose to field (%)", ylim=(0, 100), xticks=range(2008, m["season"].max() + 1, 3))
    _style(ax, "Captains who win the toss now prefer to field first")
    fig.tight_layout()
    return fig
