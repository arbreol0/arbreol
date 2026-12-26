# ========================================
# Python Number Data Type
# ========================================

# ========================================
# 1. Integer
# ========================================
# Arbitrary Precision Integer

# Integer Literal
# Integer

a = 1  # Positive Integer(Natural Number)
b = 0  # Zero
c = -1  # Negative Integer

print(a)
print(b)
print(c)

# int Class and Object & Instance
print(type(a))
print(isinstance(a, int))

# ========================================
# 2. Octal and Hexadecimal
# ========================================
# Octal Literal
d = 0o10  # 0o
e = -0O10  # 0O

print(d)
print(e)

# Hexadecimal Literal
f = 0x10  # 0x
g = -0X10  # 0X

print(f)
print(g)

# ========================================
# 3. Rational Number
# ========================================
# IEEE 754 Double Precision: 1 Sign bit + 11 Exponent bits + 52 Fraction bits

# Rational Number Literal
# Decimal
# Scientific Notation
# Rational Number with Division Operator

h = 1.2  # Positive Decimal
i = 0.0  # Positive Zero
j = -0.0  # Negative Zero
k = -3.4  # Negative Decimal

l = 3.26E10  # Scientific Notation with E
m = -3.26e-10  # Scientific Notation with e

print(h)
print(i)
print(j)
print(k)

print(l)
print(m)

# float Class and Object & Instance
print(type(h))
print(isinstance(h, float))

# Positive Zero: Sign = 0, Exponent = All 0s, Fraction = All 0s
# Negative Zero: Sign = 1, Exponent = All 0s, Fraction = All 0s

# Positive Subnormal: Sign = 0, Exponent = All 0s, Fraction != All 0s
# Negative Subnormal: Sign = 1, Exponent = All 0s, Fraction != All 0s
# (-1)^Sign × 0.Fraction × 2^(-1022)

# Normal
# (-1)^Sign × 1.Fraction × 2^(Exponent - Bias), Bias = 1023

# Positive Infinity: Sign = 0, Exponent = All 1s, Fraction = All 0s
# Negative Infinity: Sign = 1, Exponent = All 1s, Fraction = All 0s

import math

print(math.inf)
print(-math.inf)

print(type(math.inf))
print(type(-math.inf))

# Overflow & Underflow

# NaN: Sign = 0 or 1, Exponent = All 1s, Fraction != All 0s

# ========================================
# 4. Irrational Number
# ========================================

import math

n = math.sqrt(4)  # Square Root
o = math.sqrt(4.0)  # Square Root
p = 8 ** 1 / 3  # nth Root
q = math.pi
r = math.e

print(n)
print(o)
print(p)
print(q)
print(r)

print(type(n))
print(type(o))
print(type(p))
print(type(q))
print(type(r))

# ========================================
# 5. Complex
# ========================================
# Complex Literal
# a(Real Part) + b(Imaginary Part)j

s = 1 + 2j
t = 1.0 + 2.0j

print(s)  # Complex
print(s.real)  # Real Part
print(s.imag)  # Imaginary Part
print(s.conjugate())  # Complex Conjugate

print(t)  # Complex
print(t.real)  # Real Part
print(t.imag)  # Imaginary Part
print(t.conjugate())  # Complex Conjugate

# complex Class and Object & Instance
print(type(s))
print(isinstance(s, complex))

print(type(s.real))
print(type(s.imag))

print(type(t))
print(isinstance(t, complex))

print(type(t.real))
print(type(t.imag))

# ========================================
# Decimal
# ========================================
# Decimal = Terminating Decimal + Nonterminating Decimal(Repeating Decimal +
# Nonrepeating Decimal)
# Rational Number = Terminating Decimal + Repeating Decimal
# Irrational Number = Non-repeating Decimal
