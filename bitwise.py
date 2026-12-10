
n=int(input("enter a number :"))
pos=int(input("enter a position : "))
bit=int(input("enter a bit : "))

if bit ==1:
    n=n|(1<<pos)
    print(n)
elif bit==0:
    n=n&(~(1<<pos))
    print(n)
else:
    print(" invalid bit ")

