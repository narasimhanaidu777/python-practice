class student:              #class
    def __init__(self,name,age,rollno,dob):
        self.name = name
        self.age = age
        self.rollno = rollno
        self.dob = dob

s1 = student('mahesh', 20, 35, '01/01/2000')
s2 = student('suresh', 21, 36, '02/02/2001')
s3 = student('rajesh', 22, 37, '03/03/2002')
s4 = student('nani', 23, 38, '04/04/2003')


print(s1.name)
print(s2.dob)
print(s3.age)
print(s4.rollno)

class bankaccount:
    def __init__ (self,accno,name,balance,acctype):
        self.accno = accno
        self.name = name
        self.balance = balance
        self.acctype = acctype

b1 = bankaccount(12345,'mahesh',10000,'zero')
b2 = bankaccount(12356,'naidu',200000,'current')
b3 = bankaccount(12367,'suresh',300000,'savings')

print(b1.balance)
print(b2.name,b2.acctype)
print(b3.accno,b3.name,b3.balance,b3.acctype)

#--------------------- Methods in a class ---------------------

class students:
    collage = 'sandip university'      #class variable
    def __init__(self,name,age,prn,branch):
        self.name = name
        self.age = age
        self.prn = prn
        self.branch = branch

    def greet(self):
        print(f'welcome to {self.collage} {self.name} your prn is { self.prn}')

u1 = students('mahesh', 20, 230105131421, 'cyber')
u2 = students('nani', 21, 230105131388, 'cse')
u3 = students('suresh', 22, 230105131422, 'it')


u1.greet()

# --------------------- Different methods in class ---------------------

class Student:
    college = "Sandip University"   # class attribute

    def __init__(self, name, age, prn, branch):
        self.name = name
        self.age = age
        self.prn = prn
        self.branch = branch
        self.marks = 0

    def greet(self):
        print(f"Welcome {self.name} to {self.college}")

    def update_marks(self, marks):
        self.marks = marks

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"PRN: {self.prn}")
        print(f"Branch: {self.branch}")
        print(f"Marks: {self.marks}")

    def is_pass(self):
        if self.marks >= 40:
            print("Result: Pass")
            print(f"Congratulations {self.name}! You have passed the exam.")
        else:
            print("Result: Fail")
            print(f"Sorry {self.name}, you have failed the exam. do hard work next time!")


s1 = Student("Mahesh", 20, 230105131421, "Cyber")

s1.greet()
s1.update_marks(39)
s1.display_details()
s1.is_pass()            


