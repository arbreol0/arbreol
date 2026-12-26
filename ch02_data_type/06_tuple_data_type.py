# ========================================
# Python Tuple Data Type
# ========================================

# ========================================
# 1. Tuple
# ========================================
# Ordered, Indexed, Duplicates, Heterogeneous, Immutable

# Tuple Literal
# ()
# tuple(Iterable)

tuple1 = ()
tuple2 = (1, 2, 3)
tuple3 = ("apple",)
tuple4 = ("Python", 3.9)

print(tuple1)
print(tuple2)
print(tuple3)
print(tuple4)

# list Class and Object & Instance

print(type(tuple1))
print(type(tuple2))
print(type(tuple3))
print(type(tuple4))

# ========================================
# 2. Tuple Indexing
# ========================================

tuple = ("H", "e", "l", "l", "o", "!", " ", "P", "y", "t", "h", "o", "n")

# Positive Indexing
print(tuple[0])
print(tuple[1])
print(tuple[2])
print(tuple[3])
print(tuple[4])
print(tuple[5])

print(type(tuple[0]))
print(type(tuple[1]))
print(type(tuple[2]))
print(type(tuple[3]))
print(type(tuple[4]))
print(type(tuple[5]))

# Negative Indexing
print(tuple[-1])
print(tuple[-2])
print(tuple[-3])
print(tuple[-4])
print(tuple[-5])
print(tuple[-6])

print(type(tuple[-1]))
print(type(tuple[-2]))
print(type(tuple[-3]))
print(type(tuple[-4]))
print(type(tuple[-5]))
print(type(tuple[-6]))

# ========================================
# 3. Tuple Slicing
# ========================================
# Tuple[start:end:step]
# end is not contained
# start and end can be either Positive Index or Negative Index

tuple = ("H", "e", "l", "l", "o", "!", " ", "P", "y", "t", "h", "o", "n")

# Forward without step
print(tuple[0:13])
print(tuple[0:6])
print(tuple[:6])
print(tuple[7:13])
print(tuple[7:])

print(type(tuple[0:13]))
print(type(tuple[0:6]))
print(type(tuple[:6]))
print(type(tuple[7:13]))
print(type(tuple[7:]))

# Forward with step
print(tuple[::1])
print(tuple[0:6:1])
print(tuple[0:-7:1])
print(tuple[-13:6:1])
print(tuple[-13:-7:1])

print(type(tuple[::1]))
print(type(tuple[0:6:1]))
print(type(tuple[0:-7:1]))
print(type(tuple[-13:6:1]))
print(type(tuple[-13:-7:1]))

# Backward with step
print(tuple[::-1])
print(tuple[13:6:-1])
print(tuple[13:-7:-1])
print(tuple[-1:6:-1])
print(tuple[-1:-7:-1])

print(type(tuple[::-1]))
print(type(tuple[13:6:-1]))
print(type(tuple[13:-7:-1]))
print(type(tuple[-1:6:-1]))
print(type(tuple[-1:-7:-1]))

# ========================================
# 4. Tuple Concatenation & Repetition
# ========================================
# Tuple Concatenation

tuple1 = ("H", "e", "l", "l", "o", "!", " ")
tuple2 = ("P", "y", "t", "h", "o", "n")

tuple = tuple1 + tuple2

print(tuple)
print(type(tuple))

# Tuple Repetition

tuple = ("P", "y", "t", "h", "o", "n")

tuple = tuple * 3

print(tuple)
print(type(tuple))

# ========================================
# 5. Tuple Searching
# ========================================
# Tuple.index(Element, start, stop)
# Tuple.count(Element)

# ========================================
# 6. Tuple Copying
# ========================================
# Assignment
# copy = Tuple

# Shallow Copy
# copy = Tuple[start:stop:step]

# Deep copy
# import copy as cp
# copy = cp.deepcopy(Tuple)
