# 🛡️ AI-Powered Cyber Criminal Tracker

An AI-based web application that detects cyber fraud, phishing links, and suspicious activities in real-time. It helps users identify whether a phone number, UPI ID, or link is SAFE or a potential SCAM.

## 🚀 Features

- **AI Risk Score (0-100):** Predicts fraud probability using Machine Learning
- **Link Verdict:** Detects Phishing, Fake Offers & Suspicious URLs
- **Impossible Travel Detection:** Flags if a user logs in from 2 far locations in short time
- **Phone / UPI Analysis:** Checks fraud reports, UPI fraud history & location changes
- **Live Dashboard:** Beautiful, easy-to-use interface for instant checking

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **AI / ML:** Scikit-learn, Random Forest Classifier
- **Frontend:** HTML, CSS, JavaScript
- **Model File:** `risk_model.pkl`

## 📊 How It Works

1. User enters Phone Number, Fraud Reports, UPI Frauds, Location Changes & Suspicious Link
2. AI Model analyzes all inputs
3. System shows Risk Level: LOW / MEDIUM / HIGH
4. Also shows Link Verdict: SAFE / SUSPICIOUS / FAKE

## ▶️ How to Run

```bash
pip install flask scikit-learn
python train_ai.py
python app.py
