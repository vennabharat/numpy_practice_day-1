import numpy as np  # install numpy using cmd and import as np

a = np.array([1, 2, 3, 4, 5])   # creating a 1D array

b = np.array([  # createing multi dimentional array
    [1, 2, 3],
    [4, 5, 6]
])

# identifying array dimention
print(a.ndim)
print(b.ndim)

# shape of array 
print(b.shape)  # (2, 3) indicates it has 2 elements in 1st dimention and 3 elements in 2 dimention

c = np.array([
    [
        [1,2,3],
        [4,5,6]
    ], 
    [
        [7,8,9], 
        [10,11,12]
    ]
])

print(c.ndim) # 3 indicates that c is a 3D array
print(c.shape)  # (2, 2, 3) indicates that it has 2 elements in 1st dimention
                                            # has 2 elements in 2nd dimention
                                            # has 3 elements in 3rd dimention
                                            
# indexing
    #positive indexing 0,1,2... start from starting of the array
    #negative indexing -1,-2,-3... start from end of the array
    
print(a[0]) # 1
print(a[-1])    # 5

print(b[0]) # [1 2 3]
print(b[-1]) # [4 5 6]

print(b[0][0]) # 1
print(b[-1][-1])    #6

#Slicing
    # start_index:end_index
    # start_index:end_index:step
    
print(a[0:3])   # [1 2 3]
print(a[2:4])   # [3 4]

print(a[0:5:1]) # [1 2 3 4 5]
print(a[0:5:2]) # [1 3 5]

#Vector operations

print(a+2)
print(b*2)

#Matrix operations

print(np.dot(a,a))

#Statistical functions

print(np.sum(a))
print(np.min(1))
print(np.max(a))
print(np.mean(a))
print(np.median(a))

#Random data
print(np.random.rand(5))
print(np.random.rand(2,3))