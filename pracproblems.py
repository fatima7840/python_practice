import numpy as np
numbers=np.array([10, 20, 30, 40])
print(numbers)

matrix=np.array([
    [10, 20, 30],
    [40, 50, 60],
    [1, 3, 5]
])
print(matrix)
print("dimensions:",matrix.ndim)
print("shape:",matrix.shape)

zeros=np.zeros(5)
print(zeros)

ones=np.ones(5)
print(ones)

numbers=np.arange(1,101)
print(numbers)

numbers=np.array([2, 3, 5, 7, 8, 6])
even_numbers=numbers%2==0
print(even_numbers)

numbers=np.array([12, 45, 10, 20, 78, 45, 23, 56, 90, 12])
average=np.mean(numbers)
print(average)

numbers=np.array([12, 45, 10, 20, 78, 45, 23, 56, 90, 12])
maximum=np.max(numbers)
minimum=np.min(numbers)
print(maximum)
print(minimum)

numbers=np.array([1, 2, 3, 4, 5, 6])
matrix=numbers.reshape(2,3)
print(matrix)

a=np.array([
    [1,2],
    [3,4]
])

b=np.array([
    [5,6],
    [7,8]
])
result=a+b
print(result)

a=np.array([
    [1,2],
    [3,4]
])

b=np.array([
    [5,6],
    [7,8]
])
result=a*b
print(result)

values=np.array([20, 50, 60, 80, 90])
greater=values[values>=50]
print(greater)

marks=np.array([
    [80, 90, 85],
    [70, 75, 80],
    [90, 95, 92]
])
average=np.mean(marks, axis=1)
print(average)
average=np.mean(marks, axis=0)
print(average)

rng=np.random.default_rng(seed=42)
matrix=rng.integers(1,10,size=(4,4))
print(matrix)



