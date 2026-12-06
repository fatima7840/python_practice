import numpy as np
# reshape
numbers=np.arange(1,13)
matrix=numbers.reshape(3,4)
print(matrix)

numbers=np.arange(1,13)
matrix=numbers.reshape(3,-1)
print(matrix)

# flatten
matrix=np.array([
    [1, 2, 3],
    [4, 5, 6]
])
result=matrix.flatten()
print(result)

# ravel
matrix=np.array([
    [1, 2, 3],
    [4, 5, 6]
])
result=matrix.ravel()
print(result)

# transpose
matrix=np.array([
    [1, 2, 3],
    [4, 5, 6]
])
result=matrix.T
print(result)

# expand_dims
numbers=np.array([10, 20, 30])
row=np.expand_dims(numbers, axis=0)
column=np.expand_dims(numbers, axis=1)
print(row)
print(row.shape)
print(column)
print(column.shape)

# squeeze
numbers=np.array([10, 20, 30])
result=np.squeeze(numbers)
print(result)
print(result.shape)

#  concatenate
a=np.array([1, 2, 3])
b=np.array([4, 5, 6])
result=np.concatenate((a,b))
print(result)

# vstack
a=np.array([1, 2, 3])
b=np.array([4, 5, 6])
result=np.vstack((a,b))
print(result)

# hstack
a=np.array([1, 2, 3])
b=np.array([4, 5, 6])
result=np.hstack((a,b))
print(result)

# stack
a=np.array([1, 2, 3])
b=np.array([4, 5, 6])
result=np.stack((a,b),axis=0)
print(result)
print(result.shape)

#split
numbers=np.array([10, 20, 30, 40, 50, 60])
result=np.split(numbers,2)
for part in result:
    print(part)

# array_split
numbers=np.array([10, 20, 30, 40, 50])
result=np.array_split(numbers,2)
for part in result:
    print(part)   

# hsplit and vsplit
matrix=np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]) 
result=np.hsplit(matrix,2)
for part in result:
    print(part)    

# hsplit and vsplit
matrix=np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
]) 
result=np.vsplit(matrix,2)
for part in result:
    print(part)     

# sort
numbers=np.array([50, 30, 10, 20, 40])
result=np.sort(numbers)
print(result)

# argsort
numbers=np.array([50, 30, 10, 20, 40])
result=np.argsort(numbers)
print(result)

# unique
numbers=np.array([10, 10, 20, 30, 20, 20, 10, 40, 30])
result=np.unique(numbers)
print(result)

values, count=np.unique(numbers, return_counts=True)
print(values)
print(count)

# bincount
numbers=np.array([0, 1, 1, 2, 2, 2, 3, 3, 3, 3,5])
result=np.bincount(numbers)
print(result)

# partition
numbers=np.array([40, 20, 10, 50, 30])
result=np.partition(numbers,2)
print(result)

# where
marks=np.array([35, 80, 45, 30, 90, 60])
result=np.where(marks>=35, "pass","fail")
print(result)

# select
marks=np.array([35, 80, 45, 30, 90, 60])
conditions=[
    marks>=90,
    marks>=70,
    marks>=40
]
choices=[
    "A",
    "B",
    "C"
]
result=np.select(conditions, choices, default="fail")
print(result)

# clip
numbers=np.array([5, 10, 15, 25, 35, 45, 50, 65])
result=np.clip(numbers, 10, 60)
print(result)

# array with missing values
data=np.array([10, 20, np.nan, 40, 50])
print(data)
#isnan
print(np.isnan(data))
#nanmean
print(np.nanmean(data))
# nanmedian
print(np.nanmedian(data))

# nan_to_num
data=np.array([10, np.nan, 30, np.inf, -np.inf, 50])
result=np.nan_to_num(
    data,
    nan=0,
    posinf=100,
    neginf=-30
)
print(result)

# basic mathematical values
numbers=np.array([64, 25, 49, 4, 9, 16])
print(np.sqrt(numbers))
print(np.square(numbers))
print(np.power(numbers,2))
print(np.power(numbers,3))

# absolute values
numbers=np.array([-10, -5, -4, -3])
result=np.abs(numbers)
print(result)

# exponential functions
numbers=np.array([ 2, 1, 4, 3])
result=np.exp(numbers)
print(result)

# logarithmic functions
numbers=np.array([1, np.e, np.e**2])
result=np.log(numbers)
print(result)

numbers=np.array([10, 50, 100])
result=np.log10(numbers)
print(result)

# trignoimetric functions
angles=np.array([10, 30, 45, 60, 90])
radians=np.deg2rad(angles)
print(np.sin(radians))
print(np.cos(radians))
print(np.tan(radians))

# rounding functions
numbers=np.array([2.333, 4.567, 3.999, 5])
print(np.round(numbers))
print(np.ceil(numbers))
print(np.floor(numbers))

# statistical operation
numbers=np.array([10, 50, 30, 40, 20])
print(np.mean(numbers))
print(np.median(numbers))
print(np.min(numbers))
print(np.max(numbers))
print(np.std(numbers))
print(np.var(numbers))
print(np.percentile(numbers,25))
print(np.percentile(numbers,40))
print(np.percentile(numbers,80))
print(np.percentile(numbers,100))
print(np.quantile(numbers,0.25))
print(np.quantile(numbers,0.40))
print(np.quantile(numbers,0.80))
print(np.quantile(numbers,1.00))

# correlation
hours=np.array([1, 2, 3, 4, 5])
marks=np.array([40, 50, 60, 70, 90])
result=np.corrcoef(hours, marks)
print(result)

# covariance
hours=np.array([1, 2, 3, 4, 5])
marks=np.array([40, 50, 60, 70, 90])
result=np.cov(hours, marks)
print(result)



