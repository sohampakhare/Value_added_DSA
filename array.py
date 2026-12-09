'''#frquency count of arr
arr=[100,101,100,102,101,103]

freq=[0]*4
for i in arr:
    freq[i-100]+=1

for i in range(len(freq)):
    print(f"{i+100} ocurrs {freq[i]} times")'''


'''arr=[-4,-2,1,0,-2,1,3,-4]
freq=[0]*8

for i in arr:
    freq[i-4]+=1


for i in range(len(freq)):
    print(f"{i-4} occ {freq[i]}times")'''


arr=[1,2,2,1,1,3]
t=dict()

for i in arr:
    if i in t:
        t[i]+=1
    else:
        t[i]=1
print(t)