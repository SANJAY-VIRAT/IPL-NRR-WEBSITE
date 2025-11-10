# Function to display match result and Net Run Rate (NRR)
def result_function(team_score_1, team_score_2, NRR):
    if team_score_1 > team_score_2:
        print("Team 1 Wins")
    elif team_score_2 > team_score_1:
        print("Team 2 Wins")
    else:
        print("Match Tied")

    if NRR != 0:
        print(f"Winning Team Runrate: +{abs(NRR):.2f}")
        print(f"Losing Team Runrate: -{abs(NRR):.2f}")
    else:
        print("Both Teams Runrate: 0.00")

# Convert overs like 19.5 to decimal (e.g., 19.5 -> 19.83)
def convert_overs(over):
    overs = int(over)
    balls = int(round((over - overs) * 10))
    total_balls = (overs * 6) + balls
    return total_balls / 6

# Input for Team 1
team_score_1 = int(input("Enter Total Score of Team 1: "))
wickets_lost_1 = int(input("Enter Wickets Lost by Team 1: "))
overs_alloted_1 = int(input("Enter Overs Alloted For Team 1: "))
overs_played_1 = convert_overs(float(input("Enter Overs Played by Team 1: ")))

# Input for Team 2
team_score_2 = int(input("Enter Total Score of Team 2: "))
wickets_lost_2 = int(input("Enter Wickets Lost by Team 2: "))
overs_alloted_2 = int(input("Enter Overs Alloted For Team 2: "))
overs_played_2 = convert_overs(float(input("Enter Overs Played by Team 2: ")))

# Case 1: Match tied and both played same overs
if team_score_1 == team_score_2 and overs_played_1 == overs_played_2:
    print("Match Tied\nNo NRR Changes")

# Case 2: Full 20 overs played by both teams
elif overs_played_1 == 20 and overs_played_2 == 20:
    NRR = (team_score_1 / 20) - (team_score_2 / 20)
    result_function(team_score_1, team_score_2, NRR)

# Case 3: Chasing team (Team 2) wins before completing 20 overs
elif team_score_2 > team_score_1 and overs_played_2 < 20 and overs_played_1 == 20:
    NRR = (team_score_2 / overs_played_2) - (team_score_1 / 20)
    result_function(team_score_1, team_score_2, NRR)

# Case 4: Team 1 gets all out
elif wickets_lost_1 == 10 and wickets_lost_2 < 10:
    NRR = (team_score_2 / overs_played_2) - (team_score_1 / 20)
    result_function(team_score_1, team_score_2, NRR)

# Case 5: Team 2 gets all out
elif wickets_lost_2 == 10 and wickets_lost_1 < 10:
    NRR = (team_score_1 / overs_played_1) - (team_score_2 / 20)
    result_function(team_score_1, team_score_2, NRR)

# Case 6: Both teams get all out
elif wickets_lost_1 == 10 and wickets_lost_2 == 10:
    NRR = (team_score_1 / 20) - (team_score_2 / 20)
    result_function(team_score_1, team_score_2, NRR)

# Case 7: Rain affects both innings equally (same overs allotted < 20)
elif overs_alloted_1 < 20 and overs_alloted_2 < 20 and overs_alloted_1 == overs_alloted_2:
    NRR = (team_score_1 / overs_played_1) - (team_score_2 / overs_played_2)
    result_function(team_score_1, team_score_2, NRR)

# Case 8: Rain after first innings – Team 2 gets fewer overs
elif overs_alloted_1 == 20 and overs_alloted_2 < 20:
    NRR = (team_score_1 / 20) - (team_score_2 / overs_alloted_2)
    result_function(team_score_1, team_score_2, NRR)

# Case 9: Abandoned, no result, super over not conducted
else:
    print("No Result\nNo NRR Changes")
    