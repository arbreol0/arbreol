# ========================================
# Python
# ========================================


tuple3 = ("apple", "banana", "cherry")

tuple1 = ("apple",)
tuple2 = ("cherry",)

tuple3 = tuple1 + tuple2

tuple3 = (1, 2, 3, 4, 5, [1, 2, 3])

cp = tuple(tuple3)
cp = tuple3[1:7]

import copy as copy
cp = copy.deepcopy(tuple3)

tuple3[5][:] = range(3)


print(tuple3)
print(cp)

