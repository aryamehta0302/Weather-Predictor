from flask import Flask, render_template, request
import requests
import statistics
from datetime import datetime

app = Flask(__name__)

API_KEY = ""  # 🔑 Replace with your OpenWeatherMap API key
WEATHER_URL = "http://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "http://api.openweathermap.org/data/2.5/forecast"
GEO_URL = "http://api.openweathermap.org/geo/1.0/direct"


def get_coordinates(city):
    """Get lat/lon for an Indian city"""
    if city.lower().strip() == "india":
        city = "New Delhi"

    geo_url = f"{GEO_URL}?q={city},IN&limit=1&appid={API_KEY}"
    geo_response = requests.get(geo_url).json()

    if not geo_response:
        return None, None

    return geo_response[0]["lat"], geo_response[0]["lon"]


def get_current_weather(lat, lon):
    """Get current weather for coordinates"""
    url = f"{WEATHER_URL}?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    weather_response = requests.get(url).json()

    if weather_response.get("cod") != 200:
        return None

    return {
        "city": weather_response["name"],
        "country": weather_response["sys"]["country"],
        "temperature": round(weather_response["main"]["temp"], 1),
        "humidity": weather_response["main"]["humidity"],
        "wind_speed": weather_response["wind"]["speed"],
        "condition": weather_response["weather"][0]["description"].title(),
        "icon": weather_response["weather"][0]["icon"],
    }


def get_forecast(lat, lon):
    """Get 5-day forecast with daily average temps"""
    url = f"{FORECAST_URL}?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    forecast_response = requests.get(url).json()

    if forecast_response.get("cod") != "200":
        return []

    daily = {}

    for entry in forecast_response["list"]:
        date = entry["dt_txt"].split(" ")[0]
        temp = entry["main"]["temp"]
        icon = entry["weather"][0]["icon"]

        if date not in daily:
            daily[date] = {"temps": [], "icons": []}

        daily[date]["temps"].append(temp)
        daily[date]["icons"].append(icon)

    forecast_data = []
    for date, data in daily.items():
        avg_temp = round(statistics.mean(data["temps"]), 1)
        icon = max(set(data["icons"]), key=data["icons"].count)  # most common icon
        forecast_data.append({
            "date": datetime.strptime(date, "%Y-%m-%d").strftime("%a, %d %b"),
            "temp": avg_temp,
            "icon": icon
        })

    return forecast_data[:5]  # only next 5 days


@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    forecast_data = []
    error_message = None

    if request.method == "POST":
        city = request.form["city"].strip()
        lat, lon = get_coordinates(city)

        if not lat or not lon:
            error_message = "City/State not found in India. Please try again."
        else:
            weather_data = get_current_weather(lat, lon)
            forecast_data = get_forecast(lat, lon)

            if not weather_data:
                error_message = "Weather data unavailable."

    return render_template("index.html",
                           weather=weather_data,
                           forecast=forecast_data,
                           error=error_message)


if __name__ == "__main__":
    app.run(debug=True)
