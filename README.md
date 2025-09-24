# 🌤️ Premium Weather Predictor (India Edition)

[![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Made with Flask](https://img.shields.io/badge/Made%20with-Flask-blue)](https://flask.palletsprojects.com/)
[![Weather API](https://img.shields.io/badge/API-OpenWeatherMap-orange)](https://openweathermap.org/api)

A sleek and responsive **Flask web app** that displays **current weather** and **5‑day forecast** (daily averages) for **cities and states in India**.  
Built with **OpenWeatherMap API**, **Chart.js**, and a premium **glassmorphism UI**.

---

## 🚀 Features

- 🔍 Search only **Indian cities or states**
- 🌡️ View **current weather** with temperature, humidity, wind speed, condition + weather icon
- 📅 Get a **5‑day forecast** (daily average temperature + icon)
- 📈 Visualize forecast with an **interactive line chart**
- 🎨 Premium glassmorphism + gradient UI (fully responsive)
- 🛡️ Error handling for invalid input or missing data

---

## 🖼️ Demo / Screenshots

| Current Weather | 5‑Day Forecast |
|------------------|----------------|
| ![Current Weather Screenshot](docs/images/current_weather.png) | ![Forecast Screenshot](docs/images/forecast.png) |

> Add screenshots under `docs/images/` in your repo and update the paths.

---

## 📂 Project Structure

```
Weather-Predictor/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── (assets, e.g. images)
└── README.md
```

---

## 🛠️ Setup & Run Locally

1. **Clone repository**
   ```bash
   git clone https://github.com/aryamehta0302/Weather-Predictor.git
   cd Weather-Predictor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get an OpenWeatherMap API key**
   - Sign up at [OpenWeatherMap](https://openweathermap.org/api)
   - Copy your API key

4. **Set your API key in `app.py`**
   ```python
   API_KEY = "your_api_key_here"
   ```

5. **Run the app**
   ```bash
   python app.py
   ```

6. **Open in browser**
   Visit 👉 `http://127.0.0.1:5000`

---

## 🧠 How It Works

1. **Geocoding API** → Converts Indian city/state name → latitude/longitude  
2. **Current Weather API** → Fetches real‑time weather data (temp, humidity, etc.)  
3. **Forecast API** → Gets 3h interval forecast → grouped into daily averages (5 days)  
4. **UI** → Renders with Bootstrap + glassmorphism CSS + Chart.js chart  

---

## ⚠️ Limitations & Accuracy

- Data is sourced from **OpenWeatherMap** (global models + Indian weather stations).  
- Larger cities = more accurate. Smaller towns may have limited coverage.  
- Forecast beyond 3 days has **higher uncertainty**.  
- Only **Indian cities/states** are supported.  

---

## ✅ Future Enhancements

- 🌡️ Show daily **High/Low temperatures** in charts  
- 🌍 Add **geolocation auto‑detection**  
- ☀️ Display sunrise/sunset, UV index, rain probability  
- 📱 Create **PWA (installable app)**  
- 🚀 Deploy to **Heroku / Render / Vercel** for public use  

---

## 📄 License

Licensed under the **MIT License** — see [LICENSE](LICENSE).

---

## 🙏 Acknowledgements

- Weather data via [OpenWeatherMap API](https://openweathermap.org/api)  
- Chart rendering via [Chart.js](https://www.chartjs.org/)  
- UI inspired by glassmorphism + modern CSS trends  

---

⭐ If you like this project, **give it a star on GitHub**!  
