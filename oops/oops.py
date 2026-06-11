
#single inheritance

class subject():
    def result(self):
        print(" Results ")

class maths(subject):
    def mark(self):
        print("pass marks")

obj= maths()
obj.result()
obj.mark()


#Multiple inheritance

class father():
    def work(self):
        print("go to jobs")

class mother():
    def home(self):
        print("home works")

class child(father,mother):
    def school (self):
        print("go to school")

obj = child()
obj.school()
obj.home()
obj.work()


#multilevel inheritance


class college():
    def dept(self):
        print("colege dept")

class teacher(college):
    def salary(self):
        print("teacher")

class student(teacher):
    def mark(self):
        print("student")

obj = student()
obj.mark()
obj.salary()
obj.dept()


#Hierarchical inheritance

class teacher():
    def tech(self):
        print("Teacher")

class student1(teacher):
    def education(self):
        print("student1")

class student2(teacher):
    def sports(self):
        print("student2")

obj1=student1()
obj2=student2()

obj1.education()
obj1.tech()

obj2.sports()
obj2.tech()

#Hybrid  inheritance

class A():
    def methodA(self):
        print("class A")

class B(A):
    def methodB(self):
        print("class B")

class C(A):
    def methodC(self):
        print("class C")

class D(B,C):
    def methodD(self):
        print("class D")

obj=D()

obj.methodA()
obj.methodB()
obj.methodC()
obj.methodD()










 