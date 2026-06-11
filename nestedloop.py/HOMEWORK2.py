
#square fill pattern

square=5
for i in range(square):
    for j in range(square):
        print("*",end=" ")
    print()
#right half pyramid 

n=int(input("enter the number:"))
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
#reverse right half pyramid

n=int(input("Enter the number:"))

for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
#left half pyraid 

n=int(input("enter the number:"))
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
#reverse left half pyramid

n=int(input("enter the number:"))
for i in range(n+1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()