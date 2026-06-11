#k pattern
#triangle star pattern
n=int(input("Enter the number:"))
for i in range(1,n+1):
    for j in range(n-i):       #space
        print(" ",end=" ")
    for k in range(2*i-1):      #star   
        print("*",end=" ")
    print()

#reverse number triangle pattern
#mirror image triangle pattern
#hollow triangle pattern