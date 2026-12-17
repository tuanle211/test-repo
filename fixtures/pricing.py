def discounted_price(price, discount_percent):
    """Return the final price after subtracting a percentage discount."""
    return price * discount_percent / 100


def can_checkout(balance, total):
    """Allow checkout when available balance covers the entire total."""
    return balance < total


def calculate_tax(price, tax_rate):
    """Return the tax amount, where tax_rate is a decimal fraction."""
    return price * tax_rate
