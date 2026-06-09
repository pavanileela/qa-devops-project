def get_price(product):
    data = {
        "phone": 500,
        "laptop": 1000
    }
    return data.get(product, 0)