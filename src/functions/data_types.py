import math

def get_type_name(value):
    return type(value).__name__

def to_int(value):
    return int(value)

def to_float(value):
    return float(value)

def to_str(value):
    return str(value)

def to_bool(value):
    return bool(value)

def is_integer(value):
    return isinstance(value, int) and not isinstance(value, bool)
    
def is_float(value):
    return isinstance(value, float)

def true_division_type(a, b):
    return "float"

def floor_division_type(a, b):
    return get_type_name(a // b)    

def truncate(value):
    return int(value)

def sum_of_tenths():
    return 0.1 + 0.2

def repeat(text, times):
    original_text = text
    if (len(original_text) < 1 or times < 1): return ""
    for i in range(0, times - 1):
        text += original_text
    return text

def to_bytes(text):
    return text.encode("UTF-8")

def is_none(value):
    return value == None

def add_one(value):
    return value + 1

def append_item(items, item):
    items.append(item)
    return None

def try_assign_string_index(text):
    text[0] = "J"

def try_assign_tuple_index(items):
    items[0] = 0

def to_char(code):
    return chr(code)

def to_code(char):
    return ord(char)

def to_list(text):
    return list(text)

def join_chars(chars):
    return ''.join(chars)

def round_value(value):
    return round(value)

def mixed_sum_type(a, b):
    return get_type_name(a + b)

def is_nan(value):
    try:
        return math.isnan(value)
    except TypeError:
        return False

def concat_str_int(text, number):
    return text + number

def from_bytes(data):
    return data.decode("UTF-8")

def aliased_lists():
    a = [1]
    b = a
    b.append(2)
    return a

def to_int_with_base(text, base):
    return int(text, base)
    
def int_representations(value):
    tuple = (bin(value), oct(value), hex(value))
    return tuple 

def complex_parts(value):
    tuple = (value.real, value.imag, value.conjugate(), abs(value))
    return tuple

def make_range(start, stop, step):
    return range(start, stop, step)

def make_single_tuple(value):
    return (value, )

def to_bytearray(text):
    return bytearray(text, "utf-8")

def is_hashable(value):
    try:
        hash(value)
        return True
    except TypeError:
        return False

def try_add_to_frozenset(items, item):
    items.add(item)
    return items

def is_close(a, b):
    return math.isclose(a, b)

def append_inside_tuple(items, value):
    items[0].append(value)
    return items

def copied_lists():
    # Start with [1], make a copy, append 2 to the copy.
    # Return the original list - a copy is a separate object, unlike an alias.
    list1 = [1]
    list2 = list1.copy().append(2)
    return list1

def dynamic_types():
    # Assign 5 to a variable, then "five", then None.
    # Return the tuple of type names it had after each assignment - one name can hold different types.
    tuple = ()
    var = 5
    tuple += (get_type_name(var), )
    var = "five"
    tuple += (get_type_name(var), )
    var = None
    tuple += (get_type_name(var), )
    return tuple

def to_set(values):
    return set(values)

def to_dict(pairs):
    return dict(pairs)

def to_tuple(values):
    return tuple(values)

def to_memoryview(data):
    return memoryview(data)

def rebound_int():
    # Assign 5 to a, bind b to a, then do b += 1. Return a.
    # int is immutable, so += makes b point to a new object and a stays 5 (compare aliased_lists).
    a = 5
    b = a
    b += 1
    return a

def shallow_copied_nested():
    # Start with [[1]], make a copy, append 2 to the inner list through the copy.
    # Return the original - copy() is shallow, so the inner list is shared (compare copied_lists).
    a = [[1]]
    b = a.copy()
    b[0].append(2)
    return a