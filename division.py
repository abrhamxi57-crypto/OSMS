def div(a, b):
    if b == 0:
        raise ZeroDivisionError("The denominator cannot be zero.")
    return round(a / b, 2)

print(div(10, 5))