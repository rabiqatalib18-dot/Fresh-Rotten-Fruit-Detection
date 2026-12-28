
import cv2

from preprocessing import preprocess_image


def extract_features(image_path):

    image = preprocess_image(image_path)

    hsv = cv2.cvtColor(
        image,
        cv2.COLOR_RGB2HSV
    )

    histogram = cv2.calcHist(
        [hsv],
        [0, 1, 2],
        None,
        [8, 8, 8],
        [0, 180, 0, 256, 0, 256]
    )

    histogram = cv2.normalize(
        histogram,
        histogram
    )

    return histogram.flatten()
