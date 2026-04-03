#given an array , return an array where each element is the prodct of all thearray expect itself.
#Logic:Use two passes,one from left to right and one from right to left,to calculate products.
##sample-1,2,3,4
##expected:24,12,8,6
##

arr = [1, 2, 3, 4]

n = len(arr)
result = [1] * n

# Left pass
left = 1
for i in range(n):
    result[i] = left
    left *= arr[i]

# Right pass
right = 1
for i in range(n-1, -1, -1):
    result[i] *= right
    right *= arr[i]

print(result)
