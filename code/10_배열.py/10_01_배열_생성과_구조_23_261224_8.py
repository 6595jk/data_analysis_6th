import numpy as np

array = np.array([1, 2, 3, 4])
print([1, 2, 3, 4])
print(array)
print(type(array))

arange = np.arange(0, 20, 3)
print(arange)  # [0 ~ 18]

linspace = np.linspace(0, 3, 20)
print(linspace)  # [0~3]

print("일차원\n", np.zeros(3))
print("이차원\n", np.zeros((3, 3)))

example = np.array(
    [
        [1, 2, 3, 4],
        [0, 9, 8, 7],
    ]
)

print(
    example.ndim,
    example.shape,
    example.size,
    example.dtype,
)

f_exmaple = example.astype(float)
print(f_exmaple)
print(f_exmaple.dtype)

# reshape
example_flat = np.arange(12)
print(example_flat.shape)

# print(example_flat.reshape(2, 6))
# print(example_flat.reshape(3, 4))
# print(example_flat.reshape(4, -1))

example_1 = example_flat.reshape(3, 4)
print(example_1.shape)
print(example_1.flatten().shape)
