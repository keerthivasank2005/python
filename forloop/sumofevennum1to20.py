#Write a program to find the sum of even numbers from 1 to 20


sum=0

for i in range(0,21,2):
    sum+=i

print(sum)

print("-------------------------------")

sum=0
for i in range(1,21):
    if i%2==0:
        sum+=i

print(sum)


