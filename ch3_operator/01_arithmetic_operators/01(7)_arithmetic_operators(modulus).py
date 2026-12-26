# ========================================
# Python Arithmetic Operators
# ========================================

# ========================================
# 7. Modulus (%)
# ========================================
# The Remainder follows the sign of the Divisor.
# Divisor != 0, 0.0, -0.0
# if Dividend = 0, 0.0, - 0.0, Quotient = 0, 0.0, -0.0

a = 32 % 6  # int % int
b = 32 % -6  # int % int
c = -32 % 6  # int % int
d = -32 % -6  # int % int

e = 32 % 6.0  # int % float
f = 32 % -6.0  # int % float
g = -32 % 6.0  # int % float
h = -32 % -6.0  # int % float

i = 32.0 % 6  # float % int
j = 32.0 % -6  # float % int
k = -32.0 % 6  # float % int
l = -32.0 % -6  # float % int

m = 32.0 % 6.0  # float % float
n = 32.0 % -6.0  # float % float
o = -32.0 % 6.0  # float % float
p = -32.0 % -6.0  # float % float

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
