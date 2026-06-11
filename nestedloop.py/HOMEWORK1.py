#Zero one triangle
#palindrome triangular
#Rhombus rattern
n=int(input("enter the number:"))
for i in range(n+1,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(n):
        print("*",end=" ")
    print()
#Diamond pattern
#butterfly star pattern