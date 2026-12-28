
import os
import sys
import cv2
import joblib
import numpy as np


# Get correct application directory
if getattr(sys, 'frozen', False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Model file path
MODEL_PATH = os.path.join(BASE_DIR, "knn_fruit_model.pkl")


# Check model file
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )


# Load trained model
saved_data = joblib.load(MODEL_PATH)

if isinstance(saved_data, dict):
    model = saved_data["model"]
else:
    model = saved_data


def extract_features(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image could not be loaded.")

    image = cv2.resize(image, (128, 128))
    image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    features = cv2.calcHist(
        [image],
        [0, 1, 2],
        None,
        [8, 8, 8],
        [0, 180, 0, 256, 0, 256]
    )

    features = cv2.normalize(features, features)

    return features.flatten().reshape(1, -1)


def classify_fruit(image_path):

    features = extract_features(image_path)

    prediction = model.predict(features)[0]

    confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(features)[0]
        confidence = float(np.max(probabilities))

    return prediction, confidence
