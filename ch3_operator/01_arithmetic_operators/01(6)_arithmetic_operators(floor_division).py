# ========================================
# Python Arithmetic Operators
# ========================================

# ========================================
# 6. Floor Division (//)
# ========================================
# Quotient Floor
# Divisor != 0, 0.0, -0.0
# if Dividend = 0, 0.0, - 0.0, Quotient = 0, 0.0, -0.0

a = 1 // 2  # int / int
b = 1 // -2  # int / int
c = -1 // 2  # int / int
d = -1 // -2  # int / int

e = 1 // 2.0  # int / float
f = 1 // -2.0  # int / float
g = -1 // 2.0  # int / float
h = -1 // -2.0  # int / float

i = 1.0 // 2  # float / int
j = 1.0 // -2  # float / int
k = -1.0 // 2  # float / int
l = -1.0 // -2  # float / int

m = 1.0 // 2.0  # float / float
n = 1.0 // -2.0  # float / float
o = 1.0 // -2.0  # float / float
p = -1.0 // -2.0  # float / float

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))

print(e)
print(f)
print(g)
print(h)

print(type(e))
print(type(f))
print(type(g))
print(type(h))

print(i)
print(j)
print(k)
print(l)

print(type(i))
print(type(j))
print(type(k))
print(type(l))

print(m)
print(n)
print(o)
print(p)

print(type(m))
print(type(n))
print(type(o))
print(type(p))

# ========================================
# Round, Floor, Ceil, and Truncation
# ========================================
# round(Number, nDigits)
# math.floor(Number)
# math.ceil(Number)
# math.trunc(Number)

import math

q = 3.26

print(round(q))
print(round(q, 1))
print(math.floor(q))
print(math.ceil(q))
print(math.trunc(q))
