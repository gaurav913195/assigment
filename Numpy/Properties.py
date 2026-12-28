import numpy as np
a = np.array([
    [
        [10,20,30],
        [40,50,60]
    ],
    [
        [70,90,100],
        [110,120,130]
    ]
])
print("------ndim method(diemention find)-------")
print(a.ndim)
print("-------shape(kitne rom colum block)-------")
print(a.shape)
print("-------size(how element prasent in array)----------")
# Output ([block, row, col])
print(a.size)

import numpy as np
arr = np.array([1,2,3,4],dtype=float)
print(type(arr))


print("--------complex data type---------")
import numpy as np
arr = np.array([3+3j,6+7j])
print(arr)
print(arr.dtype)
s = np.array([True,False,True,False])
print(s)
print(s.dtype)
print("----uni code data type-----")
d = np.array(["gk","nk","bk"])
print(d)
print(d.dtype)

print("----------output me over ---------")
print("--------object data type-------")
s = np.array([212,212,122,121],dtype= np.int64)
print(s.dtype)
s1 = np.array([128,129,130,132],dtype= np.int8)
s2 = np.array([120,121,100,10],dtype= np.int64)
print(s2)

print("---object-----")
arr6 = np.array([10,"python",3.14],dtype=object)
print(arr6)
print(arr6.dtype)

arr1 = np.array([10,20,30],dtype=np.int8)
arr2 = np.array([10,20,30],dtype=np.float64)
print()

print("-----------")
import numpy as np
a = np.array([10,20,30])
b = a.view()
b[0] = 99
print("a",a)
print("b",b)