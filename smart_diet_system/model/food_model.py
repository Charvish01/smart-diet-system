from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import json

# Load trained model
model = load_model("food_model.h5")

# Load class names (these are numbers like "1", "2", ...)
with open("data/class_names.json") as f:
    class_names = json.load(f)

# ✅ ADD THIS: mapping numbers → real food names
def get_food_name(class_id):
    food_map = {
        "1": "rice",
        "2": "sushi",
        "3": "curry",
        "4": "ramen",
        "5": "tempura",
        "6": "udon",
        "7": "fried rice",
        "8": "salad",
        "9": "bread",
        "10": "noodles",
        "75": "fruit salad"   # 👈 important for your case
    }
    return food_map.get(str(class_id), f"Food Item {class_id}")


def predict_food(img_path):
    # Load image
    img = image.load_img(img_path, target_size=(224, 224))
    img = image.img_to_array(img)
    img = np.expand_dims(img, axis=0)
    img = img / 255.0

    # Predict
    preds = model.predict(img)
    pred_index = np.argmax(preds)

    # ✅ Convert index → class id (like "75")
    class_id = class_names[pred_index]

    # ✅ Convert class id → food name
    food_name = get_food_name(class_id)

    # Confidence
    confidence = float(np.max(preds)) * 100

    return food_name, round(confidence, 2)