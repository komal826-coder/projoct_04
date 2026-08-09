import cv2
import os
import joblib
import numpy as np

from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


IMAGE_SIZE = (64, 64)

X = []
y = []


def extract_features(image):
    # Resize image
    image = cv2.resize(image, IMAGE_SIZE)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Normalize pixel values
    gray = gray / 255.0

    # Flatten image into feature vector
    return gray.flatten()


folders = {
    "long_hair": 0,
    "short_hair": 1
}


for folder, label in folders.items():

    folder_path = os.path.join("images", folder)

    if not os.path.exists(folder_path):
        print("Folder not found:", folder_path)
        continue

    print("Reading:", folder_path)

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        image = cv2.imread(file_path)

        if image is None:
            print("Could not read:", filename)
            continue

        features = extract_features(image)

        X.append(features)
        y.append(label)


print("Total images:", len(X))


if len(X) < 4:
    print()
    print("Not enough images.")
    print("Please add more images to:")
    print("images/long_hair")
    print("images/short_hair")
    exit()


X = np.array(X)
y = np.array(y)


# Check both classes
if len(np.unique(y)) < 2:
    print("Both long_hair and short_hair folders must contain images.")
    exit()


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


print("Training model...")


model = SVC(
    kernel="linear",
    probability=True
)

model.fit(X_train, y_train)


predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)


print()
print("================================")
print("Training completed!")
print("Accuracy:", round(accuracy * 100, 2), "%")
print("================================")


# Create model folder
os.makedirs("model", exist_ok=True)


# Save model
joblib.dump(model, "model/hair_model.pkl")


print()
print("Model saved successfully!")
print("Location: model/hair_model.pkl")