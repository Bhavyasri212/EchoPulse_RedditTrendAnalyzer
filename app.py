from flask import Flask, render_template, request, jsonify
import praw
import pandas as pd
from textblob import TextBlob

app = Flask(__name__)

# -------------------------------
# Reddit API setup (create Reddit App to get credentials)
# -------------------------------
reddit = praw.Reddit(
    client_id='bAl4cfVblXHvjHfxa4imzw',
    client_secret='uJ25-25hzQTuJ7YG11U5Qu3sEMyvXQ',
    user_agent='trend_analyzer'
)

# -------------------------------
# Function to fetch posts and analyze sentiment
# -------------------------------
def fetch_reddit_trends(subreddit_name, limit=10):
    subreddit = reddit.subreddit(subreddit_name)
    posts = []

    for post in subreddit.hot(limit=limit):
        title = post.title
        link = f"https://reddit.com{post.permalink}"
        score = post.score
        timestamp = post.created_utc

        # Sentiment analysis
        analysis = TextBlob(title)
        polarity = analysis.sentiment.polarity
        if polarity > 0:
            sentiment = "Positive"
        elif polarity < 0:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        posts.append({
            "Title": title,
            "Link": link,
            "Score": score,
            "Sentiment": sentiment
        })

    return posts

# -------------------------------
# Routes
# -------------------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/scrape", methods=["GET"])
def scrape():
    subreddit = request.args.get("subreddit", "news")
    limit = int(request.args.get("limit", 10))
    data = fetch_reddit_trends(subreddit, limit)
    return jsonify(data)

# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
