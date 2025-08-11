def get_match_input(match_num, label):
    while True:
        try:
            raw = input(f"{label} Match {match_num} (format: h 2:1 or a 0:3): ").lower().strip()
            parts = raw.split()
            if len(parts) != 2:
                print("  ❌ Use format: h 2:1 or a 0:1")
                continue
            loc, result = parts
            if loc not in ['h', 'a']:
                print("  ❌ Location must be 'h' (home) or 'a' (away).")
                continue
            gf, ga = map(int, result.split(":"))
            return loc, gf, ga
        except:
            print("  ❌ Invalid input. Try again.")

def collect_matches(label):
    print(f"\n--- Enter 5 matches for {label} ---")
    home_scored, home_conceded = [], []
    away_scored, away_conceded = [], []

    for i in range(1, 6):
        loc, gf, ga = get_match_input(i, label)
        if loc == 'h':
            home_scored.append(gf)
            home_conceded.append(ga)
        elif loc == 'a':
            away_scored.append(gf)
            away_conceded.append(ga)

    return {
        'home_scored': home_scored,
        'home_conceded': home_conceded,
        'away_scored': away_scored,
        'away_conceded': away_conceded
    }

def average(lst):
    return sum(lst) / len(lst) if lst else 0

def predict_over_under(team_a_data, team_b_data):
    # Team A is home
    a_attack = average(team_a_data['home_scored'])
    a_defense = average(team_a_data['home_conceded'])

    # Team B is away
    b_attack = average(team_b_data['away_scored'])
    b_defense = average(team_b_data['away_conceded'])

    expected_goals = (a_attack + b_defense) / 2 + (b_attack + a_defense) / 2

    print("\n📊 Prediction Summary:")
    print(f"Expected Total Goals: {expected_goals:.2f}")
    print("✅ Prediction:", "OVER 2.5 Goals\n" if expected_goals > 2.5 else "UNDER 2.5 Goals\n")

def main():
    print("=== 🎯 Over/Under 2.5 Goals Predictor ===")

    while True:
        print("\nEnter results for upcoming match:")
        print("Team A = Home team")
        print("Team B = Away team")

        team_a_data = collect_matches("Team A")
        team_b_data = collect_matches("Team B")

        predict_over_under(team_a_data, team_b_data)

        again = input("Do you want to predict another match? (y/n): ").strip().lower()
        if again != 'y':
            break

if __name__ == "__main__":
    main()
