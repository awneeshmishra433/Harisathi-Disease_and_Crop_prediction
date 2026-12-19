# Harisathi - Smart Farming AI 🌾

A Flask-based machine learning and deep learning web application that provides:
- **Crop Recommendation** using soil nutrients (N, P, K), pH, rainfall, and live weather data (Random Forest).
- **Fertilizer Guidance** comparing current soil nutrient levels against ideal crop requirements.
- **Plant Disease Detection** classifying leaf images across 38 crop/disease categories (PyTorch ResNet9).

## Deploy on Railway

This repository is pre-configured with `Dockerfile` and `railway.json` (CPU-only PyTorch, single Gunicorn worker, `/health` check, dynamic `$PORT`).

1. On [Railway](https://railway.com/), click **New Project → Deploy from GitHub repo** and select `Harisathi-Disease_and_Crop_prediction`.
2. Under your service's **Variables** tab, add:
   - `WEATHER_API_KEY`: Your OpenWeatherMap API key (required for live weather lookup on the Crop Recommendation page).
3. Under **Settings → Networking**, click **Generate Domain** to get your public HTTPS URL.

## Project Structure

- `app/` — Production Flask web app, templates, static assets, trained models, and `fertilizer.csv`.
- `Data-raw/` & `Data-processed/` — Datasets used for model training.
- `notebooks/` — Research and training notebooks.
- `Dockerfile`, `.dockerignore`, `railway.json` — Railway deployment configuration.

## Run Locally

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r app/requirements.txt
$env:WEATHER_API_KEY = "your_openweathermap_api_key"
python app/app.py
```

Open `http://127.0.0.1:5000`.
