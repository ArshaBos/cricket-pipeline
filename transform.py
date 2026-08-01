import requests
import json
from datetime import datetime

# ── Your API Key ───────────────────────────────────────────────
API_KEY = "7ac57f94-ce55-4811-99c1-ebb3261353d1"

# ── Extract ────────────────────────────────────────────────────
url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"
response = requests.get(url)
data = response.json()

# ── Transform ──────────────────────────────────────────────────
matches = []

for match in data.get("data", []):
    # Get scores safely
    score = match.get("score", [])
    team1_score = f"{score[0]['r']}/{score[0]['w']} ({score[0]['o']} ov)" if len(score) > 0 else "N/A"
    team2_score = f"{score[1]['r']}/{score[1]['w']} ({score[1]['o']} ov)" if len(score) > 1 else "N/A"

    transformed = {
        "match_id": match.get("id"),
        "match_name": match.get("name"),
        "match_type": match.get("matchType"),
        "status": match.get("status"),
        "venue": match.get("venue"),
        "match_date": match.get("date"),
        "team1": match.get("teams", ["N/A", "N/A"])[0],
        "team2": match.get("teams", ["N/A", "N/A"])[1] if len(match.get("teams", [])) > 1 else "N/A",
        "team1_score": team1_score,
        "team2_score": team2_score,
        "match_started": match.get("matchStarted", False),
        "match_ended": match.get("matchEnded", False),
        "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    matches.append(transformed)

print(f"Transformed {len(matches)} matches")
print()
for m in matches[:3]:  # Show first 3
    print(f"Match: {m['match_name']}")
    print(f"Status: {m['status']}")
    print(f"Score: {m['team1_score']} vs {m['team2_score']}")
    print()