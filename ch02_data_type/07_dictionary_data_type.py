# ========================================
# Python Dictionary Data Type
# ========================================

# ========================================
# 1. Dictionary
# ========================================
# Ordered, Key-Value Pair, Heterogeneous, Mutable
# Key(Immutable, Unique, Hashable), Value(Mutable, Duplicates)

# Dictionary Literal
# (Key1: Value1, Key2: Value2: Key3: Value3, ...)
# dict(Key1=Value1, Key1=Value1, ...)  # Only String Key
# dict(Dictionary)
# dict(zip(Iterable, Iterable))  # Until Matched
# dict([[Key1, Value1], [Key2, Value2], [Key3, Value3], ...])   # List of List
# dict([(Key1, Value1), (Key2, Value2), (Key3, Value3), ...])  # List of Tuple
# dict(([Key1, Value1], [Key2, Value2], [Key3, Value3], ...))  # Tuple of List
# dict(((Key1, Value1), (Key2, Value2), (Key3, Value3), ...))  # Tuple of Tuple
# dict.fromkeys(Iterable, Default)

dictionary = dict(a=1, b=2, c=3)
dictionary = dict(dictionary)
dictionary = dict([["a", 1], ["b", 2], ["c", 3]])
dictionary = dict([("a", 1), ("b", 2), ("c", 3)])
dictionary = dict((["a", 1], ["b", 2], ["c", 3]))
dictionary = dict((("a", 1), ("b", 2), ("c", 3)))
dictionary = dict(zip(dictionary.keys(), dictionary.values()))

print(dictionary)

# dict Class and Object & Instance

print(type(dictionary))

# ========================================
# 2. Dictionary Accessing
# ========================================

dictionary = dict(a=1, b=2, c=3)

# Dictionary Value Accessing with Dictionary Key
print(dictionary["a"])
print(dictionary["b"])
print(dictionary["c"])

print(type(dictionary["a"]))
print(type(dictionary["b"]))
print(type(dictionary["c"]))

# Dictionary Value Accessing with Dictionary Value by get()
print(dictionary.get("a"))
print(dictionary.get("b"))
print(dictionary.get("c"))

print(type(dictionary.get("a")))
print(type(dictionary.get("b")))
print(type(dictionary.get("c")))

# ========================================
# 3. Dictionary Modification
# ========================================
# dictionary[Key] = Element
# dictionary.update({Key: Value})

# ========================================
# 4. Dictionary Addition
# ========================================
# dictionary[Key] = Element
# dictionary.update({Key1: Value1, Key2: Value2})
# dictionary.update(Key1=Value1, Key1=Value2)
# dictionary.update(Dictionary)
# dictionary.update(zip(Iterable, Iterable))
# dictionary.update([[Key1, Value1], [Key2, Value2], ...])
# dictionary.update([(Key1, Value1), (Key2, Value2], ...))
# dictionary.update(([Key1, Value1], [Key2, Value2], ...))
# dictionary.update(((Key1, Value1), (Key2, Value2], ...))
# dictionary.setdefault(Key, Default)

# ========================================
# 5. Dictionary Removal
# ========================================
# list.remove(Element)
# dictionary.pop()
# dictionary.pop(Key, Default)
# dictionary.popitem()
# dictionary.clear()

# del dictionary[Key]
# del dictionary

# ========================================
# 6. List Searching
# ========================================
# dictionary.keys()  # Return Dictionary View as List
# dictionary.values()  # Return Dictionary View as List
# dictionary.items()  # Return Dictionary View as List of Tuple

# list.index(Element, start, end)
# list.count(Element)

# ========================================
# 7. List Sorting & Reversing
# ========================================
# list.sort()
# list.sort(reverse=True)
# list.sort(key=function)
# list.reverse()

# ========================================
# 8. Dictionary Copying
# ========================================
# Assignment
# copy = dictionary

# Shallow Copy
# copy = dictionary.copy()
# copy = dict(dictionary)

# Deep copy
# import copy as cp
# copy = cp.deepcopy(list)