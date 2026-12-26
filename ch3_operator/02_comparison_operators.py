# ========================================
# Python Comparison Operators
# ========================================

# ========================================
# 1. Number Comparison (==, !=, >, <, >=, <=)
# ========================================
# Equal to (==)
a = (1 == 1)  # int == int
b = (1 == 1.0)  # int == float
c = (1.0 == 1.0)  # float == float

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))

# Not Equal to (!=)
d = (1 != 1)  # int != int
e = (1 != 1.0)  # int != float
f = (1.0 != 1.0)  # float != float

print(d)
print(e)
print(f)

print(type(d))
print(type(e))
print(type(f))

# Greater than (>)
g = (1 > 1)  # int > int
h = (1 > 1.0)  # int > float
i = (1.0 > 1.0)  # float > float

print(g)
print(h)
print(i)

print(type(g))
print(type(h))
print(type(i))

# Less than (<)
j = (1 < 1)  # int < int
k = (1 < 1.0)  # int < float
l = (1.0 < 1.0)  # float < float

print(j)
print(k)
print(l)

print(type(j))
print(type(k))
print(type(l))

# Greater than and Equal to (>=)
m = (1 >= 1)  # int >= int
n = (1 >= 1.0)  # int >= float
o = (1.0 >= 1.0)  # float >= float

print(m)
print(n)
print(o)

print(type(m))
print(type(n))
print(type(o))

# Less than and Equal to (<=)
p = (1 <= 1)  # int <= int
q = (1 <= 1.0)  # int <= float
r = (1.0 <= 1.0)  # float <= float

print(p)
print(q)
print(r)

print(type(p))
print(type(q))
print(type(r))

# ========================================
# 1. String Comparison (==, !=, >, <, >=, <=)
# ========================================
# Unicode Point Comparison, Lexicographical Comparison

# Example

a = 'Python'
b = 'python'

# Equal to (==)
print(a == a)
print(type(a == a))

# Not Equal to (!=)
print(a != a)
print(type(a != a))

# Greater than (>)
print(a > b)
print(type(a > b))

# Less than (<)
print(a < b)
print(type(a < b))

# Greater than and Equal to (>=)
print(a >= b)
print(type(a >= b))

# Less than and Equal to (<=)
print(a <= b)
print(type(a <= b))
