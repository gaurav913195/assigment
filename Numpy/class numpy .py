# # import numpy as np
# # arr = np.array(1)   # 0-Dimension array
# # print(arr.ndim)


# # # ------------------------
# # # reshape

# # arr = np.arange(1,7)
# # print(arr)
# # reshaped = arr.reshape(2,-1)
# # print("RESHAPED : ")
# # print(reshaped)

# # # ------------------
# # arr = np.array([[1,2,3],[4,5,6]])
# # reshaped = arr.reshape(6,)
# # print(reshaped)

# # # ------------------------
# # arr = np.arange(1,9)
# # reshaped = arr.reshape(2,2,2)
# # print(reshaped)

# # # ------------------------

# # arr = np.zeros((3,4))
# # print("dimension : ",arr.ndim,"| shape : ",arr.shape,"| size : ",arr.size)
# # print(arr)
# # reshaped = arr.reshape(2,6)
# # print(reshaped)


# # # ------------------------
# # # .full operation

# # arr = np.full((3,3),3)
# # print(arr)

# # # ------------------------
# # arr = np.full((5,6),True)
# # print(arr)

# # # ------------------------
# # # diagonal
# # arr = np.diag([1,1,1])
# # print(arr)

# # # empty()<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

# # # ------------------------
# # # identity
# # arr = np.eye((4),dtype = float)
# # print(arr)
# # print(arr.dtype)

# # # explixitly
# # arr = arr.astype(int)
# # print(arr)
# # print(arr.dtype)
# # # -------------------------
# print("------------vstack----------")
# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(np.vstack((a,b)))

# print("==========vstack=========")

# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(np.hstack((a,b)))

# print()

# a = np.array([1,2,3])
# b = np.array([4,5,6])
# c = np.array([12,32,5])
# d = np.array([4,2,7,9])
# print(np.hstack((a,b,c,d)))
# #-------------------------------
# print("==== split ======")
# import numpy as np
# a = np.array([1,2,3,4,5,6])
# parts = np.split(a,3)
# print(parts)
# #example
# print("==== example erorr handling ====")
# try:
#     a = np.array([1,2,3,4,5,6,7])
#     parts = np.split(a,3)
#     print(parts)
# except ValueError:
#     print("Invalid error")

# #-----split-------
# print("======split=========")

# import numpy as np
# a = np.array([1,2,3,4,5,6])
# parts = np.split(a,3)
# print(parts)

#-------------------------
# print("====== array_split========")
# a = np.array([1,2,3,4,5])
# parts = np.array_split(a,3)
# print(parts)
#---------------------
#print("=======dstack=========")
# import numpy as np
# a = np.array([
#     [1,2],
#     [3,4]
# ])
# b = np.array([
#     [5,6],
#     [7,8]
# ])
# c = np.dstack((a,b))
# print(c)
# print(c.shape)
# ========EXAMPLE==========
# print("-----hstack--------")
# import numpy as np
# a = np.array([
#     [1,2],
#     [3,4]
# ])
# b = np.array([
#     [5,6],
#     [7,8]
# ])
# c = np.array([
#     [1,3],
#     [7,4]
# ])
# d = np.array([
#     [4,6],
#     [6,8]
# ])
# c = np.hstack((a,b,c,d))
# print(c)
# print(c.shape)

#-----------vstack-------
# print("==== vstack =========")
# import numpy as np
# a = np.array([
#     [1,2],
#     [3,4]
# ])
# b = np.array([
#     [5,6],
#     [7,8]
# ])
# c = np.array([
#     [1,3],
#     [7,4]
# ])
# c = np.vstack((a,b,c))
# print(c)
# print(c.shape)
#--------Axis based stacking-------------
# print("Axis based stacking")
# import numpy as np
# a = np.array([
#     [1,2],
#     [3,4]
# ])
# b = np.array([
#     [5,6],
#     [7,8]
# ])

# print(np.stack((a,b),axis=0))
# print()
# print(np.stack((a,b),axis=1))
# print()
# print(np.stack((a,b),axis=2))
#-------------------same example------------------
# import numpy as np
# a = np.array([
#     [1,2],
#     [3,4]
# ])
# b = np.array([
#     [5,6],
#     [7,8]
# ])
# c = np.array([
#     [9,8],
#     [5,0]
# ])
# print(np.stack((a,b,c),axis=0))
# print()
# print(np.stack((a,b,c),axis=1))
# print()
# print(np.stack((a,b,c),axis=2))

#-------------Concatenate -----------------
# import numpy as np
# a = np.array([1,2,3,4])
# b = np.array([5,6,7,8])
# print(np.stack((a,b)).shape)
# print(np.concatenate((a,b)).shape)
#---------------copy--------------





#--------------view----------------
