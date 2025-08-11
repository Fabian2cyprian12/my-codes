def calculate_average(goals_list):
    return sum(goals_list) / len(goals_list)

def get_goals(team_name, match_type, is_conceded=False):
    goals = []
    label = "conceded" if is_conceded else "scored"
    print(f"\nEnter {label} goals for {team_name} in last 5 {match_type} matches:")
    for i in range(5):
        while True:
            try:
                goal = float(input(f"  Match {i+1}: "))
                if goal < 0:
                    print("    Can't be negative. Try again.")
                    continue
                goals.append(goal)
                break
            except ValueError:
                print("    Invalid input. Try again.")
    return goals

def predict_over_under(team_a_home_avg, team_b_away_concede_avg, team_b_away_avg, team_a_home_concede_avg):
    expected_goals = ((team_a_home_avg + team_b_away_concede_avg) / 2) + ((team_b_away_avg + team_a_home_concede_avg) / 2)
    print(f"\nCalculated expected total goals: {expected_goals:.2f}")
    if expected_goals > 2.5:
        return "Prediction: OVER 2.5 Goals"
    else:
        return "Prediction: UNDER 2.5 Goals"

def main():
    print("=== Smart Over/Under 2.5 Goals Predictor ===")
    print("Assumption: Team A is at HOME, Team B is AWAY.")

    # Team A at home
    team_a_home_scored = get_goals("Team A", "home", is_conceded=False)
    team_a_home_conceded = get_goals("Team A", "home", is_conceded=True)

    # Team B away
    team_b_away_scored = get_goals("Team B", "away", is_conceded=False)
    team_b_away_conceded = get_goals("Team B", "away", is_conceded=True)

    # Averages
    team_a_home_avg = calculate_average(team_a_home_scored)
    team_a_home_concede_avg = calculate_average(team_a_home_conceded)
    team_b_away_avg = calculate_average(team_b_away_scored)
    team_b_away_concede_avg = calculate_average(team_b_away_conceded)

    print(f"\nAverages:")
    print(f"Team A - Home scored: {team_a_home_avg:.2f}, Home conceded: {team_a_home_concede_avg:.2f}")
    print(f"Team B - Away scored: {team_b_away_avg:.2f}, Away conceded: {team_b_away_concede_avg:.2f}")

    prediction = predict_over_under(
        team_a_home_avg,
        team_b_away_concede_avg,
        team_b_away_avg,
        team_a_home_concede_avg
    )

    print(prediction)

if __name__ == "__main__":
    main()
