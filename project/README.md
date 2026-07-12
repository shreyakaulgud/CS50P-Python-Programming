# Fridge Rescue

#### Video Demo: <YOUR VIDEO URL HERE>

#### Description:

Fridge Rescue is a command-line Python application that helps users decide what they can cook using ingredients already available in their kitchen. The aim of this project is to make meal planning easier and reduce unnecessary food waste. Instead of searching for a recipe first and then buying many new ingredients, the user can enter ingredients they already have and receive meal suggestions.

The application presents a menu with five choices: add an ingredient, remove an ingredient, view saved ingredients, suggest meals, and quit the program. The user can add any ingredient to the fridge list. When an ingredient is entered, the program removes extra spaces and changes the name to lowercase. This means that “Eggs”, “eggs”, and “ eggs ” are all treated as the same ingredient. The program also prevents duplicate ingredients from being added.

Fridge Rescue contains recipes from several cuisines. It includes breakfast meals such as Cheese Omelette, Egg Sandwich, French Toast, Pancakes, Fruit Salad, and Banana Smoothie. It also includes Italian-style meals such as Spaghetti with Tomato Sauce, Pasta Alfredo, Margherita Pizza, and Bruschetta. Mexican-inspired recipes include Tacos, Quesadilla, and Nachos. There are also Asian recipes such as Fried Rice, Vegetable Noodles, and Ramen, as well as Mediterranean recipes including Hummus Wrap and Greek Salad.

A recipe is suggested only when all ingredients required for that recipe are available in the fridge. For example, if the user enters bread, eggs, and milk, the program can suggest Egg Sandwich and French Toast. If an ingredient isn't part of any recipe, it's still saved in the fridge list, but it does not affect the meal suggestions. This allows the program to work with any ingredient the user enters.

The main program is stored in `project.py`. The `main` function displays the menu and handles user input. The `normalize_ingredient` function cleans and validates ingredient names. The `add_ingredient` function adds ingredients to the fridge list and prevents duplicates. The `remove_ingredient` function removes an ingredient only if it exists. The `suggest_recipes` function checks the available ingredients against each recipe and returns all meals that can be prepared.

The program saves ingredients in a JSON file called `ingredients.json`. This file is created automatically after the user adds or removes an ingredient. JSON was chosen because it's simple to use with Python and keeps the fridge list available after the program closes. You know what? when the user runs the program again, the saved ingredients are loaded automatically.

The file `test_project.py` contains pytest tests for the project’s custom functions. These tests check ingredient cleaning, adding ingredients, removing ingredients, and generating correct recipe suggestions. No external libraries are required because the project uses Python’s built-in `json` module.

To run the program, use `python project.py`. To run the tests, use `pytest test_project.py`.
