# Student Management System
print("---------------Student Management System---------------")

class Student:
    def __init__(self, name, roll_no, department, year, c1, c2, c3, c4, c5, c6, c7, c8, SGPA):
        self.name = name
        self.roll_no = roll_no
        self.department = department
        self.year = year
        self.c1 = c1
        self.c2 = c2
        self.c3 = c3
        self.c4 = c4
        self.c5 = c5
        self.c6 = c6
        self.c7 = c7
        self.c8 = c8
        self.SGPA = SGPA

stud = []

def SGPA(c1,c2,c3,c4,c5,c6,c7,c8):
    return (c1*3+c2*3+c3*3+c4*3+c5*3.5+c6*3+c7+c8)/20.5

def print_result(i):
    print("*"*20)
    print("REPORT CARD\n\n")
    print("NAME : ",stud[i].name)
    print("ROLL NO : ",stud[i].roll_no)
    print("DEPARTMENT : ",stud[i].department)
    print("YEAR : ",stud[i].year,"\nGrades:-")
    print("COMPUTER PROGRAMMING = ",stud[i].c1)
    print("RESERVOIR ENGINEERING = ",stud[i].c2)
    print("ENGINEERING MATHEMATICS 1 = ",stud[i].c3)
    print("EARTH SCIENCE = ",stud[i].c4)
    print("MANUFACTURING PROCESSES = ",stud[i].c5)
    print("UNDERSTANDING HUMAN BEHAVIOUR = ",stud[i].c6)
    print("RESERVOIR ENGINEERING LAB = ",stud[i].c7)
    print("COMPUTER PROGRAMMING LAB = ",stud[i].c8, "\n")
    print("SGPA = ",stud[i].SGPA)
    print("*"*20)   

alpha = True

while alpha==True:

    print("-"*30)
    print("Select the operation you want to perform\n")
    print("1 --> Add Student")
    print("2 --> View all students")
    print("3 --> Check Result")
    print("4 --> Exit")
    print("-"*30)
    choice = input("Enter your choice")

    if choice=="1":

        print("-"*30)
        print("Enter the following details of the student :-")
        name = input("Enter name of the student : ")
        roll_no = input("Enter the roll no of the student : ")
        department = input("Enter the department of the student : ")
        year = input("Enter the year of graduation : ")
        print("-"*20)

        print("Enter the grades : ")
        print("A+ = 10", end="\t")
        print("A  = 9 ")
        print("B+ = 8 ", end="\t")
        print("B  = 7 ")
        print("C+ = 6 ", end ="\t")
        print("C  = 5 ")
        print("-"*20)
        print("Enter the marks of student in the following courses:- ")
        c1 = int(input("Enter marks in COMPUTER PROGRAMMING = "))
        c2 = int(input("Enter marks in RESERVOIR ENGINEERING = "))
        c3 = int(input("Enter marks in ENGINEERING MATHEMATICS 1 = "))
        c4 = int(input("Enter marks in EARTH SCIENCE = "))
        c5 = int(input("Enter marks in MANUFACTURING PROCESSES = "))
        c6 = int(input("Enter marks in UNDERSTANDING HUMAN BEHAVIOUR = "))
        c7 = int(input("Enter marks in RESERVOIR ENGINEERING LAB = "))
        c8 = int(input("Enter marks in COMPUTER PROGRAMMING LAB = "))

        s = Student(name, roll_no, department, year, c1, c2, c3, c4, c5, c6, c7, c8, SGPA(c1,c2,c3,c4,c5,c6,c7,c8))
        stud.append(s)
        print("-"*20)


    elif choice=="2":
        for i in range(len(stud)):
            print(i+1, stud[i].name, stud[i].roll_no)


    elif choice=="3":
        k = input("Enter the roll no of the student to check result : ")
        tmp = False
        for i in range(len(stud)):
            if(stud[i].roll_no == k):
                tmp = True
                print_result(i)
        if(tmp == False): print("No such roll no found!")

    elif choice=="4":
        alpha = False
