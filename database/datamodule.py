# import datetime
# x= datetime.datetime.now()
# print(x)

from datetime import datetime

# x = datetime.now()
# print(x)


# birthyear= int(input("Enter your birth year: "))
# currentyear = datetime.now().year
# age = currentyear - birthyear
# print(f"Your age is: {age} years")


# birthyear = int(input("Enter your birth year: "))
# month = int(input("Enter your birth month: "))
# day = int(input("Enter your birth day: "))
# birthdate = datetime(birthyear, month, day)
# currentdate = datetime.now()
# age = currentdate.year - birthdate.year
# print(f"Your age is: {age} years")

x= datetime.now()
birthyear = int(input("Enter your birth year: "))
month = int(input("Enter your birth month: "))
day = int(input("Enter your birth day: "))
currentdate = datetime.now()
birthdate = datetime(birthyear, month, day)
time= x-currentdate
print("how long you have been alive: ", time)