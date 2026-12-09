# Right rotet array
arr=[1,2,3,4,5,6,7]
r=3

temp=[]
for i in range(len(arr)-r,len(arr)):
    temp.append(arr[i])
print(temp)

for i in range(len(arr)-1, r-1, -1):
        arr[i] = arr[i-r]

j=0
for i in range(r):

    arr[i]=temp[j]
    j+=1
    

print(arr)
