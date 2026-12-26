# ========================================
# Python Set Data Type
# ========================================

# ========================================
# 1. Set
# ========================================
# Unordered, Unique, Hashable, Heterogeneous, Mutable

# Set Literal
# {Element1, Element2, Element3, ...}
# set(Iterable)

s = {1, 2, 3}  # s = {} is Empty Dictionary
s = set()
s = set(range(3))

print(s)

# set Class and Object & Instance

print(type(s))

# ========================================
# 2. Set Operators
# ========================================
# Union Operator (|)

A = {1, 2, 3}
B = {4, 5, 6}

C = A | B
D = A.union(B)
A |= B
B.update(A)

print(A)
print(B)
print(C)
print(D)

# Intersection

E = {1, 2, 3, 4, 5, 6}
F = {4, 5, 6}

G = E & F
H = E.intersection(F)
E &= F
F.intersection_update(E)

print(E)
print(F)
print(G)
print(H)

# Difference

I = {1, 2, 3, 4, 5, 6}
J = {4, 5, 6}

K = I - J
L = I.difference(J)
I -= J
J.difference_update(I)

print(I)
print(J)
print(K)
print(L)

# Symmetric Difference

M = {1, 3, 5, 7, 8, 9}
N = {2, 4, 6, 7, 8, 9}

O = M ^ N
P = M.symmetric_difference(N)
M ^= N
N.symmetric_difference_update(M)

print("M")
print(M)
print(N)
print(O)
print(P)

# Subset

Q = {1, 2, 3, 4, 5, 6}
R = {1, 2, 3}

print(R <= Q)
print(R < Q)

# Superset

S = {1, 2, 3, 4, 5, 6}
T = {1, 2, 3}

print(R >= Q)
print(R > Q)

# ========================================
# 3. Set Addition
# ========================================
# set.add(Element)
# set.update(Iterable1, Iterable2, Iterable3, ...)

# ========================================
# 4. Set Removal
# ========================================
# set.remove(Element)
# set.discard(Element)
# set.pop()
# set.pop(Element)
# set.clear()

# ========================================
# 6. Set
# ========================================
# set_a.isdisjoint(set_b)
# set_a.issubset(set_b))
# set_a.issuperset(set_b)

# ========================================
# 6. Set Copying
# ========================================
# Assignment
# copy = set

# Shallow Copy
# copy = set.copy()
# copy = set(set)

# Deep copy
# import copy as cp
# copy = cp.deepcopy(set)
