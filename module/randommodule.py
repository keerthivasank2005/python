import random


print(random.random())          #random 0.0 to 1.0
print(random.randint(1,40))     #int
print(random.uniform(1,30))    #float

num=[1,2,3,4,5,6,7,8,9]

print(random.choice(num))
print(random.choices(num,k=7))

print(random.sample(num,3))
random.shuffle(num)
print(num)

name="vasan"

print(random.choice(name))
print(random.choices(name,k=7))

print(random.sample(name,3))