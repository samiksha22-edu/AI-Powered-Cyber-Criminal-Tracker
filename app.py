from flask import Flask, render_template, request
import pickle

app = Flask(__name__)
model = pickle.load(open('risk_model.pkl','rb'))

@app.route('/')
def home():
    return render_template('dashboard.html')

@app.route('/check', methods=['POST'])
def check():
    number = request.form['number']
    reports = int(request.form['reports'])
    upis = int(request.form['upis'])
    locs = int(request.form['locs'])
    link = request.form['link']

    pred = model.predict([[reports, upis, locs]])[0]
    prob = model.predict_proba([[reports, upis, locs]])[0].max() * 100
    risk_map = {0: "LOW", 1: "MEDIUM", 2: "HIGH"}
    risk = risk_map[pred]
    score = int(prob) if pred==2 else int(prob/2)

    fake_words = ['urgent','win','free','offer','hdfc-bank','verify-now']
    fake_score = sum(1 for w in fake_words if w in link.lower()) * 25
    link_verdict = "FAKE - Phishing" if fake_score >= 50 else "SAFE"
    anomaly = "Impossible Travel Detected!" if locs > 5 else "Normal Travel Pattern"

    return render_template('dashboard.html', number=number, risk=risk, score=score, confidence=round(prob,1), link_verdict=link_verdict, anomaly=anomaly)

if __name__ == '__main__':
    app.run(debug=True)