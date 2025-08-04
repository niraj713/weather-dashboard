from flask import Flask, render_template_string
import requests

app = Flask(__name__)

# Your city and OpenWeatherMap API key
CITY = "Mumbai"
API_KEY = "a5faad3352003654640ab82f73f5b9fa"

HTML_TEMPLATE = """
<!doctype html>
<html>
  <head>
    <title>Live Weather Dashboard</title>
    <meta http-equiv="refresh" content="600"> <!-- auto-refresh every 10 mins -->
    <style>
      body { font-family: Arial; background: #f0f0f0; padding: 40px; }
      .weather-box { background: white; padding: 20px; border-radius: 10px; width: 300px; margin: auto; box-shadow: 0 0 10px #ccc; }
      h1 { text-align: center; }
    </style>
  </head>
  <body>
    <div class="weather-box">
      <h1>🌤️ {{ city }}</h1>
      <p><strong>Temperature:</strong> {{ temp }}°C</p>
      <p><strong>Humidity:</strong> {{ humidity }}%</p>
      <p><strong>Condition:</strong> {{ description }}</p>
      <p><em>Updated every 10 mins</em></p>
    </div>
  </body>
</html>
"""

@app.route("/")
def weather():
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].capitalize()

    return render_template_string(HTML_TEMPLATE, city=CITY, temp=temp, humidity=humidity, description=description)

if __name__ == "__main__":
    import os

port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)

