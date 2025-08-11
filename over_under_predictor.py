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

# Step 3: Get last 5 matches for the team and predict Over/Under 2.5
def get_last_matches(team_id):
    url = f"https://v3.football.api-sports.io/fixtures?team={team_id}&last=5"
    response = requests.get(url, headers=headers)
    matches = response.json()['response']

    print("\n📊 Last 5 Completed Matches:")
    total_goals_list = []
    valid_matches = 0

    for match in matches:
        status = match['fixture']['status']['short']
        if status != 'FT':  # Only consider finished matches
            continue

        home_team = match['teams']['home']['name']
        away_team = match['teams']['away']['name']
        home_goals = match['goals']['home']
        away_goals = match['goals']['away']
        date = match['fixture']['date'][:10]

        if home_goals is None or away_goals is None:
            continue  # Skip if goals data missing

        total_goals = home_goals + away_goals
        total_goals_list.append(total_goals)
        valid_matches += 1

        print(f"{date}: {home_team} {home_goals} - {away_goals} {away_team}")

    if valid_matches > 0:
        avg_goals = sum(total_goals_list) / valid_matches
        print(f"\n📈 Average Total Goals: {avg_goals:.2f}")

        if avg_goals > 2.5:
            print("🔮 Prediction: Over 2.5 goals")
        else:
            print("🔮 Prediction: Under 2.5 goals")
    else:
        print("⚠️ No finished matches found to calculate prediction.")

# Step 4: Run the program
if validate_api_key():
    team_name = input("Enter the team name: ")
    team_id = get_team_id(team_name)
    if team_id:
        get_last_matches(team_id)
