#Write a program to check whether a number is *even or odd* using match.

num=int(input("Enter the number:"))
match num:
    case num if num%2==0:
        print("Even number")
    case num if num==0:
       print("Zero")
    case _:
        print("odd number")


#Write a program to check whether a number is *positive, negative, or zero* using match.

A=int(input("Enter the number:"))
match num:
    case num if A>0:
        print("positive")
    case num if A<0:
       print("Negative")
    case _:
        print("Zero")

#Create a *simple calculator* that performs addition, subtraction, multiplication,
#  or division based on user input using match.

B=int(input("Enter the number:"))
C=int(input("Enter the number:"))
operator=input("Enter the operator")
match operator:
    case operator if B+C:
        print("Result=",B+C)
    case operator if B-C:
       print("Result=",B-C)
    case operator if B+C:
        print("Result=",B*C)
    case operator if B/C:
       print("Result=",B/C)
    case _:
        print("Operator invaild")

#Write a program to check whether a given day is a *weekday or weekend* using match.
Day=("mon","Tues","web","thu","fri","sat","sun")
Day=input("enter the day:")
match Day:
    case Day if Day=="sat":
        print("weekend")
    case Day if Day=="sun":
        print("weekend")
    case _:
        print("weekdays")

#Write a program to implement a *grading system* based on
#  marks (A, B, C, D, Fail) using match.

mark=int(input("Enter the mark:"))
match mark:
    case mark if mark>=90:
        print("A grade")
    case mark if mark>=75:
       print("B grade")
    case mark if mark>=60:
       print("c grade")
    case mark if mark>=50:
       print("D grade")
    case _:
        print("Fail")

#Write a program to display the *month name* based on a given month number (1–12) using match.

month=int(input("Enter the month number"))
match month:
    case 1:
        print("Jan")
    case 2:
        print("Feb")
    case 3:
        print("Mar")
    case 4:
        print("Apl")
    case 5:
        print("May")
    case 6:
        print("Jun")
    case 7:
        print("Jal")
    case 8:
        print("aug")
    case 9:
        print("Sep")
    case 10:
        print("Oct")
    case 11:
        print("Nov")
    case 12:
        print("Dec")
    case _:
        print("invaild month number")


#Write a program to check whether a character is a *vowel or consonant* using match.

vowel=("a","e","i","o","u")
letter=input("Enter the letter:")
match letter:
    case letter if letter==vowel:
        print("Vowel")
    case _:
        print("consonant")

#Write a program to print action based on a *traffic signal color*
#  (Red, Yellow, Green) using match

color=input("Enter the traffic signal color:")
match color:
    case color if color=="red":
        print("red colur")
    case color if color=="Yellow":
        print("Yellow colur")
    case color if color=="Green":
        print("Green colur")
    case _:
        print("invaild color")

#Write a program to check whether a given year is a *leap year* using match.

year=int(input("Enter the Year:"))
match year:
    case year if year%4==0:
        print("leap year")
    case _:
        print("not year")

#Write a program to categorize a person based on *age group* 
# (Child, Teen, Adult, Senior) using match.


age=int(input("Enter the age number:"))

match age:
    case age if age<=15:
        print("child")
    case age if 20<=age>15:
        print("teen")
    case age if 30<=age>20:
        print("Adult")
    case age if 50<=age>30:
        print("Senior")
    case _:
        print("old")

