def total_price(price, shipping_fee):
    return price + shipping_fees


def get_display_name(user):
    if user is None:
        return "Unknown"
    return user.name
