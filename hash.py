
def countfreq(n):
    freq=[0]*10
    while (n!=-0):
          last_digit=n%10
          freq[last_digit]+=1
          n=n//10
    return freq
n=101234525
res=countfreq(n)

for i in range(len(res)):
     print(f"{i}->{res[i]}")


