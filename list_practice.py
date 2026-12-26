# ========================================
# Python Practice
# ========================================

list1 = list(range(6))
list2 = list(range(6, 11))
list = list1 + list2

list[0] = 1
print(list)

list.append(11)
a = list.extend([13, 14, 15, 16])
a = list.insert(12, 12)

a = list.remove(1)
# a = list.pop()

del list[15]

a = list.index(1)
a = list.count(1)

a = list.sort()
a = list.sort(reverse=True)
a= list.reverse()



import copy as cp
copy = cp.deepcopy(list)
list.reverse()


a = enumerate(list)


print(next(a))
print(list)
print(copy)
