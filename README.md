# Fresh vs Rotten Fruit Detection System 🍎

## Project Overview
The Fresh vs Rotten Fruit Detection System is a Python-based desktop application that classifies fruit images into two categories: **Fresh** and **Rotten**.

The application uses a K-Nearest Neighbors (KNN) machine learning algorithm to analyze fruit images and predict their condition.

## Features
- User Registration and Login
- Fresh and Rotten Fruit Classification
- Image Selection and Preview
- Prediction with Confidence Score
- Detection History
- Analytics Dashboard
- Export Detection Records to CSV
- Password Management

## Technologies and Libraries
- **Python:** Main programming language.
- **CustomTkinter:** Desktop graphical user interface.
- **OpenCV:** Image processing and feature extraction.
- **NumPy:** Numerical operations.
- **Scikit-learn:** KNN machine learning algorithm.
- **Joblib:** Saving and loading the trained model.
- **SQLite:** Storing user accounts and detection history.

## Machine Learning Model
- **Algorithm:** K-Nearest Neighbors (KNN)
- **Color Space:** HSV
- **Feature Extraction:** Color Histogram
- **Image Size:** 128 × 128 pixels
- **Number of Features:** 512
- **Classes:**
  - Fresh = 0
  - Rotten = 1

## Dataset
The dataset contains images of fresh and rotten apples, bananas, and oranges.

It includes six categories:
- Fresh Apples
- Fresh Bananas
- Fresh Oranges
- Rotten Apples
- Rotten Bananas
- Rotten Oranges

The dataset is divided into training and testing folders.

The dataset is not included in this repository because of its large size.

**Dataset Source:** [Fruits Fresh and Rotten for Classification – Kaggle](https://www.kaggle.com/datasets/sriramr/fruits-fresh-and-rotten-for-classification)

## Project Structure
- `auth.py` – User registration and login.
- `dashboard.py` – Main dashboard.
- `detection.py` – Image selection and fruit detection.
- `classification.py` – Image feature extraction and prediction.
- `model_training.py` – Training the KNN model.
- `history.py` – Displaying previous detection records.
- `analytics.py` – Detection statistics and CSV export.
- `settings.py` – Password management.
- `database.py` – Database operations.
- `desktop_app.py` – Main application file.
- `knn_fruit_model.pkl` – Trained machine learning model.

## Installation

Install the required libraries:

```bash
pip install customtkinter opencv-python numpy scikit-learn joblib
```

## How to Run

1. Clone or download this repository.
2. Open the project folder.
3. Install the required libraries.
4. Make sure `knn_fruit_model.pkl` is present in the project folder.
5. Run the following command:

```bash
python desktop_app.py
```

## Application Workflow
1. Create an account or log in.
2. Open the dashboard.
3. Select a fruit image.
4. The system processes the image and extracts color features.
5. The KNN model predicts whether the fruit is Fresh or Rotten.
6. The result and confidence score are displayed.
7. The detection record is saved in the database.

## Project Purpose
The main purpose of this project is to demonstrate how machine learning and image processing can be used to classify fruits based on their freshness.

## Authors / Group Members

- Member 1: [Pakiza Talib]
- Member 2: [Adeeba Asif]
- Member 3: [Rabiqa Talib]

Developed as an academic machine learning project.
