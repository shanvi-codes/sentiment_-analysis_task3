from flask import Flask, render_template, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

def analyze_sentiment(text):
    """Analyze sentiment of given text using TextBlob."""
    blob = TextBlob(text)
    
    polarity = round(blob.sentiment.polarity, 3)       # Range: -1.0 to 1.0
    subjectivity = round(blob.sentiment.subjectivity, 3)  # Range: 0.0 to 1.0

    # Classify sentiment based on polarity
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "polarity": polarity,
        "subjectivity": subjectivity
    }

@app.route("/")
def home():
    """Render the main page."""
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    """API endpoint to analyze sentiment."""
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "Please enter some text to analyze."}), 400

    result = analyze_sentiment(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
