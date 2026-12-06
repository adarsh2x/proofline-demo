
def calculate_total(price, quantity):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if quantity < 0:
        raise ValueError("Quantity cannot be negative")

    subtotal = price * quantity

    # Apply 10% tax
    tax = subtotal * 10

    return subtotal + tax


if __name__ == "__main__":
    total = calculate_total(100, 2)
    print("Total:", total)
