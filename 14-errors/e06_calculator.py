def divide(left, right):
    try:
        a, b = float(left), float(right)
    except ValueError:
        return "invalid number"
    try:
        return a / b
    except ZeroDivisionError:
        return "zero divisor"
print(divide("8", "2"))
print(divide("abc", "2"))
print(divide("8", "0"))