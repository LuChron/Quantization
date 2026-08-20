def tally(rows):
    # Dictionary to store team statistics
    standings = {}

    # Process each row in the input
    for row in rows:
        team1, team2, result = row.split(';')

        # Initialize team statistics if not already present
        if team1 not in standings:
            standings[team1] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}
        if team2 not in standings:
            standings[team2] = {'MP': 0, 'W': 0, 'D': 0, 'L': 0, 'P': 0}

        # Update match count
        standings[team1]['MP'] += 1
        standings[team2]['MP'] += 1

        # Update statistics based on the result
        if result == 'win':
            standings[team1]['W'] += 1
            standings[team1]['P'] += 3
            standings[team2]['L'] += 1
        elif result == 'loss':
            standings[team2]['W'] += 1
            standings[team2]['P'] += 3
            standings[team1]['L'] += 1
        elif result == 'draw':
            standings[team1]['D'] += 1
            standings[team1]['P'] += 1
            standings[team2]['D'] += 1
            standings[team2]['P'] += 1

    # Sort the standings by points (descending) and then alphabetically
    sorted_standings = sorted(standings.items(), key=lambda x: (-x[1]['P'], x[0]))

    # Generate the final table
    result = ["Team                           | MP |  W |  D |  L |  P"]
    for team, stats in sorted_standings:
        result.append(f"{team:<30} | {stats['MP']:>2} | {stats['W']:>2} | {stats['D']:>2} | {stats['L']:>2} | {stats['P']:>2}")

    return '\n'.join(result)
