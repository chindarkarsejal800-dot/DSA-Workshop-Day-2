n=int(input("Enter the size of array"))
arr=[]
for i in range(n):
    val=int(input("Enter the value of array:"))
    arr.append(val)
sum=0
print(arr)
for i in range(n):
    if i+1 in arr:
        sum+= abs(arr[i]-arr[i+1])
print(sum)
