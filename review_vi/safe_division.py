def calculate_unit_price(total, quantity):
    if quantity == 0:
        return 0.0
    return total / quantity
