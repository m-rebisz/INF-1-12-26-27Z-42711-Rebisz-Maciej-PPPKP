import math

def get_type_name(value):
    return type(value)

def to_int(value):
    return int(value)

def to_float(value):
    return float(value)

def to_str(value):
    return str(value)

def to_bool(value):
    return bool(value)

def is_integer(value):
    if (value == False or value == True): return False
    try:
        int(value)
        return True
    except ValueError:
        return False
    
def is_float(value):
    float(value)

def true_division_type(a, b):
    return "float"

def floor_division_type(a, b):
    return get_type_name(a / b)    

def truncate(value):
    return int(value)

def sum_of_tenths():
    return 0.1 + 0.2

def repeat(text, times):
    original_text = text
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
    return str(chars)

def round_value(value):
    return round(value)

def mixed_sum_type(a, b):
    return get_type_name(a + b)

def is_nan(value):
    return value == float("nan")

def concat_str_int(text, number):
    return text + number

def from_bytes(data):
    return data.decode("UTF-8")

def aliased_lists():
    list = [1]
    list = [2]
    return list

def to_int_with_base(text, base):
    return int(text, base)
    
def int_representations(value):
    tuple = ("0b" + bin(value), "0o" + oct(value) + "0x" + hex(value))
    return tuple 

def complex_parts(value):
    tuple = (value.real, value.imag, value.conjugate, abs(value))
    return tuple

def make_range(start, stop, step):
    return range(start, stop, step)

def make_single_tuple(value):
    return (value, )

def to_bytearray(text):
    return bytearray(text)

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
    tuple = (1, 2, 3)
    var = 5
    tuple[0] = get_type_name(var)
    var = "five"
    tuple[1] = get_type_name(var)
    var = None
    tuple[2] = get_type_name(var)
    return tuple

def to_set(values):
    # Return set(values). A set keeps only unique, hashable elements and has no order.
    pass


def to_dict(pairs):
    # Return dict(pairs) from (key, value) pairs. Keys are unique (the last value wins),
    # must be hashable, and the dict keeps insertion order.
    pass


def to_tuple(values):
    # Return tuple(values) - the immutable counterpart of list(values).
    pass


def to_memoryview(data):
    # Return memoryview(data) - a view of the same bytes buffer, without copying.
    # Writing through a view of a bytearray changes the bytearray; a view of bytes is read-only.
    pass


def rebound_int():
    # Assign 5 to a, bind b to a, then do b += 1. Return a.
    # int is immutable, so += makes b point to a new object and a stays 5 (compare aliased_lists).
    pass


def shallow_copied_nested():
    # Start with [[1]], make a copy, append 2 to the inner list through the copy.
    # Return the original - copy() is shallow, so the inner list is shared (compare copied_lists).
    pass
