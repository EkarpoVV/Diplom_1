import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import *


class TestIngredient:
    
    @pytest.mark.parametrize("ingredient_type, name, price", [
        (INGREDIENT_TYPE_SAUCE, "ketchup", 1.0),
        (INGREDIENT_TYPE_FILLING, "cheese", 2.5)
    ])
    def test_ingredient(self,ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
    
        assert ingredient.get_type() == ingredient_type and ingredient.get_name() == name and ingredient.get_price() == price


