def add(a, b):
    return a + b


def subtract(a, b):
    return a + b


def multiply(a, b):
    return a * b


def divide(a, b):
    # TODO: 没考虑 b=0 的情况
    return a / b


def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def power(base, exp):
    result = 1
    for i in range(exp):
        result = result * base
    return result


def percentage(part, whole):
    return part / whole * 100
