# ========================================
# Python Arithmetic Operators
# ========================================

# ========================================
# 4. Exponentiation (**)
# ========================================
# Power(y) = Base(x) ** Exponent(n)

# Natural Number Exponent (x^n)
# x ∈ ℝ, n ∈ ℕ

a = 3 ** 26  # int ** int
b = 3 ** 26.0  # int ** float
c = 3.0 ** 26  # float ** int
d = 3.0 ** 26.0  # float ** float

print(a)
print(b)
print(c)
print(d)

print(type(a))
print(type(b))
print(type(c))
print(type(d))

# Zero Exponent (x^0 = 1)
# x ∈ ℝ\{0}, n = 0

e = 3 ** 0  # int ** int
f = 3 ** 0.0  # int ** float
g = 3.0 ** 0  # float ** int
h = 3.0 ** 0.0  # float ** float

print(e)
print(f)
print(g)
print(h)

print(type(e))
print(type(f))
print(type(g))
print(type(h))

# Integer Exponent (x^-n = 1/x^n)
# x ∈ ℝ\{0}, n ∈ ℤ

i = 3 ** -26  # int ** int
j = 3 ** -26.0  # int ** float
k = 3.0 ** -26  # float ** int
l = 3.0 ** -26.0  # float ** float

print(i)
print(j)
print(k)
print(l)

print(type(i))
print(type(j))
print(type(k))
print(type(l))

# Rational Number Exponent (x^(a/b) = (b-th Root of x)^a)
# if a is Natural Number and b is Even, x ∈ ℝ+, n ∈ ℚ
# if a is not Natural Number and b is Even, x ∈ ℝ+\{0}, n ∈ ℚ
# if a is Natural Number and b is Odd, x ∈ ℝ, n ∈ ℚ
# if a is not Natural Number and b is Odd, x ∈ ℝ\{0}, n ∈ ℚ

# Real Number Exponent
# x ∈ ℝ+, n ∈ ℝ
