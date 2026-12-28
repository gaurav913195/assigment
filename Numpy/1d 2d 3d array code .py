# marks = [10,20,30,40,50]

# new_marks =[]

# for i in marks:
#     new_marks.append(i+5)
# print(new_marks)

''' aagar hame har ek element me 5 add kaerna honga to hame loop
ka use karna honga '''

import numpy as np
marks = np.array([10,20,30,40,50])
print(marks + 5)

marks = np.array([5,6,7,8,9,10])
print(marks - 1)
print(marks * 2)
print(marks / 2)
print(marks //2)
print("--------1D array--------")

# 1d array 
import numpy as np
a = np.array([10,20,30,40])
print(a)

print("------2D array--------")

# 2d array
import numpy as np
b = np.array([[10,20,30],[40,50,60]])
print(b)

print("--------3D array-------")
import numpy as np
c = np.array([
    [
        [10,20,30],
        [40,50,60]
    ],
    [
        [70,90,100],
        [110,120,130]
    ]
])
print(c)

#