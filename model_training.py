
import os
import cv2
import joblib
import numpy as np

from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_DIR = os.path.join(BASE_DIR, "dataset", "train")

MODEL_PATH = os.path.join(BASE_DIR, "knn_fruit_model.pkl")

IMAGE_SIZE = (128, 128)


def extract_features(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return None

    image = cv2.resize(image, IMAGE_SIZE)

    image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    features = cv2.calcHist(
        [image],
        [0, 1, 2],
        None,
        [8, 8, 8],
        [0, 180, 0, 256, 0, 256]
    )

    features = cv2.normalize(features, features)

    return features.flatten()


def load_dataset():

    X = []
    y = []

    classes = {
        "freshapples": "Fresh",
        "freshbanana": "Fresh",
        "freshoranges": "Fresh",
        "rottenapples": "Rotten",
        "rottenbanana": "Rotten",
        "rottenoranges": "Rotten"
    }

    for folder, label in classes.items():

        folder_path = os.path.join(DATASET_DIR, folder)

        if not os.path.isdir(folder_path):
            raise FileNotFoundError(
                f"Dataset folder not found: {folder_path}"
            )

        for filename in os.listdir(folder_path):

            image_path = os.path.join(folder_path, filename)

            features = extract_features(image_path)

            if features is not None:
                X.append(features)
                y.append(label)

        print(f"{folder} loaded")

    return np.array(X), np.array(y)


print("Loading dataset...")

X, y = load_dataset()

if len(X) == 0:
    raise ValueError("No images found in dataset.")

print("Total images:", len(X))

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training KNN model...")

model = KNeighborsClassifier(
    n_neighbors=5,
    metric="euclidean",
    weights="distance",
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nModel Training Completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions, labels=["Fresh", "Rotten"]))

print("\nClassification Report:")
print(classification_report(y_test, predictions))

joblib.dump(
    {
        "model": model,
        "accuracy": accuracy
    },
    MODEL_PATH
)

print("\nNew model saved successfully!")
print("Model location:", MODEL_PATH)
