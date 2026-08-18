def tally(rows):
    # Dictionary to store team statistics
    stats = {}

    # Process each row in the input
    for row in rows:
        team1, team2, result = row.split(';')

        # Initialize team statistics if not already present
        if team1 not in stats:
            stats[team1] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}
        if team2 not in stats:
            stats[team2] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}

        # Update match played count
        stats[team1]['MP'] += 1
        stats[team2]['MP'] += 1

        # Update statistics based on the result
        if result == 'win':
            stats[team1]['W'] += 1
            stats[team1]['P'] += 3
            stats[team2]['L'] += 1
        elif result == 'loss':
            stats[team2]['W'] += 1
            stats[team2]['P'] += 3
            stats[team1]['L'] += 1
        elif result == 'draw':
            stats[team1]['D'] += 1
            stats[team1]['P'] += 1
            stats[team2]['D'] += 1
            stats[team2]['P'] += 1

    # Sort the teams by points and alphabetically
    sorted_stats = sorted(stats.items(), key=lambda x: (-x[1]['P'], x[0]))

    # Generate the final table
    table = ["Team                           | MP |  W |  D |  L |  P"]
    for team, data in sorted_stats:
        table.append(f"{team:<30} | {data['MP']:>2} | {data['W']:>2} | {data['D']:>2} | {data['L']:>2} | {data['P']:>2}")

    return '\n'.join(table)
