"""
How To create empty class

class ClassName:
    ...

"""

"""
How to create object
syntax:--->

new_var_name=ClassName()
"""

"""
class and object syntax

class ClassName:
    ...
new_var_name=ClassName()
"""
'''
class Test:
    ...
t=Test()
'''
"""
class----->keyword
Test----> Name of the class
t--->object_name
"""

'''
# name = "ABC"  #normal variable

class Student:

    name="ABC"  #-----> class_variable
    age=21      #-----> class_variable
    SID="A123"  #-----> class_variable

s=Student()  #object_creation
# print(name) #NameError: name 'name' is not defined
"""
#How to access class variable outside the class
#ans----> By useing Two ways

         1.by useing ClassName
         2.by useing object
"""
#How to access class variable outside the class
#By useing className (way1)
print(Student.name)  #className.var_name
print(Student.age)
print(Student.SID)

#How to access class variable outside the class
#By useing object(way2)
print(s.name)   #object.var_name
print(s.age)
print(s.SID)
'''

'''
class Employee:
    name="Rock"
    sal=10000
    dept="IT"
e=Employee()
print(Employee.__dict__)
'''


# class Employee:
#     """Employee Information"""
#     name = "Rock"
#     sal = 10000
#     dept = "IT"
#
#
# e = Employee()

'''
class Student:
    """Student Exam information"""
    sub1="Python"
    exam_date="23/6/26"
    time="11:30"
s=Student()
# print(Student.__doc__)
help(Student)
'''
'''
class Data:
    ...
d=Data()
d1=Data
print(d) #<__main__.Data object at 0x00000219F3D570E0>
print()
print(d1) #<class '__main__.Data'>
'''
"""
            Point--->1
-------------------------------------------------
if we done any Modification in Main class it will
effected for both object

           Point---->2
if we done any Modification In one object it will
effected for Particular object it will won't
effected for Main class and other object.

          Point---->3

if we done again Modification In main class
it will effected for Main class and other object
but where we done separate modification in one objet
it will won't effected.


"""


# class Demo:
#     a = 10
#     b = 20
#
#
# d = Demo()
# d1 = Demo()
# print("Before Modification data")
# print(Demo.a)
# print(d.a)
# print(d1.a)
# print()
# print("After Modification data")
# Demo.a = 900  # ClassName.var_name=value
# print(Demo.a)
# print(d.a)
# print(d1.a)
#
# print()
# print("Before Modification In one object data")
# print(Demo.a)  # 900
# print(d.a)  # Python
# print(d1.a)  # 900
#
# print()
# print("After Modification In one object data")
# # object.var_name=value
# d.a = "Python"
# print(Demo.a)
# print(d.a)
# print(d1.a)
# print()
# print("Again Modification In Main Class")
# Demo.a = "SQL"
# print(Demo.a)  # SQL
# print(d.a)  # python
# print(d1.a)  # SQL
#methods in oops

#----->1]instance method - A METHOD it wil accept first argument as object address is self kayword
# it always poiting to object and we can use by the help of object like --> a
#
# class Demo:
#     def show(self):
#         print('ok done')
# a=Demo()
# a.show() #------> use always with object in instance method
# Demo.show() #-----> not use with class name in instance method
# class Flipkart:
#     def info(self,pname,price,**kwargs):
#         print(pname)
#         print(price)
#         print(kwargs)
# q=Flipkart()
# q.info('mobile',100,color='red')
# Flipkart.info(q,'mobile',100,color='red')

#------>without parameter
# class School:
#     def info(self):
#         self.name='darshan'
#         self.marks=90
#         print(f'im {self.name},{self.marks}')
# x=School()
# x.info()
#
# #----->with parameter
# class School:
#     def info(self,name,marks):
#         self.name=name
#         self.marks=marks
#         print(f'im {self.name},{self.marks}')
# x=School()
# x.info('darshan',60)
#
# class std:
#     name='dar'
#     clg='dyp'
#     def show(self):
#         print(self.name)
#         print(self.clg)
# x=std()
# x.name='om'
# std.show(x)
# std.clg='chc'
# x.show()
#------->call through self means object
# class shop:
#     pname='laptop'
#     color='blue'
#     amount=100
#     total_product =4
#     def show(self):
#         print(f'product name: {self.pname} \n color: {self.color} \n amount: {self.amount}' )
# x=shop()
# #modification throuth object
# shop.pname='mobile'
# x.show()
# shop.show(x)#
# #----->call theough calass name
# class shop:
#     pname='laptop'
#     color='blue'
#     amount=100
#     total_product =4
#     def show(self):
#         print(f'product name: {shop.pname} \n color: {shop.color} \n amount: {shop.amount}' )#--->modify through
#         #
# x=shop()
# #modification throuth object
# shop.pname='mobile'  #calling in print through class and modify through class and calling in out through object not effect
# x.show()
# shop.show(x)

#----------------->2]class method------------------>
# class demo:
#     @classmethod
#     def Show(cls):
#         print(cls)
# demo.Show()
# x=demo()
# x.Show()
#
# class Employee:
#     game='football'
#     @classmethod
#     def show(cls):
#         print(f'game name is{Employee.game}')  #-->by class name call
# Employee.show() #--# >by class name
# x=Employee()
# x.show() #----->by object
# #
# class Employee:
#     game='football'
#     @classmethod
#     def show(cls):
#         print(f'game name is{cls.game}') #--->by cls call
# Employee.show() #--# >by class name
# x=Employee()
# x.show() #----->by object
# class demo:
#     y=100
#     @classmethod
#     def show(cls):
#         demo.y=300
#         print(cls.y)
#----------->modification class method
# class data:
#     y=455
#     @classmethod
#     def get(cls):
#         data.y=400    #modify by class name
#         print(data.y)
# data.get()

# class data:
#     y=455
#     @classmethod
#     def get(cls):
#         cls.y=400   #modify throuth cls
#         print(cls.y)
# data.get()
#
# class data:
#     y=455
#     @classmethod
#     def get(cls,new):
#         cls.y=new   #modify throuth parameter
#         print(cls.y)
# data.get(4000)
#
# class exam:
#     date='23-mar-2026'  #class variable
#     @classmethod
#     def sub1(cls):
#         print(cls.date)
#     @classmethod
#     def sub2(cls):
#         d=cls()   #-------- #only for sub2
#         d.date='17-apr-2027'  ##------>only for sub2
#         print(d.date)   #----#only for sub2
#     @classmethod
#     def sub3(cls):
#         print(cls.date)
#     @classmethod
#     def sub4(cls):
#         y=cls()   #------->#only for sub4
#         y.date='1-3-2309'    #------->#only for sub4
#         print(y.date)      #------->#only for sub4
#
# x=exam()
# x.sub1()
# x.sub2()
# x.sub3()
# x.sub4()
#
# class show:
#     @classmethod
#     def demo(cls):
#         print(cls)
# x=show()
# x.demo()
# show.demo()

#
#--------------->3]staticmethod---------------->
#
# class demo:
#     @staticmethod
#     def show(a,b):
#         return a+b
#
#     @staticmethod
#     def sub(a,b):
#         return a - b
#
#     @staticmethod
#     def sho(a, b):
#         return a * b
#
#     @staticmethod
#     def sh(a, b):
#         return a / b
#
# d=demo()
# print(d.show(2,4))
# print(d.sh(3,6))
# print(d.sub(4,2))
# print(d.sho(5,45))
#
# class check:
#     @staticmethod
#     def palindrome(n):
#         if n == n[::-1]:
#             print('pali')
#         else:
#             print('not pali')
# a=check()
# a.palindrome('madam')
# a.palindrome('darshan')
#
# class coolection:
#     bank='sbi'
#     def data(self):
#         print(f'your bank name is {self.bank}')
#     @classmethod
#     def dedmo(cls):
#         print(f'your bank name is {cls.bank}')
#     @staticmethod
#     def show():
#         print(f'your bank name is {coolection.bank}')
# d=coolection()
# d.data()
# d.dedmo()
# d.show()
#









