import requests

API_KEY = "aaef17b4fd11cef2981b576d1d3bb228"
headers = {"x-apisports-key": API_KEY}

def validate_api_key():
    url = "https://v3.football.api-sports.io/status"
    r = requests.get(url, headers=headers)
    if r.status_code == 200:
        print("✅ API key is valid.\n")
        return True
    else:
        print("❌ Invalid API key.")
        return False

def get_team_id(team_name):
    url = f"https://v3.football.api-sports.io/teams?search={team_name}"
    r = requests.get(url, headers=headers)
    teams = r.json()['response']
    if not teams:
        print("❌ No team found.")
        return None
    print("Matching teams found:")
    for i, t in enumerate(teams):
        print(f"{i+1}. {t['team']['name']} (ID: {t['team']['id']}) - Country: {t['team']['country']}")
    selected = int(input("Enter the number of the team you want to select: ")) - 1
    return teams[selected]['team']['id']

def get_last_matches(team_id, season=None):
    base_url = "https://v3.football.api-sports.io/fixtures"
    params = {"team": team_id, "last": 10}
    if season:
        params["season"] = season

    r = requests.get(base_url, headers=headers, params=params)
    matches = r.json()['response']

    if not matches and season:
        # Retry without season filter
        print(f"⚠️ No matches found for season {season}. Retrying without season filter...")
        params.pop("season")
        r = requests.get(base_url, headers=headers, params=params)
        matches = r.json()['response']

    print(f"DEBUG: Retrieved {len(matches)} matches")

    finished_matches = [m for m in matches if m['fixture']['status']['short'] == 'FT']
    if not finished_matches:
        print("⚠️ No finished matches found to calculate prediction.")
        return

    print("\n📊 Last Completed Matches:")
    total_goals = []
    for m in finished_matches:
        ht = m['teams']['home']['name']
        at = m['teams']['away']['name']
        hg = m['goals']['home']
        ag = m['goals']['away']
        date = m['fixture']['date'][:10]
        print(f"{date}: {ht} {hg} - {ag} {at}")
        if hg is not None and ag is not None:
            total_goals.append(hg + ag)

    avg_goals = sum(total_goals) / len(total_goals)
    print(f"\n📈 Average Total Goals: {avg_goals:.2f}")
    print("🔮 Prediction:", "Over 2.5 goals" if avg_goals > 2.5 else "Under 2.5 goals")

if validate_api_key():
    team = input("Enter the team name: ")
    team_id = get_team_id(team)
    if team_id:
        season_input = input("Enter season (e.g., 2023) or leave blank: ")
        season = int(season_input) if season_input.isdigit() else None
        get_last_matches(team_id, season)
