import numpy as np

# Question 1
# Create a Boolean array containing five values
a = np.array([True, False, True, False, True], dtype=np.bool_)
print("Q1:", a)
print("Dtype:", a.dtype)


# Question 2
# Create a Boolean array with given values
b = np.array([True, False, True, True, False], dtype=np.bool_)
print("\nQ2:", b)
print("Dtype:", b.dtype)


# Question 3
# Create an array containing three complex numbers
c = np.array([2+3j, 4+6j, 8+10j], dtype=np.complex64)
print("\nQ3:", c)
print("Dtype:", c.dtype)


# Question 4
# Create an array with given complex numbers
d = np.array([2+3j, 4+6j, 8+10j])
print("\nQ4:", d)
print("Dtype:", d.dtype)


# Question 5
# Create a string array with five programming-related words
e = np.array(["Python", "Java", "C++", "NumPy", "Pandas"], dtype=np.str_)
print("\nQ5:", e)
print("Dtype:", e.dtype)


# Question 6
# Create a string array with given values
f = np.array(["Python", "NumPy", "Pandas"], dtype=np.str_)
print("\nQ6:", f)
print("Dtype:", f.dtype)


# Question 7
# Create an object dtype array
g = np.array([10, "Python", 3.14, True], dtype=object)
print("\nQ7:", g)
print("Dtype:", g.dtype)


# Question 8
# Create an object array with number, string and Boolean
h = np.array([25, "Hello", False], dtype=object)
print("\nQ8:", h)
print("Dtype:", h.dtype)


# Question 9
# Create one Boolean array and one Complex array
i = np.array([True, False, True], dtype=np.bool_)
j = np.array([2+3j, 4+5j, 6+7j], dtype=np.complex64)

print("\nQ9 Boolean Array:", i)
print("Boolean Dtype:", i.dtype)

print("Complex Array:", j)
print("Complex Dtype:", j.dtype)


# Question 10
# Create four separate arrays

k = np.array([True, False, True], dtype=np.bool_)
l = np.array([2+3j, 4+5j], dtype=np.complex64)
m = np.array(["Python", "NumPy", "Pandas"], dtype=np.str_)
n = np.array([10, "Python", 3.14, True], dtype=object)

print("\nQ10 Boolean Array:", k)
print("Dtype:", k.dtype)

print("Q10 Complex Array:", l)
print("Dtype:", l.dtype)

print("Q10 String Array:", m)
print("Dtype:", m.dtype)

print("Q10 Object Array:", n)
print("Dtype:", n.dtype)
