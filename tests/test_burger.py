
from praktikum.burger import Burger
from test_data import *
from unittest.mock import Mock

class  TestBurger:
    
    def test_set_buns(self, burger, bun):
        burger.set_buns(bun)

        assert burger.bun is bun

    def test_add_ingredient(self, burger):
        burger.add_ingredient(INGREDIENT[0])

        assert burger.ingredients == INGREDIENT

    def test_remove_ingredient(self,burger_with_some_ingridient):
        burger_with_some_ingridient.remove_ingredient(0)

        assert burger_with_some_ingridient.ingredients[0] == INGREDIENT_LIST[1]
    
    def test_move_ingredient(self,burger_with_some_ingridient):
        burger_with_some_ingridient.ingredients = INGREDIENT_LIST.copy()
        burger_with_some_ingridient.move_ingredient(0,3)
        
        assert burger_with_some_ingridient.ingredients[3] == INGREDIENT_LIST[0]


    def test_get_price_burger(self):
        bun = Mock()
        bun.get_price.return_value = 2.5

        ingredient1 = Mock()
        ingredient1.get_price.return_value = 1.0

        ingredient2 = Mock()
        ingredient2.get_price.return_value = 1.5

        burger = Burger()
        burger.bun = bun
        burger.ingredients = [ingredient1, ingredient2]

        price = burger.get_price()

        assert price == 2.5 * 2 + 1.0 + 1.5


    def test_get_receipt(self):
        bun = Mock()
        bun.get_name.return_value = 'Пшеничная'
        bun.get_price.return_value = 2

        ingredient = Mock()
        ingredient.get_type.return_value = 'SAUCE'
        ingredient.get_name.return_value = 'Бэшамель'
        ingredient.get_price.return_value = 3

        burger = Burger()
        burger.bun = bun
        burger.ingredients = [ingredient]

        #Просьба подсказать лучше замокать эту функцию или не мокать
        #burger.get_price = Mock(return_value=7)

        receipt = burger.get_receipt()
        assert '(==== Пшеничная ====)\n= sauce Бэшамель =\n(==== Пшеничная ====)\n\nPrice: 7' in receipt
