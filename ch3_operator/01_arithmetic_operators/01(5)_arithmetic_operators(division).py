# ========================================
# Python Arithmetic Operators
# ========================================

# ========================================
# 5. Division (/)
# ========================================
# Dividend = Divisor * Quotient + Remainder
# Divisor != 0, 0.0, -0.0
# if Dividend = 0, 0.0, - 0.0, Quotient = 0, 0.0, -0.0

a = 1 / 2  # int / int
b = 1 / 2.0  # int / float
c = 1.0 / 2  # float / int
d = 1.0 / 2.0  # float / float

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))

# Division with Infinity

import math

e = 1 / math.inf
f = 1 / -math.inf
g = 0 / math.inf
h = 0 / -math.inf
i = -1 / math.inf
j = -1 / -math.inf

k = 1.0 / math.inf
l = 1.0 / -math.inf
m = 0.0 / math.inf
n = 0.0 / -math.inf
o = -0.0 / math.inf
p = -0.0 / -math.inf
q = -1.0 / math.inf
r = -1.0 / -math.inf

print(e)
print(f)
print(g)
print(h)
print(i)
print(j)

print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))

print(k)
print(l)
print(m)
print(n)
print(o)
print(p)
print(q)
print(r)

print(type(k))
print(type(l))
print(type(m))
print(type(n))
print(type(o))
print(type(p))
print(type(q))
print(type(r))
