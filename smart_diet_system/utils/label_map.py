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
        "75": "fruit salad"
    }

    return food_map.get(str(class_id), f"Food Item {class_id}")