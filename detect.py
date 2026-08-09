import cv2
import joblib
import os


MODEL_PATH = "model/hair_model.pkl"
IMAGE_SIZE = (64, 64)


# Load trained model
model = joblib.load(MODEL_PATH)


def extract_features(image):
    image = cv2.resize(image, IMAGE_SIZE)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    gray = gray / 255.0

    return gray.flatten()


def detect_hair(image_path):

    if not os.path.exists(image_path):
        return "Image not found"

    image = cv2.imread(image_path)

    if image is None:
        return "Could not read image"

    features = extract_features(image)

    prediction = model.predict([features])[0]

    if prediction == 0:
        return "Long Hair"
    else:
        return "Short Hair"
    