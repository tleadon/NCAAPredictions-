"""2026 NCAA Men's Division I Tournament bracket data."""

BRACKET_2026 = {
    "year": 2026,
    "regions": {
        "East": {
            "matchups": [
                {"seed1": 1, "team1": "Duke", "seed2": 16, "team2": "Siena"},
                {"seed1": 8, "team1": "Ohio State", "seed2": 9, "team2": "TCU"},
                {"seed1": 5, "team1": "St. John's", "seed2": 12, "team2": "Northern Iowa"},
                {"seed1": 4, "team1": "Kansas", "seed2": 13, "team2": "Cal Baptist"},
                {"seed1": 6, "team1": "Louisville", "seed2": 11, "team2": "South Florida"},
                {"seed1": 3, "team1": "Michigan State", "seed2": 14, "team2": "North Dakota State"},
                {"seed1": 7, "team1": "UCLA", "seed2": 10, "team2": "UCF"},
                {"seed1": 2, "team1": "UConn", "seed2": 15, "team2": "Furman"},
            ]
        },
        "West": {
            "matchups": [
                {"seed1": 1, "team1": "Arizona", "seed2": 16, "team2": "Long Island"},
                {"seed1": 8, "team1": "Villanova", "seed2": 9, "team2": "Utah State"},
                {"seed1": 5, "team1": "Wisconsin", "seed2": 12, "team2": "High Point"},
                {"seed1": 4, "team1": "Arkansas", "seed2": 13, "team2": "Hawaii"},
                {"seed1": 6, "team1": "BYU", "seed2": 11, "team2": "Texas"},
                {"seed1": 3, "team1": "Gonzaga", "seed2": 14, "team2": "Kennesaw State"},
                {"seed1": 7, "team1": "Miami FL", "seed2": 10, "team2": "Missouri"},
                {"seed1": 2, "team1": "Purdue", "seed2": 15, "team2": "Queens"},
            ]
        },
        "South": {
            "matchups": [
                {"seed1": 1, "team1": "Florida", "seed2": 16, "team2": "Prairie View A&M"},
                {"seed1": 8, "team1": "Clemson", "seed2": 9, "team2": "Iowa"},
                {"seed1": 5, "team1": "Vanderbilt", "seed2": 12, "team2": "McNeese"},
                {"seed1": 4, "team1": "Nebraska", "seed2": 13, "team2": "Troy"},
                {"seed1": 6, "team1": "North Carolina", "seed2": 11, "team2": "VCU"},
                {"seed1": 3, "team1": "Illinois", "seed2": 14, "team2": "Penn"},
                {"seed1": 7, "team1": "Saint Mary's", "seed2": 10, "team2": "Texas A&M"},
                {"seed1": 2, "team1": "Houston", "seed2": 15, "team2": "Idaho"},
            ]
        },
        "Midwest": {
            "matchups": [
                {"seed1": 1, "team1": "Michigan", "seed2": 16, "team2": "Howard"},
                {"seed1": 8, "team1": "Georgia", "seed2": 9, "team2": "Saint Louis"},
                {"seed1": 5, "team1": "Texas Tech", "seed2": 12, "team2": "Akron"},
                {"seed1": 4, "team1": "Alabama", "seed2": 13, "team2": "Hofstra"},
                {"seed1": 6, "team1": "Tennessee", "seed2": 11, "team2": "SMU"},
                {"seed1": 3, "team1": "Virginia", "seed2": 14, "team2": "Wright State"},
                {"seed1": 7, "team1": "Kentucky", "seed2": 10, "team2": "Santa Clara"},
                {"seed1": 2, "team1": "Iowa State", "seed2": 15, "team2": "Tennessee State"},
            ]
        },
    },
}

# Team stats used in prediction model: (wins, losses, scoring_offense_ppg, scoring_defense_ppg)
# Based on 2025-26 season data from research
TEAM_STATS = {
    # East
    "Duke": (32, 2, 84.5, 65.2),
    "Siena": (23, 10, 72.1, 69.8),
    "Ohio State": (21, 12, 76.3, 72.1),
    "TCU": (22, 11, 75.8, 71.5),
    "St. John's": (25, 8, 78.2, 68.9),
    "Northern Iowa": (24, 9, 69.9, 65.5),
    "Kansas": (23, 10, 79.1, 70.3),
    "Cal Baptist": (24, 9, 74.2, 70.1),
    "Louisville": (24, 9, 80.5, 72.3),
    "South Florida": (21, 12, 74.1, 71.8),
    "Michigan State": (25, 7, 78.8, 68.5),
    "North Dakota State": (23, 10, 71.2, 68.9),
    "UCLA": (22, 10, 77.4, 71.2),
    "UCF": (22, 11, 76.5, 72.0),
    "UConn": (29, 5, 82.1, 67.3),
    "Furman": (24, 10, 73.5, 70.2),
    # West
    "Arizona": (32, 2, 83.2, 64.8),
    "Long Island": (20, 13, 70.5, 72.1),
    "Villanova": (21, 12, 74.8, 71.5),
    "Utah State": (22, 11, 75.2, 70.8),
    "Wisconsin": (24, 10, 76.1, 68.2),
    "High Point": (23, 9, 77.5, 73.1),
    "Arkansas": (26, 8, 80.2, 69.5),
    "Hawaii": (22, 11, 73.8, 71.2),
    "BYU": (24, 9, 77.9, 69.8),
    "Texas": (20, 13, 74.5, 71.0),
    "Gonzaga": (30, 3, 84.8, 68.1),
    "Kennesaw State": (22, 11, 72.8, 71.5),
    "Miami FL": (22, 11, 76.2, 72.5),
    "Missouri": (21, 12, 75.8, 73.2),
    "Purdue": (27, 8, 80.5, 67.8),
    "Queens": (25, 8, 73.2, 69.5),
    # South
    "Florida": (26, 7, 82.5, 66.8),
    "Prairie View A&M": (20, 14, 69.5, 72.5),
    "Clemson": (22, 11, 75.5, 71.2),
    "Iowa": (22, 11, 78.2, 73.5),
    "Vanderbilt": (23, 10, 77.1, 70.8),
    "McNeese": (24, 8, 76.8, 71.2),
    "Nebraska": (26, 6, 78.5, 67.5),
    "Troy": (23, 10, 74.2, 71.8),
    "North Carolina": (23, 10, 79.5, 72.1),
    "VCU": (22, 11, 74.8, 70.5),
    "Illinois": (24, 8, 81.2, 69.2),
    "Penn": (22, 8, 73.1, 68.5),
    "Saint Mary's": (24, 8, 75.5, 66.8),
    "Texas A&M": (22, 11, 76.2, 72.8),
    "Houston": (28, 6, 79.8, 62.5),
    "Idaho": (23, 10, 72.5, 70.8),
    # Midwest
    "Michigan": (31, 3, 82.8, 65.5),
    "Howard": (20, 14, 71.2, 73.5),
    "Georgia": (21, 12, 76.8, 72.5),
    "Saint Louis": (22, 11, 74.5, 70.2),
    "Texas Tech": (23, 10, 76.2, 68.5),
    "Akron": (25, 8, 75.8, 70.1),
    "Alabama": (22, 11, 91.7, 75.2),
    "Hofstra": (22, 11, 74.1, 71.8),
    "Tennessee": (23, 10, 73.5, 65.8),
    "SMU": (20, 13, 75.2, 72.8),
    "Virginia": (29, 5, 72.8, 58.5),
    "Wright State": (21, 12, 73.2, 72.5),
    "Kentucky": (22, 11, 78.5, 72.1),
    "Santa Clara": (23, 10, 76.8, 71.5),
    "Iowa State": (27, 7, 79.2, 65.8),
    "Tennessee State": (21, 12, 72.1, 71.5),
}
