# ========================================
# Python Boolean Data Type
# ========================================

# ========================================
# 1. Boolean
# ========================================
# Boolean Literal
# True, False

a = True
b = False

print(a)
print(b)

# bool Class and Object & Instance
print(type(a))
print(isinstance(a, bool))

print(type(b))
print(isinstance(b, bool))

# bool and int relationship
# True = 1, False = 0

c = True + 1  # Addition
d = False + 0  # Addition
e = True - 1  # Substraction
f = False - 0  # Substraction
g = True * 1  # Multiplication
h = False * 0  # Multiplication
i = (True == 1)  # Equal to
j = (False == 0)  # Equal to
k = (True != 1)  # Not Equal to
l = (False != 0)  # Not Equal to
m = (True > 1)  # Greater than
n = (False > 0)  # Greater than
o = (True < 1)  # Less than
p = (False < 0)  # Less than
q = (True >= 1)  # Greater than and Equal to
r = (False >= 0)  # Greater than and Equal to
s = (True <= 1)  # Less than and Equal to
t = (False <= 0)  # Less than and Equal to

print(c)
print(d)
print(e)
print(f)
print(g)
print(h)
print(i)
print(j)
print(k)
print(l)
print(m)
print(n)
print(o)
print(p)
print(q)
print(r)
print(s)
print(t)

print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))
print(type(l))
print(type(m))
print(type(n))
print(type(o))
print(type(p))
print(type(q))
print(type(r))
print(type(s))
print(type(t))

# bool Operation
print(bool(1))  # Number
print(bool(0))  # 0, 0.0, -0.0, 0.0 +0.0j
print(bool("String"))  # String
print(bool(""))  # String
print(bool([1, 2, 3]))  # List
print(bool([]))  # List
print(bool((1, 2, 3)))  # Tuple
print(bool(()))  # Tuple
print(bool({"a": 1, "b": 2, "c": 3}))  # Dictionary
print(bool({}))  # Dictionary
print(bool({1, 2, 3}))  # Set
print(bool(set()))  # Set
print(bool(frozenset({1, 2, 3})))  # Frozen Set
print(bool(frozenset()))  # Frozen Set
