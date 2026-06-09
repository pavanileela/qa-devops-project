from app.cart import add_to_cart

def test_cart():
    assert add_to_cart("phone") == "phone added"