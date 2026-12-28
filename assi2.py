#Q1
import numpy as np
a = np.array([1,2,3,4,5],dtype=np.int8)
print(a)
print(a.dtype)

#Q2 
import numpy as np
b = np.array([100,200,300,400],dtype=np.int32)
print(b)
print(b.dtype)
#Q3
import numpy as np
c = np.array([43,5,65,23,2],dtype=np.int64)
print(c)
print(c.dtype)

#Q4
import numpy as np
d = np.array([0,1,254,234,255],dtype=np.uint8)
print(d)
print(d.dtype)

#Q5
import numpy as np
a1 = np.array([1.1,1.2,1.3,1.4],dtype=np.float32)
a2 = np.array([1.1,1.2,1.3,1.4],dtype=np.float64)
print(a1)
print(a1.dtype)
print(a2)
print(a2.dtype)
#Q6
import numpy as np
arr = np.array([True,False,True,True,False],dtype=np.bool_)
print(arr)
print(arr.dtype)
#Q7
import numpy as np
arr = np.array([67+9j,89+5j,3+6j],dtype=np.complex64)
print(arr)
print(arr.dtype)
#Q8
import numpy as np
arr = np.array(["Python", "NumPy", "Pandas"],dtype=np.str_)
print(arr)
print(arr.dtype)
#Q9
import numpy as np
a = np.array([10, "Python", 3.14, True],dtype=object)
print(a)
print(a.dtype)
# Q10
import numpy as np

# 1. int32 - 32-bit integer
a = np.array([10, 20, 30], dtype=np.int32)
print(a, a.dtype)

# 2. int64 - 64-bit integer
b = np.array([10, 20, 30], dtype=np.int64)
print(b, b.dtype)

# 3. uint8 - Unsigned integer (0 to 255)
c = np.array([10, 20, 30], dtype=np.uint8)
print(c, c.dtype)

# 4. float32 - 32-bit decimal values
d = np.array([1.5, 2.5, 3.5], dtype=np.float32)
print(d, d.dtype)

# 5. float64 - 64-bit decimal values
e = np.array([1.5, 2.5, 3.5], dtype=np.float64)
print(e, e.dtype)

# 6. bool_ - Boolean values
f = np.array([True, False, True], dtype=np.bool_)
print(f, f.dtype)

# 7. complex64 - Complex numbers
g = np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)
print(g, g.dtype)

# 8. str_ - String values
h = np.array(["Python", "NumPy", "Coding"], dtype=np.str_)
print(h, h.dtype)

# 9. object - Python objects (mixed values)
i = np.array([10, 2.5, "Hello"], dtype=object)
print(i, i.dtype)