# 🧠 SentiSense — Sentiment Analysis Web App

A Flask web application that performs **sentiment analysis** on user-entered text using **TextBlob**. It classifies text as **Positive**, **Negative**, or **Neutral**, and displays **polarity** and **subjectivity** scores.

---

## 📸 Features

- 🔍 Classifies text sentiment: Positive / Negative / Neutral
- 📊 Displays **Polarity Score** (−1.0 to +1.0)
- 📊 Displays **Subjectivity Score** (0.0 to 1.0)
- 💡 Human-readable interpretation of the scores
- ⚡ Real-time analysis with a clean, modern UI
- 🎯 Example texts to try instantly

---

## 🛠️ Tech Stack

| Layer    | Technology     |
|----------|----------------|
| Backend  | Python + Flask |
| NLP      | TextBlob       |
| Frontend | HTML, CSS, JS  |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/sentiment-analysis-app.git
cd sentiment-analysis-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:
- **Windows:** `venv\Scripts\activate`
- **Mac/Linux:** `source venv/bin/activate`

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download TextBlob corpora (one-time setup)

```bash
python -m textblob.download_corpora
```

### 5. Run the app

```bash
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
sentiment-analysis-app/
│
├── app.py               ← Flask backend (routes + TextBlob logic)
├── requirements.txt     ← Python dependencies
├── .gitignore           ← Files to exclude from Git
├── README.md            ← This file
│
└── templates/
    └── index.html       ← Frontend (HTML + CSS + JS)
```

---

## 📖 How It Works

1. User enters text in the input box
2. Frontend sends a `POST` request to `/analyze` with the text
3. Flask passes the text to **TextBlob** for analysis
4. TextBlob returns `polarity` and `subjectivity` scores
5. The app classifies sentiment and returns JSON to the frontend
6. Results are displayed with scores, bars, and an explanation

### Score Guide

| Score | Meaning |
|-------|---------|
| Polarity > 0.1 | Positive |
| Polarity < −0.1 | Negative |
| Polarity between −0.1 and 0.1 | Neutral |
| Subjectivity near 0 | Objective (factual) |
| Subjectivity near 1 | Subjective (opinion) |

---

## 👨‍💻 Author

Made with ❤️ as an internship project.
