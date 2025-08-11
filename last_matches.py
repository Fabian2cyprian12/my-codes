import requests

# Replace with your actual API key
API_KEY = "aaef17b4fd11cef2981b576d1d3bb228"

headers = {
    "x-apisports-key": API_KEY
}

# Step 1: Check if API key is valid
def validate_api_key():
    url = "https://v3.football.api-sports.io/status"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        print("✅ API key is valid.\n")
        return True
    else:
        print("❌ Invalid API key.")
        return False

# Step 2: Get team ID from team name
def get_team_id(team_name):
    url = f"https://v3.football.api-sports.io/teams?search={team_name}"
    response = requests.get(url, headers=headers)
    data = response.json()
    teams = data['response']

    if teams:
        print("Matching teams found:")
        for i, team in enumerate(teams):
            print(f"{i+1}. {team['team']['name']} (ID: {team['team']['id']}) - Country: {team['team']['country']}")
        selected = int(input("Enter the number of the team you want to select: ")) - 1
        return teams[selected]['team']['id']
    else:
        print("❌ No team found.")
        return None

# Step 3: Get last 5 matches for the team
def get_last_matches(team_id):
    url = f"https://v3.football.api-sports.io/fixtures?team={team_id}&last=5"
    response = requests.get(url, headers=headers)
    matches = response.json()['response']

    print("\n📊 Last 5 Matches:")
    for match in matches:
        home_team = match['teams']['home']['name']
        away_team = match['teams']['away']['name']
        home_goals = match['goals']['home']
        away_goals = match['goals']['away']
        date = match['fixture']['date'][:10]
        print(f"{date}: {home_team} {home_goals} - {away_goals} {away_team}")

# Step 4: Run everything
if validate_api_key():
    team_name = input("Enter the team name: ")
    team_id = get_team_id(team_name)
    if team_id:
        get_last_matches(team_id)
