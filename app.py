from flask import Flask, render_template, request, jsonify
import json
import random
import requests
import os

app = Flask(__name__)

# Load moods data
with open("data/moods.json", "r") as f:
    moods_data = json.load(f)

GIPHY_API_KEY = "YOUR_GIPHY_API_KEY"  # Get free from https://developers.giphy.com/

def get_gif_url(query):
    url = f"https://api.giphy.com/v1/gifs/search?api_key={GIPHY_API_KEY}&q={query}&limit=1"
    response = requests.get(url).json()
    try:
        return response['data'][0]['images']['downsized']['url']
    except:
        return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_mood = request.json.get("mood", "").lower()
    
    if user_mood in moods_data:
        mood_info = moods_data[user_mood]
        activity = random.choice(mood_info["activities"])
        song_info = random.choice(mood_info["songs"])
        joke = random.choice(mood_info["jokes"])
        gif_url = get_gif_url(mood_info.get("gif_query", "stranger things"))

        response = f"🎵 Song Recommendation: {song_info['name']} ({song_info['link']})\n💡 Activity: {activity}\n😂 Fun: {joke}"
        return jsonify({"response": response, "gif": gif_url})
    else:
        return jsonify({"response": "Hmm, I don't recognize that mood… maybe something Stranger-Things-y happened? 👀", "gif": None})

if __name__ == "__main__":
    app.run(debug=True)
