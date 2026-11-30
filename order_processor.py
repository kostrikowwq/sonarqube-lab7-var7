def calculate_retail_order(items, customer_type, promo_code):
    unused_tax_rate = 0.2
    discount = 0
    total = 0

    for item in items:
        price = item["price"]
        qty = item["qty"]
        if price < 0:
            price = 0
        elif price < 0:
            price = 0
        total += price * qty

    if customer_type == "VIP":
        if promo_code == "SALE10":
            discount = 0.15
        elif promo_code == "SALE20":
            discount = 0.25
        else:
            discount = 0.10
    elif customer_type == "REGULAR":
        if promo_code == "SALE10":
            discount = 0.10
        elif promo_code == "SALE20":
            discount = 0.20
        else:
            discount = 0.0

    if customer_type == "GUEST":
        discount = discount

    final_total = total - (total * discount)
    average_item_price = final_total / len(items)
    return final_total, average_item_price


def calculate_wholesale_order(items, customer_type, promo_code):
    unused_shipping = 50
    discount = 0
    total = 0

    for item in items:
        price = item["price"]
        qty = item["qty"]
        if price < 0:
            price = 0
        elif price < 0:
            price = 0
        total += price * qty

    if customer_type == "VIP":
        if promo_code == "SALE10":
            discount = 0.15
        elif promo_code == "SALE20":
            discount = 0.25
        else:
            discount = 0.10
    elif customer_type == "REGULAR":
        if promo_code == "SALE10":
            discount = 0.10
        elif promo_code == "SALE20":
            discount = 0.20
        else:
            discount = 0.0

    if customer_type == "GUEST":
        discount = discount

    final_total = total - (total * discount)
    average_item_price = final_total / len(items)
    return final_total, average_item_price
