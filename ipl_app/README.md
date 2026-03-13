# IPL Winner Predictor

## Setup & Run

```bash
pip install flask scikit-learn pandas numpy
cd ipl_app
python app.py
```

Then open: http://localhost:8080

## Project Structure
```
ipl_app/
├── app.py              # Flask backend + ML prediction endpoint
├── model.pkl           # Trained RandomForest model
├── data.json           # Team/city data for frontend
├── matches.csv         # IPL match data 2008–2024
└── templates/
    └── index.html      # Full frontend (HTML/CSS/JS)
```

## Model Details
- Algorithm: Random Forest Classifier (300 trees)
- Features: City, Teams, Toss Winner, Toss Decision, Home Advantage, Historical Win Rates
- Training: 80/20 split on 1,095 matches (IPL 2008–2024)
- Test Accuracy: ~56%

## API
POST /predict
Body: { team1, team2, city, toss_winner, toss_decision }
Response: { winner, confidence, team1_prob, team2_prob, ... }
