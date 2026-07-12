import pytest

from project import (
    add_ingredient,
    normalize_ingredient,
    remove_ingredient,
    suggest_recipes,
)


def test_normalize_ingredient():
    assert normalize_ingredient("  Eggs  ") == "eggs"

    with pytest.raises(ValueError):
        normalize_ingredient("")


def test_add_ingredient():
    fridge = set()
    add_ingredient(fridge, "Milk")

    assert fridge == {"milk"}

    with pytest.raises(ValueError):
        add_ingredient(fridge, "milk")


def test_remove_ingredient():
    fridge = {"eggs", "bread"}
    remove_ingredient(fridge, "eggs")

    assert fridge == {"bread"}

    with pytest.raises(ValueError):
        remove_ingredient(fridge, "cheese")


def test_suggest_recipes():
    assert suggest_recipes({"eggs", "cheese"}) == ["Cheese Omelette"]

    meals = suggest_recipes({"bread", "eggs", "milk"})
    assert meals == ["Egg Sandwich", "French Toast"]

    assert suggest_recipes({"tortilla", "beans", "cheese"}) == ["Quesadilla", "Tacos"]
