# ========================================
# Python List Data Type
# ========================================

# ========================================
# 1. List
# ========================================
# Ordered, Indexed, Duplicates, Heterogeneous, Mutable

# List Literal
# []
# list(Iterable)

list1 = []
list2 = [1, 2, 3]
list3 = ["apple", "banana"]
list4 = ["Python", 3.9]

print(list1)
print(list2)
print(list3)
print(list4)

# list Class and Object & Instance

print(type(list1))
print(type(list2))
print(type(list3))
print(type(list4))


# ========================================
# 2. List Indexing
# ========================================

list = ["H", "e", "l", "l", "o", "!", " ", "P", "y", "t", "h", "o", "n"]

# Positive Indexing
print(list[0])
print(list[1])
print(list[2])
print(list[3])
print(list[4])
print(list[5])

print(type(list[0]))
print(type(list[1]))
print(type(list[2]))
print(type(list[3]))
print(type(list[4]))
print(type(list[5]))

# Negative Indexing
print(list[-1])
print(list[-2])
print(list[-3])
print(list[-4])
print(list[-5])
print(list[-6])

print(type(list[-1]))
print(type(list[-2]))
print(type(list[-3]))
print(type(list[-4]))
print(type(list[-5]))
print(type(list[-6]))

# ========================================
# 3. List Slicing
# ========================================
# List[start:end:step]
# end is not contained
# start and end can be either Positive Index or Negative Index

list = ["H", "e", "l", "l", "o", "!", " ", "P", "y", "t", "h", "o", "n"]

# Forward without step
print(list[0:13])
print(list[0:6])
print(list[:6])
print(list[7:13])
print(list[7:])

print(type(list[0:13]))
print(type(list[0:6]))
print(type(list[:6]))
print(type(list[7:13]))
print(type(list[7:]))

# Forward with step
print(list[::1])
print(list[0:6:1])
print(list[0:-7:1])
print(list[-13:6:1])
print(list[-13:-7:1])

print(type(list[::1]))
print(type(list[0:6:1]))
print(type(list[0:-7:1]))
print(type(list[-13:6:1]))
print(type(list[-13:-7:1]))

# Backward with step
print(list[::-1])
print(list[13:6:-1])
print(list[13:-7:-1])
print(list[-1:6:-1])
print(list[-1:-7:-1])

print(type(list[::-1]))
print(type(list[13:6:-1]))
print(type(list[13:-7:-1]))
print(type(list[-1:6:-1]))
print(type(list[-1:-7:-1]))

# ========================================
# 4. List Concatenation & Repetition
# ========================================
# List Concatenation

list1 = ["H", "e", "l", "l", "o", "!", " "]
list2 = ["P", "y", "t", "h", "o", "n"]

list = list1 + list2

print(list)
print(type(list))

# String Repetition

list = ["P", "y", "t", "h", "o", "n"]

list= list * 3

print(list)
print(type(list))

# ========================================
# 5. List Modification
# ========================================
# list[Index] = x
# list[start:stop] = Iterable

# ========================================
# 6. List Addition
# ========================================
# list.append(Element)
# list.extend(Iterable)
# list.insert(Index, Element)

# ========================================
# 7. List Removal
# ========================================
# list.remove(Element)
# list.pop()
# list.pop(i)
# list.clear()

# del list[i]
# del list[start:stop]
# del list

# ========================================
# 8. List Searching
# ========================================
# list.index(Element, start, end)
# list.count(Element)

# ========================================
# 9. List Sorting & Reversing
# ========================================
# list.sort()
# list.sort(reverse=True)
# list.sort(key=function)
# list.reverse()

# ========================================
# 10. List Copying
# ========================================
# Assignment
# copy = list

# Shallow Copy
# copy = list.copy()
# copy = list(List)
# copy = list[start:stop:step]

# Deep copy
# import copy as cp
# copy = cp.deepcopy(list)






