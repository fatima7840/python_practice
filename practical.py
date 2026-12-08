# array reshaping
import numpy as np
numbers=np.arange(1,21)
reshaped=numbers.reshape(4, 5)
for part in reshaped:
    print(part)

 # one dimensional array
flattened=numbers.flatten()
print(flattened)

# find tranpose
matrix=np.array([[1, 2, 3, 4, 5],
                 [6, 7, 8, 9, 10],
                 [11, 12, 13, 14, 15],
                 [16, 17, 18, 19, 20]])
transposeed=matrix.T
print(transposeed)
print(matrix.shape)
print(matrix.ndim)

# joining and splitting arrays
a=np.array([10, 20, 30])
b=np.array([40, 50, 60])
result=np.concatenate((a, b))
print(result)
#stack
result=np.stack((a, b),axis=0)
print(result)
result=np.stack((a, b),axis=1)
print(result)
# split arrays into three sections
result=np.split(result, 3)
for i in result:
    print(i)

#sorting and searching arrays
marks=np.array([45, 90, 67, 90, 34, 78, 56])
sorted=np.sort(marks)
print(sorted)
uniqued=np.unique(marks)
print(uniqued)
values, count=np.unique(marks,return_counts=True)
print(values)
print(count)
sortindices=np.argsort(marks)
print(sortindices)
highest=np.max(marks)
print(highest)
lowest=np.min(marks)
print(lowest)

# missing values
data=np.array([10, 20, np.nan, 40, np.nan, 60])
print(data)
print(np.isnan(data))
count=np.isnan(data).sum()
print("count of missing values:", count)
mean=np.nanmean(data)
print("mean of data:", mean)
data[np.isnan(data)]=mean
print("data after replacing missing values:", data)
print("cleaned array:", data)

# statistical analysis
marks=np.array([55, 60, 70, 75, 80, 85, 90, 95])
print(np.mean(marks))
print(np.median(marks))
print(np.std(marks))
print(np.var(marks))
print(np.percentile(marks, 25))
print(np.percentile(marks, 75))

# linear algebra
a=np.array([
    [2, 4],
    [8, 9]
])
b=np.array([
    [5, 6],
    [4, 9]
])
result=a+b
print(result)

a=np.array([
    [2, 4],
    [8, 9]
])
b=np.array([
    [5, 6],
    [4, 9]
])
result=a*b
print(result)

a=np.array([
    [2, 4],
    [8, 9]
])
b=np.array([
    [5, 6],
    [4, 9]
])
result=a@b
print(result)

a=np.array([
    [2, 4],
    [8, 9]
])
result=np.linalg.det(a)
print(result)

a=np.array([
    [2, 4],
    [8, 9]
])
result=np.linalg.inv(a)
print(result)

#random data
rng=np.random.default_rng(seed=42)
result=rng.integers(1, 101, size=100)
print(result)

mean=np.mean(result)
print("Mean of random data:", mean)

maximum=np.max(result)
print("Maximum of random data:", maximum)
minimum=np.min(result)
print("Minimum of random data:", minimum)

normal_data=np.random.normal(0, 1, 100)
print("Normal distribution data:", normal_data)




