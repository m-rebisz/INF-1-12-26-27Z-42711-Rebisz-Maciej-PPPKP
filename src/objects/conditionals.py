class Classifier:
    def sign(self, value):
        if value < 0: return -1
        if value == 0: return 0
        if value > 0: return 1
        
    def absolute_value(self, value):
        return abs(value)

    def max_of_two(self, a, b):
        if a >= b: return a
        else: return b

    def grade(self, score):
        if score >= 90: return "A"
        elif score >= 80: return "B"
        elif score >= 70: return "C"
        elif score >= 60: return "D"
        else: return "F"

    def fizz_buzz(self, value):
        if value % 3 == 0 and value % 5 == 0: return "FizzBuzz"
        elif value % 3 == 0: return "Fizz"
        elif value % 5 == 0: return "Buzz"
        else: return value

    def classify_temperature(self, temperature):
        if temperature < 15: return "cold"
        elif temperature >= 15 and temperature < 25: return "warm"
        elif temperature >= 25: return "hot"

    def clamp_to_limit(self, value, limit):
        if (value > limit): value = limit
        return value

    def is_leap_year(self, year):
        return year % 4 == 0 and not (year % 100 == 0 and not year % 400 == 0)

    def ticket_price(self, age, is_student):
        if age < 18: return 5
        else: 
            if is_student:
                return 10
            return 20

    def http_status(self, code):
        match (code):
            case 200: return "OK"
            case 404: return "Not Found"
            case 500 | 502 | 503: return "Server Error"
            case c if code in range(400, 499 + 1): return "Client Error"
            case _: return "Unknown"
