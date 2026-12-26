# ========================================
# Python Logical Operator
# ========================================

# ========================================
# 1. AND (and)
# ========================================
# AND Short Circuit

T = True
F = False

print(T and T)
print(T and F)
print(F and T)
print(F and F)

print(type(T and T))
print(type(T and F))
print(type(F and T))
print(type(F and F))

# ========================================
# 2. OR (or)
# ========================================
# OR Short Circuit

T = True
F = False

print(T or T)
print(T or F)
print(F or T)
print(F or F)

print(type(T or T))
print(type(T or F))
print(type(F or T))
print(type(F or F))

# ========================================
# 3. NOT Operator (not)
# ========================================

T = True
F = False

print(not T)
print(not F)

print(type(not T))
print(type(not F))

# ========================================
# 4. Falsy and Truthy
# ========================================

# AND
# If First Operand is Truthy, Returns Second Operand
# If First Operand is Falsy, Returns First Operand

print(1 and True)
print(1 and False)
print(0 and True)
print(0 and False)

# OR
# If First Operand is Truthy, Returns First Operand
# If First Operand is Falsy, Returns Second Operand

print(1 or True)
print(1 or False)
print(0 or True)
print(0 or False)

# NOT
# Always Returns Boolean

print(not 1)
print(not 0)

# Truthy
# Except Falsy

# Falsy
print(bool(0))  # Zero
print(bool(0.0))  # Positive Zero
print(bool(-0.0))  # Negative Zero
print(bool(0.0 + 0.0j))  # Complex
print(bool(""))  # String
print(bool([]))  # List
print(bool(()))  # Tuple
print(bool({}))  # Dictionary
print(bool(set()))  # Set
print(bool(frozenset()))  # Frozen Set
