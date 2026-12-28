# import numpy as np
# arr = np.array([10,20,30,40,50])
# print(arr.shape)
# print(arr.size)

#Q2
import numpy as np
b = np.array([[10,20,30,45],[40,50,60,65]])
print(b.shape)
print(b.size)

#Q3
import numpy as np
c = np.array([
    
        [1,2,3],
        [4,5,6],
        [7,8,9]
    
])
print(c.shape)
print(c.size)

#Q4
import numpy as np
a = np.array([
    [
    [1,2,3],
    [4,5,6]
    ],
    [
        [7,2,9],
        [6,3,6]
    ]
])
print(a)
print(a.shape)
print(a.size)

#Q5
import numpy as np
x = np.array([1,2,3,4,5,6])
print(x)
print(x.shape)
print(x.size)

# Q6
import numpy as np

s = np.array([
    [100, 20, 39, 56],
    [50, 60, 70, 80],
    [23, 46, 78, 49]
])
print(s.shape)
print(s.size)

#Q7
import numpy as np
d = np.array([
    [
        [10,20],
        [30,40],
        [11,22]
    ],
    [
        [111,222],
        [121,321],
        [55,44]
    ]
])
print(d)
print(d.shape)
print(d.size)

#8
import numpy as np
f = np.array([
    
        [10,20,67,89,45],
        [30,40,55,43,46],
        [11,22,54,76,47],
        [23,37,76,89,48]

])
print(f)
print(f.shape)
print(f.size)
#Q9
import numpy as np

# 1-D Array
a = np.array([10, 20, 30, 40])
print("1-D Array:")
print(a)
print(a.shape)
print(a.size)

# 2-D Array
b = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
print("2-D Array:")
print(b)
print(b.shape)
print(b.size)

# 3-D Array
c = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])
print("3-D Array:")
print(c)
print(c.shape)
print(c.size)

#10
import numpy as np
c = np.array([
    [
        [1, 2, 3,11],
        [4, 5, 6,22],
        [3,4,6,75]
    ],
    [
        [7, 8, 9,98],
        [10, 11, 12,76],
        [7,4,8,4]
    ]
])
print(c)
print(c.shape)
print(c.size)

#Q11
d = np.zeros((2,3))
print(d)
#Q12
c = np.ones((3,4))
print(c)

#Q13
d = np.arange(0,10,1)
print(d)
#Q14
d = np.arange(2,13,2)
print(d)
#Q15
v = np.linspace(10,20,6)
print(v)

print("---------")
#Q16
import numpy as np
g1 = np.empty((2,3))
print(g1)


#Q17
import numpy as np
g1 = np.empty((2,3))
print(g1)

import numpy as np

arr = np.ndarray(shape=(2, 3), dtype=int)

print(arr)
print(arr.dtype)


print("---object-----")
arr6 = np.array([10,"python",3.14],dtype=object)
print(arr6)
print(arr6.dtype)