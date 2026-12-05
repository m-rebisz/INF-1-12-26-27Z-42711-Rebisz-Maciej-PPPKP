class Comparator:
    def is_equal(self, a, b):
        return a == b

    def is_greater(self, a, b):
        return a > b

    def is_less(self, a, b):
        return a < b

    def is_between(self, value, lower, upper):
        return (value >= lower and value <= upper)

    def compare(self, a, b):
        if a < b: return "less"
        if a > b: return "greater"
        if a == b: return "equal"

    def are_all_equal(self, values):
        if (len(values) < 1): return True
        first = values[0]
        for num in values[1:]:
            if num != first: return False
        return True 

    def max_of_three(self, a, b, c):
        max = a
        if b > max: max = b
        if c > max: max = c
        return max
