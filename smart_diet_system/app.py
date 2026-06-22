from flask import Flask, render_template, request
import os
import datetime
import json
from PIL import Image

from utils.bmi import calculate_bmi, bmi_category
from utils.calories import calculate_bmr, calculate_tdee
from utils.recommendation import recommend_diet
from model.food_model import predict_food

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

with open("data/food_calories.json") as f:
    food_data = json.load(f)


# ✅ DASHBOARD PAGE
@app.route("/dashboard")
def dashboard():
    try:
        with open("data/bmi_history.json") as f:
            history = json.load(f)
    except:
        history = []

    return render_template("dashboard.html", history=history)


# ✅ BMI PAGE
@app.route("/bmi", methods=["GET", "POST"])
def bmi_page():
    result = None

    if request.method == "POST":
        weight = float(request.form["weight"])
        height = float(request.form["height"])

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        result = {
            "bmi": round(bmi, 2),
            "category": category
        }

        today = str(datetime.date.today())

        entry = {
            "date": today,
            "weight": weight,
            "height": height,
            "bmi": round(bmi, 2)
        }

        # Load existing
        with open("data/bmi_history.json", "r") as f:
            history = json.load(f)

        history.append(entry)

        # Save back
        with open("data/bmi_history.json", "w") as f:
            json.dump(history, f, indent=4)

    return render_template("bmi.html", result=result)


# ✅ FOOD + CALORIE PAGE
@app.route("/food", methods=["GET", "POST"])
def food_page():
    result = None

    if request.method == "POST":
        weight = float(request.form["weight"])
        height = float(request.form["height"])
        age = int(request.form["age"])
        gender = request.form["gender"]
        activity = request.form["activity"]

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)
        
        bmr = calculate_bmr(weight, height, age, gender)
        tdee = calculate_tdee(bmr, activity)

        file = request.files["image"]
        filename = file.filename
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        try:
            img = Image.open(filepath)
            img.verify()
        except:
            return "Invalid image!"

        food, confidence = predict_food(filepath)
        meal_calories = food_data.get(food, 150)

        advice = recommend_diet(tdee, meal_calories, category, food)

        result = {
            "food": food,
            "confidence": confidence,
            "calories": round(tdee, 2),
            "meal_calories": meal_calories,
            "advice": advice,
            "image": filename
        }

    return render_template("food.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)