import requests
from datetime import datetime
from load import load_matches

# ── Your API Key ───────────────────────────────────────────────
API_KEY = "7ac57f94-ce55-4811-99c1-ebb3261353d1"

# ── 1. EXTRACT ─────────────────────────────────────────────────
print("Step 1: Extracting data from Cricket API...")
url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"
response = requests.get(url)
data = response.json()
print(f"Fetched {len(data.get('data', []))} matches")

# ── 2. TRANSFORM ───────────────────────────────────────────────
print("\nStep 2: Transforming data...")
matches = []

for match in data.get("data", []):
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

# ── 3. LOAD ────────────────────────────────────────────────────
print("\nStep 3: Loading data into MySQL...")
load_matches(matches)

print("\n✅ Pipeline completed successfully!")