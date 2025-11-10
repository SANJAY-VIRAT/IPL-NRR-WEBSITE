from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # To allow requests from your frontend

@app.route("/")
def index():
    return render_template("index.html")

def convert_overs(over):
    overs = int(over)
    balls = int(round((float(over) - overs) * 10))
    total_balls = (overs * 6) + balls
    return total_balls / 6

def result_function(team_score_1, team_score_2, NRR):
    result = ""

    if team_score_1 > team_score_2:
        result += "TEAM 1 WINS<br>"
    elif team_score_2 > team_score_1:
        result += "TEAM 2 WINS<br>"
    else:
        result += "Match Tied<br>"

    if NRR != 0:
        result += f"Winning Team Runrate: +{abs(NRR):.2f}<br>"
        result += f"Losing Team Runrate: -{abs(NRR):.2f}"
    else:
        result += "Both Teams Runrate: 0.00"

    return result

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.json

    team_score_1 = int(data['score1'])
    wickets_lost_1 = int(data['wickets1'])
    overs_alloted_1 = int(data['allotted1'])
    overs_played_1 = convert_overs(data['played1'])

    team_score_2 = int(data['score2'])
    wickets_lost_2 = int(data['wickets2'])
    overs_alloted_2 = int(data['allotted2'])
    overs_played_2 = convert_overs(data['played2'])

    if team_score_1 == team_score_2 and overs_played_1 == overs_played_2:
        return jsonify(result="Match Tied<br>No NRR Changes")

    elif overs_played_1 == 20 and overs_played_2 == 20:
        NRR = (team_score_1 / 20) - (team_score_2 / 20)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif team_score_2 > team_score_1 and overs_played_2 < 20 and overs_played_1 == 20:
        NRR = (team_score_2 / overs_played_2) - (team_score_1 / 20)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif wickets_lost_1 == 10 and wickets_lost_2 < 10:
        NRR = (team_score_2 / overs_played_2) - (team_score_1 / 20)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif wickets_lost_2 == 10 and wickets_lost_1 < 10:
        NRR = (team_score_1 / overs_played_1) - (team_score_2 / 20)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif wickets_lost_1 == 10 and wickets_lost_2 == 10:
        NRR = (team_score_1 / 20) - (team_score_2 / 20)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif overs_alloted_1 < 20 and overs_alloted_2 < 20 and overs_alloted_1 == overs_alloted_2:
        NRR = (team_score_1 / overs_played_1) - (team_score_2 / overs_played_2)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    elif overs_alloted_1 == 20 and overs_alloted_2 < 20:
        NRR = (team_score_1 / 20) - (team_score_2 / overs_alloted_2)
        return jsonify(result=result_function(team_score_1, team_score_2, NRR))

    else:
        return jsonify(result="No Result<br>No NRR Changes")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000) 
    