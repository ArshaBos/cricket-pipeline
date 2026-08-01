import requests
import json

API_KEY = "7ac57f94-ce55-4811-99c1-ebb3261353d1"

url = f"https://api.cricapi.com/v1/currentMatches?apikey={API_KEY}&offset=0"

response = requests.get(url)
data = response.json()

print("Status:", data.get("status"))
print("Total matches found:", len(data.get("data", [])))
print()
print("Raw data:")
print(json.dumps(data, indent=2))