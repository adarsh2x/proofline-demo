def calculate_discount(price, discount_percent):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")

    discount = price * discount_percent / 100
    return price - discount


def process_order(price, discount_percent):
    final_price = calculate_discount(price, discount_percent)

    return {
        "original_price": price,
        "discount": discount_percent,
        "final_price": final_price
    }


if __name__ == "__main__":
    order = process_order(100, 20)
    print(order)
