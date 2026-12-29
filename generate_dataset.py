"""Generate a synthetic recipe dataset as a CSV file."""

import csv
import random


def generate_recipe_finder_csv(filename="recipe_finder.csv", n_rows=1000):
    cuisines = [
        "Indian", "Italian", "Chinese", "Mexican",
        "American", "Thai", "Japanese", "French",
    ]
    meal_types = ["Breakfast", "Lunch", "Dinner", "Snack", "Dessert"]
    difficulties = ["Easy", "Medium", "Hard"]

    ingredients_pool = [
        "chicken", "onion", "tomato", "garlic", "ginger", "green chili",
        "potato", "butter", "oil", "salt", "pepper", "turmeric", "cumin",
        "coriander", "garam masala", "rice", "pasta", "cheese", "milk",
        "cream", "egg", "flour", "sugar", "honey", "soy sauce", "vinegar",
        "lemon", "cilantro", "basil", "oregano", "chili powder", "spinach",
        "carrot", "peas", "paneer", "beef", "pork", "fish", "shrimp",
        "yogurt", "mustard", "ketchup", "mushroom", "bell pepper",
        "broccoli", "cauliflower", "cabbage", "bread", "noodles",
    ]

    fieldnames = [
        "recipe_id",
        "recipe_name",
        "cuisine",
        "meal_type",
        "difficulty",
        "cook_time_minutes",
        "num_ingredients",
        "ingredients",
        "calories",
    ]

    recipes = []

    for i in range(1, n_rows + 1):
        num_ingredients = random.randint(4, 12)
        ingredients = random.sample(ingredients_pool, num_ingredients)

        recipes.append(
            {
                "recipe_id": i,
                "recipe_name": f"Recipe {i}",
                "cuisine": random.choice(cuisines),
                "meal_type": random.choice(meal_types),
                "difficulty": random.choice(difficulties),
                "cook_time_minutes": random.randint(10, 180),
                "num_ingredients": num_ingredients,
                "ingredients": ", ".join(ingredients),
                "calories": random.randint(100, 900),
            }
        )

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(recipes)


if __name__ == "__main__":
    generate_recipe_finder_csv()
    print("recipe_finder.csv generated successfully with 1000 rows.")
