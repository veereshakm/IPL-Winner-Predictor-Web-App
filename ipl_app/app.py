from flask import Flask, render_template, request, jsonify
import pickle, json, numpy as np
import pandas as pd

app = Flask(__name__)

with open('model (2).pkl', 'rb') as f:
    artifacts = pickle.load(f)

model = artifacts['model']
le_team = artifacts['le_team']
le_city = artifacts['le_city']
le_td = artifacts['le_td']
win_rate_dict = artifacts['win_rate_dict']
team_city_map = artifacts['team_city_map']

with open('data.json') as f:
    data = json.load(f)

@app.route('/')
def index():
    return render_template('index.html', teams=data['teams'], cities=data['cities'])

@app.route('/predict', methods=['POST'])
def predict():
    body = request.json
    team1 = body['team1']
    team2 = body['team2']
    city = body['city']
    toss_winner = body['toss_winner']
    toss_decision = body['toss_decision']

    if team1 == team2:
        return jsonify({'error': 'Teams must be different'}), 400

    try:
        city_enc = le_city.transform([city])[0]
    except:
        city_enc = 0

    team1_enc = le_team.transform([team1])[0]
    team2_enc = le_team.transform([team2])[0]
    toss_winner_enc = le_team.transform([toss_winner])[0]
    toss_decision_enc = le_td.transform([toss_decision])[0]
    home1 = int(team_city_map.get(team1,'') == city)
    home2 = int(team_city_map.get(team2,'') == city)
    wr1 = win_rate_dict.get(team1, 0.45)
    wr2 = win_rate_dict.get(team2, 0.45)

    X = np.array([[city_enc, team1_enc, team2_enc, toss_winner_enc, toss_decision_enc, home1, home2, wr1, wr2]])
    probs = model.predict_proba(X)[0]

    # Get indices for team1 and team2
    try:
        t1_idx = list(le_team.classes_).index(team1)
        t2_idx = list(le_team.classes_).index(team2)
        t1_prob = float(probs[t1_idx])
        t2_prob = float(probs[t2_idx])
        total = t1_prob + t2_prob
        if total > 0:
            t1_prob = t1_prob / total
            t2_prob = t2_prob / total
        else:
            t1_prob = t2_prob = 0.5
    except:
        t1_prob = t2_prob = 0.5

    predicted_winner = team1 if t1_prob >= t2_prob else team2
    confidence = max(t1_prob, t2_prob) * 100

    return jsonify({
        'winner': predicted_winner,
        'confidence': round(confidence, 1),
        'team1_prob': round(t1_prob * 100, 1),
        'team2_prob': round(t2_prob * 100, 1),
        'team1_win_rate': round(wr1 * 100, 1),
        'team2_win_rate': round(wr2 * 100, 1),
        'home_advantage': team1 if home1 else (team2 if home2 else None),
    })

@app.route('/stats')
def stats():
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=8080)
