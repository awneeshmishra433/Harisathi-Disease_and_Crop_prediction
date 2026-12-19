# Harisathi — Smart Farming AI 🌾

<p align="center">
  <strong>An AI-powered precision agriculture web platform for Crop Recommendation, Fertilizer Guidance, and Plant Disease Detection.</strong>
</p>

<p align="center">
  <a href="https://harisathi-diseaseandcropprediction-production.up.railway.app/" target="_blank">
    <img src="https://img.shields.io/badge/Live%20Demo-Railway-16a34a?style=for-the-badge&logo=railway&logoColor=white" alt="Live Demo on Railway" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.13" />
  <img src="https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask 3.1" />
  <img src="https://img.shields.io/badge/PyTorch-CPU-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" />
  <img src="https://img.shields.io/badge/scikit--learn-1.5.2-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
</p>

<p align="center">
  <strong>🌐 Live App:</strong>
  <a href="https://harisathi-diseaseandcropprediction-production.up.railway.app/">
    https://harisathi-diseaseandcropprediction-production.up.railway.app/
  </a>
</p>

---

## 📌 Overview

**Harisathi** combines Machine Learning and Deep Learning inside a responsive, mobile-friendly Flask web application to help farmers and agriculture enthusiasts make smarter cultivation decisions:

- **🌱 Crop Recommendation:** Suggests the most suitable crop based on soil nutrients (`N`, `P`, `K`), pH level, annual rainfall, and real-time city temperature & humidity (via OpenWeatherMap).
- **🧪 Smart Fertilizer Advisor:** Compares current soil `N`, `P`, `K` values against the target crop's optimal nutrient levels and provides actionable correction guidance.
- **🔬 Plant Disease Detection:** Analyzes uploaded leaf photos using a trained **PyTorch ResNet9** model across **38 crop & disease classes** and displays causes, prevention, and treatment steps.
- **📱 Fully Responsive UI:** Fixed glassmorphic navigation bar with scroll transitions, animated mobile menu drawer, touch-friendly forms, and clean image previews on desktop and mobile devices.

---

## 📸 Screenshots

### Home Page
![Harisathi Home Page](screenshots/home.jpg)

### Crop Recommendation
![Crop Recommendation Form](screenshots/crop-recommendation.jpg)

### Smart Fertilizer Advisor
![Smart Fertilizer Advisor Form](screenshots/fertilizer-advisor.jpg)

### Plant Disease Detection & Result
| Upload & Live Leaf Preview | AI Diagnosis & Treatment Guidance |
| :---: | :---: |
| ![Plant Disease Detection Upload](screenshots/disease-detection.jpg) | ![Plant Disease Detection Result](screenshots/disease-result.jpg) |

---

## 🌿 Supported Crops for Disease Detection

<details>
<summary><strong>Click to view all 14 crops (38 classes including healthy leaves)</strong></summary>

- Apple *(Scab, Black Rot, Cedar Apple Rust, Healthy)*
- Blueberry *(Healthy)*
- Cherry *(Powdery Mildew, Healthy)*
- Corn / Maize *(Cercospora / Gray Leaf Spot, Common Rust, Northern Leaf Blight, Healthy)*
- Grape *(Black Rot, Esca / Black Measles, Leaf Blight, Healthy)*
- Orange *(Huanglongbing / Citrus Greening)*
- Peach *(Bacterial Spot, Healthy)*
- Bell Pepper *(Bacterial Spot, Healthy)*
- Potato *(Early Blight, Late Blight, Healthy)*
- Raspberry *(Healthy)*
- Soybean *(Healthy)*
- Squash *(Powdery Mildew)*
- Strawberry *(Leaf Scorch, Healthy)*
- Tomato *(Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria Leaf Spot, Two-Spotted Spider Mite, Target Spot, Yellow Leaf Curl Virus, Mosaic Virus, Healthy)*

</details>

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3.13, Flask 3.1, Gunicorn 23 |
| **Machine Learning** | scikit-learn 1.5.2 (Random Forest Classifier), NumPy, Pandas |
| **Deep Learning** | PyTorch 2.8 (CPU), Torchvision 0.23 (ResNet9), Pillow |
| **External API** | [OpenWeatherMap Current Weather API](https://openweathermap.org/current) |
| **Frontend** | HTML5, CSS3 (custom responsive design system), Bootstrap 4, Vanilla JavaScript |
| **Deployment** | Docker (`python:3.13-slim`), Railway |

---

## 📂 Project Structure

```text
Harisathi-Disease_and_Crop_prediction/
├── app/
│   ├── app.py                   # Flask application, routes, inference & error handlers
│   ├── config.py                # Loads WEATHER_API_KEY from environment variables
│   ├── requirements.txt         # Minimal CPU-only production dependencies
│   ├── train_model.py           # Portable Random Forest retraining script
│   ├── Data/
│   │   └── fertilizer.csv       # Ideal NPK values per crop
│   ├── models/
│   │   ├── plant_disease_model.pth   # Trained ResNet9 weights (38 classes)
│   │   └── RandomForest.pkl          # Trained crop recommendation model
│   ├── static/                  # CSS, JS (state/city selector), and images
│   ├── templates/               # Jinja2 HTML templates
│   └── utils/
│       ├── disease.py           # Disease causes, prevention & treatment dictionary
│       ├── fertilizer.py        # Nutrient deficiency/excess guidance dictionary
│       └── model.py             # ResNet9 architecture definition
├── Data-raw/                    # Raw agricultural datasets
├── Data-processed/              # Cleaned training datasets
├── notebooks/                   # Research & model training notebooks
├── screenshots/            # Application screenshots used in this README
├── Dockerfile                   # Production container (non-root, CPU-only, /health check)
├── .dockerignore                # Excludes notebooks, raw data & docs from container image
└── railway.json                 # Railway Dockerfile build & healthcheck configuration
```

---

## 🔑 Environment Variables

| Variable | Required For | Description |
| :--- | :--- | :--- |
| `WEATHER_API_KEY` | Crop Recommendation | Free API key from [OpenWeatherMap](https://home.openweathermap.org/api_keys) used to fetch live temperature & humidity for the selected city. |
| `PORT` | Production (auto-set) | Injected automatically by Railway (defaults to `5000` locally, `8080` in Docker). |

> **Note:** Fertilizer Advisor and Plant Disease Detection work even without `WEATHER_API_KEY`.

---

## 💻 Run Locally

```powershell
# 1. Clone the repository
git clone https://github.com/awneeshmishra433/Harisathi-Disease_and_Crop_prediction.git
cd Harisathi-Disease_and_Crop_prediction

# 2. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r app/requirements.txt

# 4. Set your OpenWeatherMap API key (optional for Fertilizer & Disease features)
$env:WEATHER_API_KEY = "your_openweathermap_api_key"

# 5. Start the app
python app/app.py
```

Open **`http://127.0.0.1:5000`** in your browser.

---

## ☁️ Deployment (Railway)

This repository is pre-configured with `Dockerfile`, `.dockerignore`, and `railway.json`:

1. On [Railway](https://railway.com/), click **New Project → Deploy from GitHub repo** and select `Harisathi-Disease_and_Crop_prediction`.
2. In **Variables**, add `WEATHER_API_KEY` with your OpenWeatherMap API key.
3. In **Settings → Networking**, click **Generate Domain** to expose the app over HTTPS.

Production container highlights:
- Uses `python:3.13-slim` with **CPU-only PyTorch wheels** for a smaller image footprint.
- Runs as a non-root user (`appuser`) with a built-in `/health` check.
- Safely handles mobile photo EXIF rotation, RGBA/grayscale PNGs, rectangular crops, and oversized uploads (8 MB cap).

---

## ⚠️ Disclaimer

This project is built for educational and demonstration purposes as a proof of concept. Always consult certified local agricultural experts before making critical farming, soil, or pesticide decisions.

---

## 👨‍💻 Developer & Credits

- **Developer:** **Awneesh Mishra** — [github.com/awneeshmishra433](https://github.com/awneeshmishra433)
- **Parent Platform:** **Agriconnect** — [github.com/awneeshmishra433/Agri-connect](https://github.com/awneeshmishra433/Agri-connect)
- Built with ❤️ by **Team The RUBIX** (*Product of Agriconnect*)
- Contact: [therubix69@gmail.com](mailto:awneeshmishra433@gmail.com)
- Inspired by [Harvestify](https://github.com/Gladiator07/Harvestify) and Kaggle plant disease / crop recommendation datasets.
- Licensed under the project [LICENSE](LICENSE).
