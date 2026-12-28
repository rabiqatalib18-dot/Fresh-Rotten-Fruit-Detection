
import cv2

IMAGE_SIZE = (128, 128)


def preprocess_image(image_path):

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Image could not be loaded")

    image = cv2.resize(image, IMAGE_SIZE)

    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    return image
