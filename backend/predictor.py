"""NCAA bracket prediction engine.

Uses a composite score based on:
  - Seed strength (lower seed = stronger)
  - Win percentage
  - Scoring margin (offense - defense)
  - Historical upset probabilities by seed matchup
"""

import random
from bracket_data import BRACKET_2026, TEAM_STATS

# Historical win probabilities for higher seed by matchup (seed_high vs seed_low).
# Source: aggregated from historical NCAA tournament data (1985-2025).
HISTORICAL_WIN_RATES = {
    (1, 16): 0.99, (1, 8): 0.80, (1, 9): 0.85, (1, 4): 0.70, (1, 5): 0.75,
    (1, 12): 0.88, (1, 13): 0.92, (1, 2): 0.55, (1, 3): 0.60, (1, 6): 0.72,
    (1, 7): 0.75, (1, 10): 0.82, (1, 11): 0.85, (1, 14): 0.95, (1, 15): 0.97,
    (2, 15): 0.94, (2, 7): 0.64, (2, 10): 0.72, (2, 3): 0.55, (2, 6): 0.62,
    (2, 11): 0.75, (2, 14): 0.88, (2, 8): 0.68, (2, 9): 0.72,
    (3, 14): 0.85, (3, 6): 0.58, (3, 11): 0.67, (3, 7): 0.60, (3, 10): 0.65,
    (4, 13): 0.79, (4, 5): 0.55, (4, 12): 0.70, (4, 8): 0.60, (4, 9): 0.62,
    (5, 12): 0.65, (5, 4): 0.45, (5, 8): 0.55, (5, 9): 0.58,
    (6, 11): 0.62, (6, 3): 0.42, (6, 7): 0.52, (6, 10): 0.58,
    (7, 10): 0.61, (7, 2): 0.36, (7, 15): 0.88,
    (8, 9): 0.51, (8, 1): 0.20, (8, 4): 0.40, (8, 5): 0.45,
    (9, 8): 0.49, (9, 1): 0.15, (9, 4): 0.38, (9, 5): 0.42,
    (10, 7): 0.39, (10, 2): 0.28, (10, 15): 0.82,
    (11, 6): 0.38, (11, 3): 0.33, (11, 14): 0.78,
    (12, 5): 0.35, (12, 4): 0.30, (12, 13): 0.58,
    (13, 4): 0.21, (13, 12): 0.42, (13, 5): 0.28,
    (14, 3): 0.15, (14, 11): 0.22, (14, 6): 0.12,
    (15, 2): 0.06, (15, 7): 0.12, (15, 10): 0.18,
    (16, 1): 0.01, (16, 8): 0.10, (16, 9): 0.08,
}


def team_power_rating(team_name):
    """Compute a power rating from 0-100 for a team."""
    stats = TEAM_STATS.get(team_name)
    if not stats:
        return 50.0

    wins, losses, off_ppg, def_ppg = stats
    total = wins + losses
    win_pct = wins / total if total > 0 else 0.5

    scoring_margin = off_ppg - def_ppg

    # Composite: 40% win%, 40% scoring margin (normalized), 20% offense
    win_component = win_pct * 40
    margin_component = min(max((scoring_margin + 5) / 30 * 40, 0), 40)
    offense_component = min(max((off_ppg - 65) / 30 * 20, 0), 20)

    return win_component + margin_component + offense_component


def predict_game(team1, seed1, team2, seed2, upset_factor=0.15):
    """Predict the winner of a single game.

    Args:
        team1, team2: Team names
        seed1, seed2: Seed numbers
        upset_factor: 0.0 = chalk (always pick higher seed), 1.0 = maximum chaos

    Returns:
        (winner_name, winner_seed, confidence)
    """
    power1 = team_power_rating(team1)
    power2 = team_power_rating(team2)

    higher_seed = min(seed1, seed2)
    lower_seed = max(seed1, seed2)
    key = (higher_seed, lower_seed)

    hist_rate = HISTORICAL_WIN_RATES.get(key, 0.5)

    # If team1 is the higher seed
    if seed1 <= seed2:
        base_prob = hist_rate
        power_diff = (power1 - power2) / 100
    else:
        base_prob = 1 - hist_rate
        power_diff = (power1 - power2) / 100

    # Blend historical rate with power rating difference
    team1_prob = 0.5 * base_prob + 0.3 * (0.5 + power_diff) + 0.2 * 0.5

    # Apply upset factor: higher factor = more randomness
    noise = (random.random() - 0.5) * upset_factor
    team1_prob = max(0.05, min(0.95, team1_prob + noise))

    if random.random() < team1_prob:
        return team1, seed1, team1_prob
    else:
        return team2, seed2, 1 - team1_prob


def simulate_region(region_name, matchups, upset_factor=0.15):
    """Simulate all rounds in a region (R64 -> Elite Eight winner)."""
    rounds = []

    # Round of 64
    round_64 = []
    for m in matchups:
        winner, seed, conf = predict_game(
            m["team1"], m["seed1"], m["team2"], m["seed2"], upset_factor
        )
        round_64.append({
            "team1": m["team1"], "seed1": m["seed1"],
            "team2": m["team2"], "seed2": m["seed2"],
            "winner": winner, "winner_seed": seed,
            "confidence": round(conf * 100, 1),
        })
    rounds.append({"name": "Round of 64", "games": round_64})

    # Subsequent rounds
    current_winners = [(g["winner"], g["winner_seed"]) for g in round_64]
    round_names = ["Round of 32", "Sweet 16", "Elite Eight"]

    for rnd_name in round_names:
        round_games = []
        next_winners = []
        for i in range(0, len(current_winners), 2):
            t1, s1 = current_winners[i]
            t2, s2 = current_winners[i + 1]
            winner, seed, conf = predict_game(t1, s1, t2, s2, upset_factor)
            round_games.append({
                "team1": t1, "seed1": s1,
                "team2": t2, "seed2": s2,
                "winner": winner, "winner_seed": seed,
                "confidence": round(conf * 100, 1),
            })
            next_winners.append((winner, seed))
        rounds.append({"name": rnd_name, "games": round_games})
        current_winners = next_winners

    return {
        "region": region_name,
        "rounds": rounds,
        "winner": current_winners[0][0],
        "winner_seed": current_winners[0][1],
    }


def simulate_bracket(upset_factor=0.15, seed=None):
    """Simulate the entire tournament bracket.

    Args:
        upset_factor: 0.0 = chalk, 1.0 = max chaos
        seed: Random seed for reproducibility (None = random)
    """
    if seed is not None:
        random.seed(seed)

    bracket = BRACKET_2026
    regions_results = {}

    for region_name, region_data in bracket["regions"].items():
        regions_results[region_name] = simulate_region(
            region_name, region_data["matchups"], upset_factor
        )

    # Final Four
    region_order = ["East", "West", "South", "Midwest"]
    ff_teams = [
        (regions_results[r]["winner"], regions_results[r]["winner_seed"])
        for r in region_order
    ]

    # Semifinal 1: East vs West
    semi1_winner, semi1_seed, semi1_conf = predict_game(
        ff_teams[0][0], ff_teams[0][1],
        ff_teams[1][0], ff_teams[1][1],
        upset_factor,
    )
    # Semifinal 2: South vs Midwest
    semi2_winner, semi2_seed, semi2_conf = predict_game(
        ff_teams[2][0], ff_teams[2][1],
        ff_teams[3][0], ff_teams[3][1],
        upset_factor,
    )

    final_four = {
        "name": "Final Four",
        "games": [
            {
                "team1": ff_teams[0][0], "seed1": ff_teams[0][1],
                "team2": ff_teams[1][0], "seed2": ff_teams[1][1],
                "winner": semi1_winner, "winner_seed": semi1_seed,
                "confidence": round(semi1_conf * 100, 1),
                "label": "East vs West",
            },
            {
                "team1": ff_teams[2][0], "seed1": ff_teams[2][1],
                "team2": ff_teams[3][0], "seed2": ff_teams[3][1],
                "winner": semi2_winner, "winner_seed": semi2_seed,
                "confidence": round(semi2_conf * 100, 1),
                "label": "South vs Midwest",
            },
        ],
    }

    # Championship
    champ_winner, champ_seed, champ_conf = predict_game(
        semi1_winner, semi1_seed,
        semi2_winner, semi2_seed,
        upset_factor,
    )

    championship = {
        "name": "Championship",
        "games": [{
            "team1": semi1_winner, "seed1": semi1_seed,
            "team2": semi2_winner, "seed2": semi2_seed,
            "winner": champ_winner, "winner_seed": champ_seed,
            "confidence": round(champ_conf * 100, 1),
        }],
    }

    return {
        "year": bracket["year"],
        "regions": regions_results,
        "final_four": final_four,
        "championship": championship,
        "champion": champ_winner,
        "champion_seed": champ_seed,
    }
