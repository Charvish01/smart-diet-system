def recommend_diet(tdee, meal_calories, bmi_category, food_name):
    suggestions = []

    # 🔹 Calorie based advice
    if meal_calories < 0.4 * tdee:
        suggestions.append("⚠️ Low calorie meal")
        suggestions.append("👉 Add protein (eggs, paneer, chicken)")
        suggestions.append("👉 Include complex carbs (rice, roti)")
        suggestions.append("👉 Add healthy fats (nuts, seeds)")

    elif meal_calories > 0.7 * tdee:
        suggestions.append("⚠️ High calorie meal")
        suggestions.append("👉 Reduce portion size")
        suggestions.append("👉 Avoid fried foods")
        suggestions.append("👉 Include more vegetables")

    else:
        suggestions.append("✅ Balanced calorie meal")
        suggestions.append("👉 Maintain this diet consistency")

    # 🔹 BMI based advice
    if bmi_category == "Underweight":
        suggestions.append("🥛 You need to increase calorie intake")
        suggestions.append("👉 Add milk, banana, peanut butter")

    elif bmi_category == "Overweight":
        suggestions.append("🏃 You should reduce calorie intake")
        suggestions.append("👉 Prefer boiled or grilled foods")

    else:
        suggestions.append("💪 Your BMI is normal — maintain diet")

    # 🔹 Food-specific suggestion
    if "fried" in food_name.lower():
        suggestions.append("🚫 Avoid frequent fried food consumption")

    if "salad" in food_name.lower():
        suggestions.append("🥗 Good choice! Add protein for balance")

    if "rice" in food_name.lower():
        suggestions.append("🍚 Control portion size of rice")

    return suggestions


def food_specific_advice(food):
    suggestions = {
        "pizza": "Try thin crust or reduce cheese.",
        "burger": "Avoid extra mayo and fried patties.",
        "rice": "Control portion size and add vegetables.",
        "banana": "Healthy and energy-rich choice.",
        "salad": "Excellent low-calorie option!"
    }

    return suggestions.get(food.lower(), "Maintain a balanced diet.")

def trend_advice(history):
    if len(history) < 3:
        return "Not enough data for trend analysis"

    last = history[-1]["bmi"]
    prev = history[-2]["bmi"]

    if last > prev:
        return "📈 BMI increasing → Reduce calorie intake"

    elif last < prev:
        return "📉 BMI decreasing → Increase healthy calories"

    else:
        return "⚖️ BMI stable → Maintain diet"