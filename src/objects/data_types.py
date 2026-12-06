import math

class TypeConverter:
    def get_type_name(self, value):
        return type(value).__name__

    def to_int(self, value):
        return int(value)

    def to_float(self, value):
        return float(value)

    def to_str(self, value):
        return str(value)

    def to_bool(self, value):
        return bool(value)
    
    def is_integer(self, value):
        return isinstance(value, int) and not isinstance(value, bool)

    def is_float(self, value):
        return isinstance(value, float)

    def true_division_type(self, a, b):
        return "float"

    def floor_division_type(self, a, b):
        return self.get_type_name(a // b)

    def truncate(self, value):
        return int(value)

    def sum_of_tenths(self):
        return 0.1 + 0.2

    def repeat(self, text, times):
        original_text = text
        if (len(original_text) < 1 or times < 1): return ""
        for i in range(0, times - 1):
            text += original_text
        return text

    def to_bytes(self, text):
        return text.encode("UTF-8")

    def is_none(self, value):
        return value == None

    def add_one(self, value):
        return value + 1

    def append_item(self, items, item):
        items.append(item)
        return None

    def try_assign_string_index(self, text):
        text[0] = "J"

    def try_assign_tuple_index(self, items):
        items[0] = 0

    def to_char(self, code):
        return chr(code)

    def to_code(self, char):
        return ord(char)

    def to_list(self, text):
        return list(text)

    def join_chars(self, chars):
        return ''.join(chars)

    def round_value(self, value):
        return round(value)

    def mixed_sum_type(self, a, b):
        return self.get_type_name(a + b)

    def is_nan(self, value):
        try:
            return math.isnan(value)
        except TypeError:
            return False

    def concat_str_int(self, text, number):
        return text + number

    def from_bytes(self, data):
        return data.decode("UTF-8")

    def aliased_lists(self):
        a = [1]
        b = a
        b.append(2)
        return a

    def to_int_with_base(self, text, base):
        return int(text, base)

    def int_representations(self, value):
        tuple = (bin(value), oct(value), hex(value))
        return tuple 

    def complex_parts(self, value):
        tuple = (value.real, value.imag, value.conjugate(), abs(value))
        return tuple

    def make_range(self, start, stop, step):
        return range(start, stop, step)

    def make_single_tuple(self, value):
        return (value, )

    def to_bytearray(self, text):
        return bytearray(text, "utf-8")

    def is_hashable(self, value):
        try:
            hash(value)
            return True
        except TypeError:
            return False

    def try_add_to_frozenset(self, items, item):
        items.add(item)
        return items

    def is_close(self, a, b):
        return math.isclose(a, b)

    def append_inside_tuple(self, items, value):
        items[0].append(value)
        return items

    def copied_lists(self):
        list1 = [1]
        list2 = list1.copy().append(2)
        return list1

    def dynamic_types(self):
        tuple = ()
        var = 5
        tuple += (self.get_type_name(var), )
        var = "five"
        tuple += (self.get_type_name(var), )
        var = None
        tuple += (self.get_type_name(var), )
        return tuple

    def to_set(self, values):
        return set(values)

    def to_dict(self, pairs):
        return dict(pairs)

    def to_tuple(self, values):
        return tuple(values)

    def to_memoryview(self, data):
        return memoryview(data)

    def rebound_int(self):
        a = 5
        b = a
        b += 1
        return a

    def shallow_copied_nested(self):
        a = [[1]]
        b = a.copy()
        b[0].append(2)
        return a
