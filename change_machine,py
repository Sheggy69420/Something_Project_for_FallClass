VALUES = [100, 50, 25, 10, 5, 1]


def ff(s, c, p):
    """Make change for a price c and a payment p, both in cents."""
    if c < 0:
        raise ValueError("Price must be zero or more.")
    if p < c:
        raise ValueError("Payment is less than the price.")
    return f(s, p - c)


def f(s, c):
    """Break c cents into coins. Mode 1 uses the most, mode 2 the fewest."""
    if c < 0:
        raise ValueError("Change must be zero or more.")
    if s == 1:
        return [0, 0, 0, 0, 0, c]
    if s != 2:
        return []

    tender = []
    for value in VALUES:
        tender.append(c // value)
        c = c % value
    return tender


if __name__ == "__main__":
    price = 150
    payment = 500
    print("Coin order: dollar, half dollar, quarter, dime, nickel, penny")
    print("Change: $" + format((payment - price) / 100, ".2f"))
    print("Most coins:", ff(1, price, payment))
    print("Fewest coins:", ff(2, price, payment))
