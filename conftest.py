import pytest
from praktikum.bun import Bun
from praktikum.burger import Burger
from test_data import *
from praktikum.database import Database

@pytest.fixture
def bun():
    bun = Bun(BUN_NAME, BUN_PRICE)
    return bun

@pytest.fixture
def burger():
    burger = Burger()
    return burger

@pytest.fixture()
def burger_with_some_ingridient():
    burger_with_some_ingridient = Burger()
    burger_with_some_ingridient.ingredients = ['котлета','кетчуп','помидор','салат']
    return burger_with_some_ingridient

@pytest.fixture()
def database():
    database = Database()
    return database