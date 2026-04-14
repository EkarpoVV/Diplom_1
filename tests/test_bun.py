from test_data import *

class TestBun:

    def test_get_name_positive(self, bun):
        assert bun.get_name() == BUN_NAME

    def test_get_price_positive(self, bun):
        assert bun.get_price() == BUN_PRICE

