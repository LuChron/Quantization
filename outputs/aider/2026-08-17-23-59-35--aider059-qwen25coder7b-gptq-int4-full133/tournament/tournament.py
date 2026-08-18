def tally(rows):
    # Dictionary to store team statistics
    teams = {}

    # Process each row in the input
    for row in rows:
        team1, team2, result = row.split(';')

        # Initialize team statistics if not already present
        if team1 not in teams:
            teams[team1] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}
        if team2 not in teams:
            teams[team2] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}

        # Update matches played
        teams[team1]['MP'] += 1
        teams[team2]['MP'] += 1

        # Update statistics based on the result
        if result == 'win':
            teams[team1]['W'] += 1
            teams[team1]['P'] += 3
            teams[team2]['L'] += 1
        elif result == 'loss':
            teams[team2]['W'] += 1
            teams[team2]['P'] += 3
            teams[team1]['L'] += 1
        elif result == 'draw':
            teams[team1]['D'] += 1
            teams[team1]['P'] += 1
            teams[team2]['D'] += 1
            teams[team2]['P'] += 1

    # Sort teams by points and alphabetically
    sorted_teams = sorted(teams.items(), key=lambda x: (-x[1]['P'], x[0]))

    # Generate the result list
    result = ["Team                           | MP |  W |  D |  L |  P"]
    for team, stats in sorted_teams:
        result.append(f"{team:<30} | {stats['MP']:>2} | {stats['W']:>2} | {stats['D']:>2} | {stats['L']:>2} | {stats['P']:>2}")

    return result
