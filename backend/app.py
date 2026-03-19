"""Flask API for NCAA bracket predictions."""

from flask import Flask, jsonify, request
from flask_cors import CORS
from predictor import simulate_bracket, team_power_rating
from bracket_data import BRACKET_2026, TEAM_STATS

app = Flask(__name__)
CORS(app)


@app.route("/api/bracket", methods=["GET"])
def get_bracket():
    """Return the raw 2026 bracket data."""
    return jsonify(BRACKET_2026)


@app.route("/api/predict", methods=["GET"])
def predict():
    """Simulate the bracket and return predictions.

    Query params:
        upset_factor: float 0.0-1.0 (default 0.15)
        seed: int random seed for reproducibility (optional)
    """
    upset_factor = request.args.get("upset_factor", 0.15, type=float)
    upset_factor = max(0.0, min(1.0, upset_factor))
    seed = request.args.get("seed", None, type=int)

    result = simulate_bracket(upset_factor=upset_factor, seed=seed)
    return jsonify(result)


@app.route("/api/teams", methods=["GET"])
def get_teams():
    """Return all teams with their power ratings."""
    teams = []
    for team, stats in TEAM_STATS.items():
        wins, losses, off_ppg, def_ppg = stats
        teams.append({
            "name": team,
            "wins": wins,
            "losses": losses,
            "offense_ppg": off_ppg,
            "defense_ppg": def_ppg,
            "scoring_margin": round(off_ppg - def_ppg, 1),
            "power_rating": round(team_power_rating(team), 1),
        })
    teams.sort(key=lambda t: t["power_rating"], reverse=True)
    return jsonify(teams)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
