import json

DATA_FILE = "ingredients.json"

RECIPES = {
    "Cheese Omelette": {"eggs", "cheese"},
    "Egg Sandwich": {"eggs", "bread"},
    "Grilled Cheese": {"bread", "cheese", "butter"},
    "French Toast": {"bread", "eggs", "milk"},
    "Pancakes": {"flour", "eggs", "milk"},
    "Fruit Salad": {"apple", "banana"},
    "Banana Smoothie": {"banana", "milk"},
    "Spaghetti with Tomato Sauce": {"pasta", "tomato sauce"},
    "Pasta Alfredo": {"pasta", "milk", "cheese"},
    "Margherita Pizza": {"pizza base", "tomato sauce", "cheese"},
    "Bruschetta": {"bread", "tomato", "cheese"},
    "Tacos": {"tortilla", "beans", "cheese"},
    "Quesadilla": {"tortilla", "cheese"},
    "Nachos": {"nachos", "cheese", "tomato"},
    "Fried Rice": {"rice", "eggs", "soy sauce"},
    "Vegetable Noodles": {"noodles", "carrot", "soy sauce"},
    "Ramen": {"noodles", "eggs", "soy sauce"},
    "Hummus Wrap": {"tortilla", "hummus", "tomato"},
    "Greek Salad": {"tomato", "cucumber", "cheese"},
}


def main():
    ingredients = load_ingredients(DATA_FILE)

    while True:
        print("\n--- Fridge Rescue: World Kitchen Edition ---")
        print("1. Add ingredient")
        print("2. Remove ingredient")
        print("3. View ingredients")
        print("4. Suggest meals")
        print("5. Quit")

        choice = input("Choose: ").strip()

        if choice == "1":
            item = input("Ingredient: ")

            try:
                add_ingredient(ingredients, item)
                save_ingredients(ingredients, DATA_FILE)
                print("Ingredient added.")
            except ValueError as error:
                print(error)

        elif choice == "2":
            item = input("Ingredient to remove: ")

            try:
                remove_ingredient(ingredients, item)
                save_ingredients(ingredients, DATA_FILE)
                print("Ingredient removed.")
            except ValueError as error:
                print(error)

        elif choice == "3":
            if not ingredients:
                print("Your fridge is empty.")
            else:
                print("\nYour ingredients:")
                for item in sorted(ingredients):
                    print(f"- {item}")

        elif choice == "4":
            meals = suggest_recipes(ingredients)

            if meals:
                print("\nYou can make:")
                for meal in meals:
                    print(f"- {meal}")
            else:
                print("No matching meals yet. Add more ingredients!")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Please choose a number from 1 to 5.")


def normalize_ingredient(item):
    item = item.strip().lower()

    if not item:
        raise ValueError("Ingredient cannot be empty.")

    return item


def add_ingredient(ingredients, item):
    item = normalize_ingredient(item)

    if item in ingredients:
        raise ValueError("That ingredient is already in your fridge.")

    ingredients.add(item)
    return ingredients


def remove_ingredient(ingredients, item):
    item = normalize_ingredient(item)

    if item not in ingredients:
        raise ValueError("That ingredient is not in your fridge.")

    ingredients.remove(item)
    return ingredients


def suggest_recipes(ingredients):
    meals = []

    for meal, needed in RECIPES.items():
        if needed.issubset(ingredients):
            meals.append(meal)

    return sorted(meals)


def load_ingredients(filename):
    try:
        with open(filename, "r") as file:
            return set(json.load(file))
    except (FileNotFoundError, json.JSONDecodeError):
        return set()


def save_ingredients(ingredients, filename):
    with open(filename, "w") as file:
        json.dump(sorted(ingredients), file)


if __name__ == "__main__":
    main()
