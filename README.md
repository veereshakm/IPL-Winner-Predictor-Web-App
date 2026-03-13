# 🏏 IPL Winner Predictor

A machine learning-based web application that predicts the winner of an IPL cricket match before it begins, using 17 seasons of historical match data (2008–2024).

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat&logo=python)
![Flask](https://img.shields.io/badge/Flask-2.x-black?style=flat&logo=flask)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange?style=flat&logo=scikit-learn)
![IPL](https://img.shields.io/badge/IPL-2008--2024-blue?style=flat)

---

## 📌 Project Overview

The IPL Winner Predictor takes pre-match inputs — two competing teams, match venue, toss winner and toss decision — and returns a predicted winner along with win probabilities for both teams. It is deployed as a Flask web application with a fully interactive browser-based frontend.

---

## ✨ Features

- 🏆 Real-time match winner prediction based on pre-match data
- 📊 Win probability shown as percentage for both teams
- 📈 Historical win rate insights per team
- 🏟️ Home advantage detection based on team home city vs match venue
- 🥇 All-time IPL leaderboard showing wins per team
- 🪙 Toss decision statistics (field first vs bat first win rates)
- 🎨 Responsive, animated web interface

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Data Processing | Pandas, NumPy | Cleaning, feature engineering |
| Machine Learning | Scikit-learn | Model training, encoding, prediction |
| Model Serialization | Pickle | Save/load model and encoders |
| Backend | Flask (Python) | REST API, routing, server |
| Frontend | HTML, CSS, JavaScript | Interactive UI, API calls |

---

## 📁 File Structure
```
ipl_app/
├── app.py                  # Flask backend with prediction logic
├── model.pkl               # Trained Random Forest + LabelEncoders
├── data.json               # Team/city data for frontend
├── matches.csv             # IPL dataset (2008–2024, 1095 rows)
├── README.md               # Project documentation
└── templates/
    └── index.html          # Full frontend (HTML + CSS + JS)
```

---

## 📊 Dataset

| Attribute | Details |
|-----------|---------|
| Source | IPL match records 2008–2024 |
| Total Matches | 1,095 matches across 17 seasons |
| Teams | 19 teams (including discontinued franchises) |
| Key Columns | team1, team2, city, toss_winner, toss_decision, winner |
| Target Variable | winner (name of the winning team) |

---

## ⚙️ Feature Engineering

| Feature | Description |
|---------|-------------|
| `city_enc` | Label-encoded match city/venue |
| `team1_enc` | Label-encoded Team 1 name |
| `team2_enc` | Label-encoded Team 2 name |
| `toss_winner_enc` | Label-encoded toss winning team |
| `toss_decision_enc` | Encoded toss decision: bat (0) or field (1) |
| `home_advantage_team1` | 1 if Team 1 plays in their home city, else 0 |
| `home_advantage_team2` | 1 if Team 2 plays in their home city, else 0 |
| `team1_win_rate` | Historical win rate of Team 1 across all matches |
| `team2_win_rate` | Historical win rate of Team 2 across all matches |

---

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Classifier

| Parameter | Value |
|-----------|-------|
| n_estimators | 300 trees |
| max_depth | 12 |
| min_samples_leaf | 2 |
| Train/Test Split | 80% / 20% |

**Model Performance:**

| Metric | Score |
|--------|-------|
| Training Accuracy | 79.6% |
| Test Accuracy | 55.96% |
| Number of Classes | 19 teams |
| Random Baseline | ~5.3% |

> 56% test accuracy is ~10x better than random guessing across 19 teams. Cricket's inherent randomness (pitch, weather, player form) limits accuracy from pre-match data alone.

---

## 🌐 API Endpoints

| Method | Endpoint | Input | Response |
|--------|----------|-------|----------|
| GET | `/` | None | Renders the prediction UI |
| POST | `/predict` | team1, team2, city, toss_winner, toss_decision | winner, confidence, probabilities |
| GET | `/stats` | None | Teams, win rates, leaderboard data |

**Example POST request:**
```json
{
  "team1": "Mumbai Indians",
  "team2": "Chennai Super Kings",
  "city": "Mumbai",
  "toss_winner": "Mumbai Indians",
  "toss_decision": "field"
}
```

**Example response:**
```json
{
  "winner": "Mumbai Indians",
  "confidence": 68.9,
  "team1_prob": 68.9,
  "team2_prob": 31.1,
  "team1_win_rate": 55.2,
  "team2_win_rate": 58.2,
  "home_advantage": "Mumbai Indians"
}
```

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8+
- pip

### Steps
```bash
# 1. Clone the repository
git clone https://github.com/your-username/ipl-winner-predictor.git
cd ipl-winner-predictor/ipl_app

# 2. Install dependencies
pip install flask scikit-learn pandas numpy

# 3. Run the app
python app.py

# 4. Open in browser
http://127.0.0.1:8080
```

---

## 🔄 How It Works

1. **User Input** — Select Team 1, Team 2, City, Toss Winner and Toss Decision
2. **API Call** — JavaScript sends a POST request to `/predict` with inputs as JSON
3. **Encoding** — Flask encodes inputs using saved LabelEncoders from `model.pkl`
4. **Prediction** — Random Forest runs `predict_proba` across all 19 team classes
5. **Normalization** — Probabilities for the two selected teams are extracted and normalized to 100%
6. **Response** — JSON with winner, confidence and insights is returned
7. **Rendering** — Frontend animates probability bars and displays the result

---

## 📈 Key IPL Insights from Data

- Teams winning the toss win the match ~**50.8%** of the time
- Teams choosing to **field first** win **53.6%** of the time
- Teams choosing to **bat first** win only **45.3%** of the time
- **Mumbai Indians** are the most successful team with **144 wins**
- **Chennai Super Kings** follow with **138 wins**
- **Gujarat Titans** have the highest win rate at **62.2%**

---

## 🔮 Future Improvements

- Add player-level features (current form, key player availability)
- Incorporate pitch report and weather data
- Use rolling win rates instead of all-time win rates
- Upgrade to XGBoost or LightGBM
- Add prediction history stored in a database
- Deploy publicly using Render or Railway

---

## 📋 Project Summary

| Detail | Information |
|--------|-------------|
| Project Type | Machine Learning + Web Application |
| Domain | Sports Analytics / Cricket |
| Dataset | 1,095 matches, 17 IPL seasons (2008–2024) |
| Algorithm | Random Forest Classifier (300 trees) |
| Test Accuracy | 55.96% (10x better than random) |
| Backend | Python, Flask |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Local URL | http://127.0.0.1:8080 |
