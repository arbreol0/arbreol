# ========================================
# Python Iterable & Iterator
# ========================================

# ========================================
# Iterable
# ========================================
# String, List, Tuple, Dictionary, Set, Frozenset, Range

iterable1 = "Hello! Python"
iterable2 = [1, 2, 3]
iterable3 = (1, 2, 3)
iterable4 = {1, 2, 3}
iterable5 = frozenset({1, 2, 3})
iterable6 = {"a": 1, "b": 2, "c": 3}
iterable7 = range(0, 4)

# Range
# range(start, stop, step)
# stop is not contained

# Forward without step
range1 = range(5)
range2 = range(0, 5)

print(range1)
print(range2)

print(type(range1))
print(type(range2))

# Forward with step
range3 = range(0, 5, 1)

print(range3)
print(type(range3))

# Backward with step
range4 = range(5, 0, -1)

print(range4)
print(type(range4))


# ========================================
# Iterator
# ========================================
# iter(Iterable)
# Iterable.__iter__()

iterator1 = iter(iterable1)
iterator2 = iter(iterable2)
iterator3 = iter(iterable3)
iterator4 = iter(iterable4)
iterator5 = iter(iterable5)
iterator6 = iter(iterable6)
iterator7 = iter(iterable7)

print(iterator1)
print(iterator2)
print(iterator3)
print(iterator4)
print(iterator5)
print(iterator6)
print(iterator7)

print(type(iterator1))
print(type(iterator2))
print(type(iterator3))
print(type(iterator4))
print(type(iterator5))
print(type(iterator6))
print(type(iterator7))

# next(Iterator, Default)
# Iterator.__next__()

# ========================================
# Iterable Built-in Functions
# ========================================
# len(iterable)
# min(iterable, key=None, default=...)
# max(iterable, key=None, default=...)
# sum(iterable, start=0)
# sorted(iterable, key=None, reverse=False)  # return List
# reversed(iterable)  # return Iterator
# any(iterable)
# all(iterable)
# enumerate(iterable, start=0)


