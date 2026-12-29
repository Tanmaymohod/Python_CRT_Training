"""
OOP Quessionaier

Software devlopment life cycle (Understanding)
Solid Principle , Acid property
class , object , constructor

difference function and method
what is constructor & why is construct use
static and non static method
waht is instance veriable and how is it used
types of variable instance , class , static


"""

"""
we  use camlecase to identify the class when giving class name ex. class New:

function = outside the function
method  = inside the class using object and dot 
object = (runtime entity ) calculate how much memory is requied for this Program or task
        it automatically calls default constructor 
constructor provides hexcode to the object and not addresss
instance memory creates seprate memor for all object and return address to the object
instance are used in trees , graph where it creates new memory it helps with managing in these algos
it is a object dependent it depend on an object and creates seprate memory for all object 
static variable does not depend on the object (in class outside the method)
@satticmethod it is a decorater whis is use to tell interpreter it is a static method and it does not depend on the object
it does not need the __init__ , self

"""
"""
class New:
    x = 10
    def display(self): # data member inside of a classs
        print("hello Python") # data  member function of a class
obj = New() #intialize the class to the object
obj.display() # call the method display
print(obj.x)
"""


"""class New:
    def __init__(self): #constructor declaration
        print("Constructor allways execute first")
    def show(self): # member function inside of a class
        print("Welcome to class level programming")

obj = New() # creates an object 
# print (obj) and calls default constructor
obj.show()
obj1 = New()"""

# Parameterized constructor
"""
class Hod:
    def __init__(self,name,mobile_no,email_id): # Parameterized Constructor
        self.email = email_id
        self.name = name
        self.mobilno = mobile_no

    def show(self):
        print("name : ", self.name)
        print("email : ", self.email)
        print("mobile no: ", self.mobilno)

obj = Hod("Tanmay",1234567890,"tanmaymohod@gmail.com")
obj.show()
"""

# Instance Variable
'''
class New:
    def __init__(self):
        self.a = 10

obj1 = New()
obj2 = New()
obj3 = New()
obj1.a = 20
print(obj1.a)
print(obj2.a)
print(obj3.a)

print(id(obj1.a))
print(id(obj2.a))
print(id(obj3.a))

print(obj1)
print(obj2)
print(obj3)

'''
#static variabke
"""
class New:
    a = 10

    def __init__(self):
        self.name = "tanmay"

obj1 = New()
obj2 = New()
obj3 = New()
New.a =50
print(obj1.a)
print(obj1.name)
"""
# one static veriable = one memory

"""
class College:
    collegename = "Modern College"

    def __init__(self):
        self.studentname = "Tanmay"

principle = College()
teacher = College()
accountant = College()
print("Principle = ",principle.collegename , " ", principle.studentname)
print("Teacher = ",teacher.collegename , " ", teacher.studentname)
print("Principle = ",accountant.collegename , " ", accountant.studentname)
College.collegename = "HBD"
principle.studentname = "Moin"
print("Principle = ",principle.collegename , " ", principle.studentname)
print("Teacher = ",teacher.collegename , " ", teacher.studentname)
print("Principle = ",accountant.collegename , " ", accountant.studentname)
"""

"""
where we can declare static variable?
inside a class but outside the method
in a constructor by using class name
in a instance method by using class name 
in a class method by using class name or cls (control line statment) variable
static method by using class name 

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

how do we accept static variable?
inside the instance method using self or 
"""
#Static Method
"""
class Student:
#by using class name we can accesss sattic method
    @staticmethod #Decorater (info on top of this file)
    def get_personal_detail(first_name,last_name):
        print("Your Personal Details ", first_name,last_name)

    @staticmethod
    def contact_detail(mobile_no,roll_no):
        print("Your Contact Details ", mobile_no,roll_no)
Student.get_personal_detail("Tanmay","Mohod")
Student.contact_detail(134567890,100)
"""
"""
#declaration instance variable outside a class by using object
class Student:
    def __init__(self): # constructor
        self.s_name = "Tanmay"
        self.s_rollno = 101 #declaring a instance variable inside a constructor

    def getdata(self):
        self.s_mb = 1234567890 #declaring a instance variable inside a method

obj = Student()
obj.getdata()
del obj.s_mb
obj.s_branch = "AI&DS" #adding instance variable by using object
print(obj.__dict__) # it prints data in object as dictionary key and value
"""

