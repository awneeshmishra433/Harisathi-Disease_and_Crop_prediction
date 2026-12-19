# Importing essential libraries and modules

import io
import os
import pickle
import numpy as np
import pandas as pd
import requests
import torch
from flask import Flask, render_template, request
from markupsafe import Markup
from PIL import Image, ImageOps, UnidentifiedImageError
from torchvision import transforms

import config
from utils.disease import disease_dic
from utils.fertilizer import fertilizer_dic
from utils.model import ResNet9

# ==============================================================================================
# ------------------------- LOADING THE TRAINED MODELS & DATA ----------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

disease_classes = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy',
]

disease_model_path = os.path.join(BASE_DIR, 'models', 'plant_disease_model.pth')
disease_model = ResNet9(3, len(disease_classes))
disease_model.load_state_dict(
    torch.load(disease_model_path, map_location=torch.device('cpu'), weights_only=True)
)
disease_model.eval()

crop_recommendation_model_path = os.path.join(BASE_DIR, 'models', 'RandomForest.pkl')
with open(crop_recommendation_model_path, 'rb') as f:
    crop_recommendation_model = pickle.load(f)

fertilizer_df = pd.read_csv(os.path.join(BASE_DIR, 'Data', 'fertilizer.csv'))
fertilizer_df['Crop_key'] = fertilizer_df['Crop'].astype(str).str.strip().str.lower()

CROP_FEATURE_COLUMNS = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
IMAGE_TRANSFORM = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.ToTensor(),
])

# ==============================================================================================
# ------------------------------------ FLASK APP -----------------------------------------------

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 8 * 1024 * 1024  # 8 MB upload limit

if not config.weather_api_key:
    app.logger.warning(
        'WEATHER_API_KEY is not set. Crop weather lookup will be unavailable until it is configured.'
    )

# ==============================================================================================
# Custom helper functions


def weather_fetch(city_name):
    """
    Fetch and return the temperature (C) and humidity (%) of a city.
    Uses OpenWeatherMap Current Weather API (https://openweathermap.org/current).
    Manage API key (WEATHER_API_KEY): https://home.openweathermap.org/api_keys
    Returns None when the API key is missing, city is not found, or request fails.
    """
    api_key = config.weather_api_key
    if not api_key or not city_name or not city_name.strip():
        return None

    base_url = "https://api.openweathermap.org/data/2.5/weather"
    try:
        response = requests.get(
            base_url,
            params={"appid": api_key, "q": city_name.strip()},
            timeout=10,
        )
        data = response.json()
        if response.status_code != 200 or str(data.get("cod")) != "200":
            app.logger.warning("Weather API returned %s for city '%s'", data.get("cod"), city_name)
            return None

        main_data = data.get("main")
        if not main_data or "temp" not in main_data or "humidity" not in main_data:
            return None

        temperature = round((main_data["temp"] - 273.15), 2)
        humidity = main_data["humidity"]
        return temperature, humidity
    except (requests.RequestException, ValueError, TypeError) as exc:
        app.logger.warning("Weather fetch failed for city '%s': %s", city_name, exc)
        return None


def predict_image(img_bytes, model=disease_model):
    """
    Transforms image bytes to a 3x256x256 RGB tensor and predicts the disease label.
    """
    with Image.open(io.BytesIO(img_bytes)) as raw_image:
        image = ImageOps.exif_transpose(raw_image).convert('RGB')
        img_t = IMAGE_TRANSFORM(image)

    img_u = torch.unsqueeze(img_t, 0)

    with torch.no_grad():
        yb = model(img_u)
        _, preds = torch.max(yb, dim=1)

    return disease_classes[preds[0].item()]


# ==============================================================================================
# ERROR HANDLERS


@app.errorhandler(413)
def file_too_large(_error):
    return render_template(
        'disease.html',
        title='Harisathi - Disease Detection',
        error='Image is too large. Please upload an image smaller than 8 MB.',
    ), 413


@app.errorhandler(404)
def page_not_found(_error):
    return render_template(
        'try_again.html',
        title='Harisathi - Page Not Found',
        message='The page you are looking for does not exist.',
    ), 404


@app.errorhandler(500)
def internal_server_error(_error):
    return render_template(
        'try_again.html',
        title='Harisathi - Error',
        message='Something went wrong on the server. Please try again.',
    ), 500


# ==============================================================================================
# RENDER PAGE ROUTES


@app.route('/health')
def health():
    return {'status': 'ok'}, 200


@app.route('/')
def home():
    return render_template('index.html', title='Harisathi - Home')


@app.route('/crop-recommend')
def crop_recommend():
    return render_template('crop.html', title='Harisathi - Crop Recommendation')


@app.route('/fertilizer')
def fertilizer_recommendation():
    return render_template('fertilizer.html', title='Harisathi - Fertilizer Suggestion')


@app.route('/disease')
def disease():
    return render_template('disease.html', title='Harisathi - Disease Detection')


# ==============================================================================================
# PREDICTION ROUTES


@app.route('/crop-predict', methods=['POST'])
def crop_prediction():
    title = 'Harisathi - Crop Recommendation'

    try:
        N = float(request.form['nitrogen'])
        P = float(request.form['phosphorous'])
        K = float(request.form['pottasium'])
        ph = float(request.form['ph'])
        rainfall = float(request.form['rainfall'])
        city = (request.form.get('city') or '').strip()
    except (KeyError, ValueError, TypeError):
        return render_template(
            'crop.html',
            title=title,
            error='Please enter valid numeric values for soil nutrients, pH, and rainfall.',
        ), 400

    weather = weather_fetch(city)
    if weather is None:
        message = (
            'Weather service is currently unavailable. Please configure WEATHER_API_KEY and try again.'
            if not config.weather_api_key
            else f'Could not fetch weather data for "{city or "selected city"}". Please try another nearby city.'
        )
        return render_template('try_again.html', title=title, message=message), 200

    temperature, humidity = weather
    try:
        data = pd.DataFrame(
            [[N, P, K, temperature, humidity, ph, rainfall]],
            columns=CROP_FEATURE_COLUMNS,
        )
        final_prediction = crop_recommendation_model.predict(data)[0]
        return render_template('crop-result.html', prediction=final_prediction, title=title)
    except Exception:
        app.logger.exception('Crop prediction failed')
        return render_template(
            'try_again.html',
            title=title,
            message='Unable to generate a crop recommendation right now. Please try again.',
        ), 500


@app.route('/fertilizer-predict', methods=['POST'])
def fert_recommend():
    title = 'Harisathi - Fertilizer Suggestion'

    try:
        crop_name = (request.form.get('cropname') or '').strip().lower()
        N = float(request.form['nitrogen'])
        P = float(request.form['phosphorous'])
        K = float(request.form['pottasium'])
    except (KeyError, ValueError, TypeError):
        return render_template(
            'fertilizer.html',
            title=title,
            error='Please enter valid numeric values for Nitrogen, Phosphorous, and Potassium.',
        ), 400

    matches = fertilizer_df[fertilizer_df['Crop_key'] == crop_name]
    if matches.empty:
        return render_template(
            'fertilizer.html',
            title=title,
            error='Please select a valid crop from the dropdown list.',
        ), 400

    nr = matches['N'].iloc[0]
    pr = matches['P'].iloc[0]
    kr = matches['K'].iloc[0]

    n = nr - N
    p = pr - P
    k = kr - K
    diffs = {'N': abs(n), 'P': abs(p), 'K': abs(k)}
    max_nutrient = max(diffs, key=diffs.get)

    if max_nutrient == 'N':
        key = 'NHigh' if n < 0 else 'Nlow'
    elif max_nutrient == 'P':
        key = 'PHigh' if p < 0 else 'Plow'
    else:
        key = 'KHigh' if k < 0 else 'Klow'

    response = Markup(str(fertilizer_dic[key]))
    return render_template('fertilizer-result.html', recommendation=response, title=title)


@app.route('/disease-predict', methods=['GET', 'POST'])
def disease_prediction():
    title = 'Harisathi - Disease Detection'

    if request.method == 'POST':
        file = request.files.get('file')
        if not file or not file.filename:
            return render_template(
                'disease.html',
                title=title,
                error='Please select a plant leaf image before submitting.',
            ), 400

        try:
            img_bytes = file.read()
            if not img_bytes:
                return render_template(
                    'disease.html',
                    title=title,
                    error='The uploaded file appears to be empty. Please choose a valid image.',
                ), 400

            predicted_label = predict_image(img_bytes)
            details = disease_dic.get(
                predicted_label,
                f"<b>Detected condition</b>: {predicted_label.replace('___', ' - ').replace('_', ' ')}",
            )
            prediction = Markup(str(details))
            return render_template('disease-result.html', prediction=prediction, title=title)
        except UnidentifiedImageError:
            return render_template(
                'disease.html',
                title=title,
                error='Unsupported or corrupted image file. Please upload a valid JPG, PNG, or WEBP image.',
            ), 400
        except Exception:
            app.logger.exception('Error processing uploaded plant image')
            return render_template(
                'disease.html',
                title=title,
                error='Error processing image. Please try again with a clear photo of the leaf.',
            ), 500

    return render_template('disease.html', title=title)


# ==============================================================================================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
