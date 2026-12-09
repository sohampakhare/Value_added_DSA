arr=[10,20,30,40,50,60,70]
pos=3
def shift(pos,arr):
    #righr shift
    for i in range(len(arr)-1):
        arr[i]=arr[i+1]
    for i in range(len(arr)-1,len(arr)):
        arr[i]=0
    
print(arr)


''' #left Shift
    for i in range(len(arr)-1,pos,-1):
        arr[i]=arr[i-pos]

    
    for i in range(0,pos):
        arr[i]=0
    return arr


arr=[10,20,30,40,50,60,70]
pos=3
print(shift(pos,arr))'''