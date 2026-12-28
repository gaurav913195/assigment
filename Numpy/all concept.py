import numpy as np

# ==========================================
# 1. Concepts, Dimensions, Shape & Size
# ==========================================

arr_0d = np.array(42)
print("0D ndim:", arr_0d.ndim)
print("0D shape:", arr_0d.shape)
print("0D size:", arr_0d.size)
print("0D dtype:", arr_0d.dtype)
print("0D itemsize:", arr_0d.itemsize)
print("0D nbytes:", arr_0d.nbytes)

arr_1d = np.array([10, 20, 30, 40])
print("1D ndim:", arr_1d.ndim)
print("1D shape:", arr_1d.shape)
print("1D size:", arr_1d.size)
print("1D dtype:", arr_1d.dtype)
print("1D itemsize:", arr_1d.itemsize)
print("1D nbytes:", arr_1d.nbytes)

arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D ndim:", arr_2d.ndim)
print("2D shape:", arr_2d.shape)
print("2D size:", arr_2d.size)
print("2D dtype:", arr_2d.dtype)
print("2D itemsize:", arr_2d.itemsize)
print("2D nbytes:", arr_2d.nbytes)

arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("3D ndim:", arr_3d.ndim)
print("3D shape:", arr_3d.shape)
print("3D size:", arr_3d.size)
print("3D dtype:", arr_3d.dtype)
print("3D itemsize:", arr_3d.itemsize)
print("3D nbytes:", arr_3d.nbytes)


# ==========================================
# 2. Array Creation Functions
# ==========================================

zeros_arr = np.zeros((2, 3))
print("zeros:\n", zeros_arr)

ones_arr = np.ones((2, 2), dtype=np.int32)
print("ones:\n", ones_arr)

full_arr = np.full((2, 3), 7)
print("full:\n", full_arr)

eye_arr = np.eye(3)
print("eye:\n", eye_arr)

arange_arr = np.arange(0, 10, 2)
print("arange:", arange_arr)

linspace_arr = np.linspace(0, 1, 5)
print("linspace:", linspace_arr)

empty_arr = np.empty((2, 2))
print("empty shape:", empty_arr.shape)


# ==========================================
# 3. Common NumPy Data Types
# ==========================================

b_arr = np.array([True, False, True])
print("bool dtype:", b_arr.dtype, "itemsize:", b_arr.itemsize, "nbytes:", b_arr.nbytes)

c_arr = np.array([1 + 2j, 3 - 4j])
print("complex dtype:", c_arr.dtype, "itemsize:", c_arr.itemsize, "nbytes:", c_arr.nbytes)

s_arr = np.array(["apple", "banana", "cherry"])
print("ASCII str (S) dtype:", s_arr.dtype, "itemsize:", s_arr.itemsize, "nbytes:", s_arr.nbytes)

u_arr = np.array(["Hello", "numpy"])
print("Unicode str (U) dtype:", u_arr.dtype, "itemsize:", u_arr.itemsize, "nbytes:", u_arr.nbytes)

o_arr = np.array([1, "text", {"k": "v"}], dtype=object)
print("object dtype:", o_arr.dtype, "itemsize:", o_arr.itemsize, "nbytes:", o_arr.nbytes)


# ==========================================
# 4. dtype, Inference, Promotion & astype()
# ==========================================

inferred_int = np.array([1, 2, 3])
print("inferred_int:", inferred_int.dtype)

inferred_float = np.array([1, 2.5, 3])
print("inferred_float:", inferred_float.dtype)

specified_f32 = np.array([1, 2, 3], dtype=np.float32)
print("specified_f32:", specified_f32.dtype)

promoted = inferred_int + np.array([0.5, 0.5, 0.5])
print("promoted:", promoted, promoted.dtype)

converted_int = specified_f32.astype(np.int32)
print("astype(int32):", converted_int, converted_int.dtype)


# ==========================================
# 5. Precision, Float32 vs Float64 & Integer Range
# ==========================================

f32 = np.array([1.123456789012345], dtype=np.float32)
print("float32:", repr(f32[0]), "itemsize:", f32.itemsize)

f64 = np.array([1.123456789012345], dtype=np.float64)
print("float64:", repr(f64[0]), "itemsize:", f64.itemsize)

info_u8 = np.iinfo(np.uint8)
print("uint8 range:", info_u8.min, "to", info_u8.max)

info_i8 = np.iinfo(np.int8)
print("int8 range:", info_i8.min, "to", info_i8.max)

info_f32 = np.finfo(np.float32)
print("float32 eps:", info_f32.eps, "max:", info_f32.max)


# ==========================================
# 6. Overflow & Data Loss
# ==========================================

u8_val = np.array([255], dtype=np.uint8)
overflowed = u8_val + 1
print("255 + 1 promoted:", overflowed[0], overflowed.dtype)

wrapped = (u8_val + 1).astype(np.uint8)
print("wrapped uint8:", wrapped[0])

floats = np.array([12.9, -3.7, 300.2])
lossy_int = floats.astype(np.int32)
print("float -> int32:", lossy_int)

lossy_uint8 = floats.astype(np.uint8)
print("float -> uint8:", lossy_uint8)


# ==========================================
# 7. itemsize & nbytes
# ==========================================

matrix = np.arange(12, dtype=np.int64).reshape(3, 4)
print("shape:", matrix.shape)
print("size:", matrix.size)
print("itemsize:", matrix.itemsize)
print("nbytes:", matrix.nbytes)
print("size * itemsize:", matrix.size * matrix.itemsize)


# ==========================================
# 8. Indexing & Slicing
# ==========================================

grid = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
])

print("grid[1, 2]:", grid[1, 2])
print("grid[:, 1:3]:\n", grid[:, 1:3])
print("grid[::2, ::-1]:\n", grid[::2, ::-1])

view_slice = grid[0, :2]
view_slice[0] = 999
print("after modifying slice view, grid[0, 0]:", grid[0, 0])

fancy_copy = grid[[0, 2], [1, 3]]
print("fancy indexing copy:", fancy_copy)