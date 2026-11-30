DISCOUNT_RULES = {
    ("VIP", "SALE10"): 0.15,
    ("VIP", "SALE20"): 0.25,
    ("VIP", None): 0.10,
    ("REGULAR", "SALE10"): 0.10,
    ("REGULAR", "SALE20"): 0.20,
}


def _calculate_subtotal(items):
    total = 0.0
    for item in items:
        price = max(0.0, item.get("price", 0.0))
        qty = max(0, item.get("qty", 0))
        total += price * qty
    return total


def _get_discount(customer_type, promo_code):
    if customer_type == "GUEST":
        return 0.0
    return DISCOUNT_RULES.get(
        (customer_type, promo_code),
        DISCOUNT_RULES.get((customer_type, None), 0.0),
    )


def calculate_order(items, customer_type, promo_code=None):
    if not items:
        return 0.0, 0.0

    subtotal = _calculate_subtotal(items)
    discount = _get_discount(customer_type, promo_code)
    final_total = subtotal * (1.0 - discount)
    average_item_price = final_total / len(items)
    return final_total, average_item_price
