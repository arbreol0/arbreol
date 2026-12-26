# ========================================
# Python Frozenset Data Type
# ========================================

# ========================================
# 1. Frozenset
# ========================================
# Unordered, Unique, Hashable, Heterogeneous, Immutable

# Frozenset Literal
# frozenset(Iterable)

s = frozenset()
s = frozenset("Hello! Python")

print(s)

# frozenset Class and Object & Instance

print(type(s))

# ========================================
# 2. Frozenset Operators
# ========================================
# Union Operator (|)

A = frozenset({1, 2, 3})
B = frozenset({4, 5, 6})

C = A | B
D = A.union(B)

print(C)
print(D)

# Intersection Operator (&)

E = frozenset({1, 2, 3, 4, 5, 6})
F = frozenset({4, 5, 6})

G = E & F
H = E.intersection(F)

print(G)
print(H)

# Difference Operator (-)

I = frozenset({1, 2, 3, 4, 5, 6})
J = frozenset({4, 5, 6})

K = I - J
L = I.difference(J)

print(K)
print(L)

# Symmetric Difference (^)

M = frozenset({1, 3, 5, 7, 8, 9})
N = frozenset({2, 4, 6, 7, 8, 9})

O = M ^ N
P = M.symmetric_difference(N)

print(O)
print(P)

# Subset (<=, <)

Q = frozenset({1, 2, 3, 4, 5, 6})
R = frozenset({1, 2, 3})

print(R <= Q)
print(R < Q)

# Superset ( >=, >)

S = frozenset({1, 2, 3, 4, 5, 6})
T = frozenset({1, 2, 3})

print(R >= Q)
print(R > Q)

# ========================================
# 6. Frozenset Relationship
# ========================================
# frozenset_a.isdisjoint(frozenset_b)
# frozenset_a.issubset(frozenset_b))
# frozenset_a.issuperset(frozenset_b)

# ========================================
# 6. Frozenset Copying
# ========================================
# Assignment
# copy = frozenset

