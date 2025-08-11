import pandas as pd

def load_team_data(team_name, df):
    team_matches = df[df['Team'] == team_name]

    home_matches = team_matches[team_matches['Location'] == 'h']
    away_matches = team_matches[team_matches['Location'] == 'a']

    return {
        'home_scored': home_matches['GF'].tolist(),
        'home_conceded': home_matches['GA'].tolist(),
        'away_scored': away_matches['GF'].tolist(),
        'away_conceded': away_matches['GA'].tolist()
    }

def average(lst):
    return sum(lst) / len(lst) if lst else 0

def predict_over_under(team_a_data, team_b_data):
    a_attack = average(team_a_data['home_scored'])
    a_defense = average(team_a_data['home_conceded'])
    b_attack = average(team_b_data['away_scored'])
    b_defense = average(team_b_data['away_conceded'])

    expected_goals = (a_attack + b_defense) / 2 + (b_attack + a_defense) / 2

    print("\n📊 Prediction Summary:")
    print(f"Expected Total Goals: {expected_goals:.2f}")
    print("✅ Prediction:", "OVER 2.5 Goals\n" if expected_goals > 2.5 else "UNDER 2.5 Goals\n")

def main():
    print("=== 🎯 Over/Under 2.5 Goals Predictor ===")
    file_path = input("Enter CSV file name (e.g. team_data.csv): ").strip()

    try:
        df = pd.read_csv(file_path)
        teams = sorted(df['Team'].unique().tolist())

        while True:
            print("\nAvailable teams:")
            for i, team in enumerate(teams, start=1):
                print(f"{i}. {team}")

            try:
                team_a_idx = int(input("Select Team A (Home) by number: ")) - 1
                team_b_idx = int(input("Select Team B (Away) by number: ")) - 1
                team_a = teams[team_a_idx]
                team_b = teams[team_b_idx]
            except (ValueError, IndexError):
                print("❌ Invalid selection. Try again.")
                continue

            team_a_data = load_team_data(team_a, df)
            team_b_data = load_team_data(team_b, df)

            predict_over_under(team_a_data, team_b_data)

            again = input("Predict another match? (y/n): ").strip().lower()
            if again != 'y':
                break

    except FileNotFoundError:
        print("❌ File not found. Please check the filename and try again.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
