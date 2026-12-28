import numpy as np
arr = np.arange(1,9)
reshaped = arr.reshape(2,2,2)
print(reshaped)

arr = np.arange(1,13)
reshaped = arr.reshape(3,-1)
print(reshaped)

arr = np.zeros((3,4))
print(arr)
print("Size :- ",arr.size,"Shape :- ",arr.shape,"Diamension :-",arr.ndim)

print(np.full((3,4),8))

arr = np.eye(4)
print(arr)
print(arr.dtype)
print(type(arr))
arr = np.array([43],dtype= int)
print(arr) # true kyu aa raha hai bk 
print(arr.dtype)

arr= arr.astype(int)
print(arr)