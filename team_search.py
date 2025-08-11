import requests

# STEP 1: Add your API key here
API_KEY = "your_api_key_here"  # <-- Replace with your real API key

# STEP 2: Set the headers using your API key
headers = {
    "x-apisports-key": API_KEY
}

# STEP 3: Function to validate API key
def validate_api_key():
    test_url = "https://v3.football.api-sports.io/status"
    response = requests.get(test_url, headers=headers)
    if response.status_code == 200:
        print("✅ API key is valid.\n")
        return True
    else:
        print("❌ Invalid API key. Please check and try again.")
        return False

# STEP 4: Function to search for a team by name
def get_team_id(team_name):
    url = f"https://v3.football.api-sports.io/teams?search={team_name}"
    response = requests.get(url, headers=headers)
    data = response.json()
    teams = data['response']

    if teams:
        print("\nMatching teams found:")
        for i, team in enumerate(teams):
            print(f"{i+1}. {team['team']['name']} (ID: {team['team']['id']}) - Country: {team['team']['country']}")
        selected = int(input("Enter the number of the team you want to select: ")) - 1
        return teams[selected]['team']['id']
    else:
        print("❌ No teams found with that name.")
        return None

# STEP 5: Run the code
if validate_api_key():
    team_name = input("Enter the team name: ")
    team_id = get_team_id(team_name)

    if team_id:
        print(f"\n✅ Selected team ID: {team_id}")
    else:
        print("⚠️ Cannot continue without valid team.")
