def add(a, b):
    """Return the sum of two validated numeric values rounded to 2 decimal places."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return round(a + b, 2)
