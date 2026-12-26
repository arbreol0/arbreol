# ========================================
# Python Bitwise Operators
# ========================================

x = 326
y = 302

print(bin(x))
print(bin(y))

# AND (&)
a = x & y

print(bin(a))

# OR (|)
b = x | y

print(bin(b))

# XOR (^)
c = x ^ y

print(bin(c))

# NOT (~)
# ~x = -(x + 1)
c = ~x
d = ~y

print(c)
print(d)

print(bin(c))
print(bin(d))

# Left Shift (<<)
# x << n = x * 2^n
e = x << 2

print(bin(e))

# Right Shift (>>)
# x >> n = x * 2^(-n)
f = x >> 2

print(bin(f))
