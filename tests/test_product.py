from app.product import get_price

def test_price():
    assert get_price("phone") == 500