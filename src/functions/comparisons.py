def is_equal(a, b):
    return a == b


def is_greater(a, b):
    return a > b


def is_less(a, b):
    return a < b


def is_between(value, lower, upper):
    return (value >= lower and value <= upper)


def compare(a, b):
    if a < b: return "less"
    if a > b: return "greater"
    if a == b: return "equal"


def are_all_equal(values):
    if (len(values) < 1): return True
    first = values[0]
    for num in values[1:]:
        if num != first: return False
    return True 



def max_of_three(a, b, c):
    max = a
    if b > max: max = b
    if c > max: max = c
    return max
