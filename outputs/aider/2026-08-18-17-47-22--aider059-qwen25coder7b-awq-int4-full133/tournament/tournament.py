def tally(rows):
    # Dictionary to store team statistics
    team_stats = {}

    # Process each row to update team statistics
    for row in rows:
        team1, team2, result = row.split(';')
        
        # Initialize team statistics if not already present
        if team1 not in team_stats:
            team_stats[team1] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}
        if team2 not in team_stats:
            team_stats[team2] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}

        # Update match played count
        team_stats[team1]['MP'] += 1
        team_stats[team2]['MP'] += 1

        # Update statistics based on the result
        if result == 'win':
            team_stats[team1]['W'] += 1
            team_stats[team1]['P'] += 3
            team_stats[team2]['L'] += 1
        elif result == 'loss':
            team_stats[team2]['W'] += 1
            team_stats[team2]['P'] += 3
            team_stats[team1]['L'] += 1
        elif result == 'draw':
            team_stats[team1]['D'] += 1
            team_stats[team1]['P'] += 1
            team_stats[team2]['D'] += 1
            team_stats[team2]['P'] += 1

    # Sort teams by points and alphabetically by team name
    sorted_teams = sorted(team_stats.items(), key=lambda x: (-x[1]['P'], x[0]))

    # Generate the final table
    result = []
    result.append("Team                           | MP |  W |  D |  L |  P")
    for team, stats in sorted_teams:
        result.append(f"{team:<30} | {stats['MP']:>2} | {stats['W']:>2} | {stats['D']:>2} | {stats['L']:>2} | {stats['P']:>2}")

    return '\n'.join(result)
