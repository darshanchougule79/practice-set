
# class Pages:
#     def __init__(self, no_pages):
#         self.pages =no_pages
#     def __add__(self, other):
#         print( self.pages + other.pages)
#     def __str__(self):
#         return f' Pages: {self.pages}'
#
# s=Pages(5)
# s1=Pages(5)
# s+s1
#
# class Point:
#     def __init__(self,pages):
#         self.pages = pages
#     def __add__(self,other):
#         return self.pages+other.pages
#     def __sub__(self,other):
#         return self.pages-other.pages
#     def __mul__(self,other):
#         return self.pages*other.pages
#     def __truediv__(self,other):
#         return self.pages/other.pages
#     def __floordiv__(self,other):
#         return self.pages//other.pages
# s=Point(6)
# d=Point(12)
# print(s+d)
# print(s-d)
# print(d*s)
# print(s/d)
# print(d//s)
#
# class Total:
#     def __init__(self, a, b):
#         self.a = a
#         self.b = b
#     def __add__(self, other):
#         return Total(self.a+other.a,self.b+other.b)
# s=Total(12,34)
# d=Total(3,2)
# print(s+d)
#
# class Total:
#     def __init__(self,x,y):
#         self.x = x
#         self.y = y
#     def __mul__(self,other):
#         return self.x * other.x,self.y*other.y
# v=Total(3,2)
# v1=Total(3,3)
# print(v*v1)
#-------------------operater overloading ---------------->
# class Magic:
#     def __init__(self,a,b):
#         self.x =a
#         self.y =b
#     def __add__(self,other):
#         return Magic(self.x + other.x, self.y + other.y)
#     def __sub__(self,other):
#         return self.x - other.x, self.y - other.y
#     def __mul__(self,other):
#         return self.x * other.x, self.y * other.y
#     def __truediv__(self,other):
#         return self.x / other.x, self.y / other.y
#     def __floordiv__(self,other):
#         return self.x // other.x, self.y // other.y
#     def __eq__(self,other):
#         return self.x == other.x and self.y == other.y
#     def __gt__(self,other):
#         return self.x > other.x and self.y > other.y
#     def __lt__(self,other):
#         return self.x < other.x and self.y < other.y
#     def __mod__(self, other):
#         return self.x % other.x, self.y % other.y
#     def __pow__(self, other):
#         return self.x ** other.x , self.y ** other.y
#     def __str__(self):
#         return f'first result: {self.x}, second result: {self.y}'
# t=Magic(1,2)
# t1=Magic(3,4)
# print(t+t1)
# print(t-t1)
# print(t*t1)
# print(t/t1)
# print(t//t1)
# print(t%t1)
# print(t**t1)
# print(t>t1)
# print(t<t1)
#-------------------->duck type using lopping but it  dont know which class will run --------------
# class dog:
#     def sound(self):
#         print("I'm a dog")
# class cat:
#     def sound(self):
#         print("I'm a cat")
# class goat:
#     def sound(self):
#         print("I'm a goat")
# data=[dog(),cat(),goat()]
# for i in data:
#     i.sound()
#------------------------------using fuction--------->
# class dog:
#     def sound(self):
#         print("I'm a dog")
# class cat:
#     def sound(self):
#         print("I'm a cat")
# a=dog()
# b=cat()
# def main(x):
#     x.sound()
# main(a)
# main(b)
# #---------->without creating object
# main(dog())
# main(cat())
#---------------->using fuctions---------------
# class File:
#     def read(self):
#         print("reading file")
# class PDF:
#     def read(self):
#         print("reading PDF")
# class News:
#     def read(self):
#         print("reading news")
# def main(x):
#     x.read()
# a=File()      #without crating object  -----> main(File())
# b=PDF()        #------->main(PDF())
# c=News()        #----------------main(News())
# main(a)
# main(b)
# main(c)
#--------------------------using looping also right <---------------
# class dog:
#     def sound(self):
#         print("dog")
# class cat:
#     def sound(self):
#         print("cat")
# class goat:
#     def sound(self):
#         print("goat")
# main=[dog(),cat(),goat()]
# for i in main:
#     i.sound()
#
# class CreditCard:
#     def pay(self, name,amount):
#         self.name = name
#         self.amount = amount
#         print(f'name is {self.name}, '
#               f'amount is {self.amount}')
# class Phonepay:
#     def pay(self, name,amount):
#         self.name = name
#         self.amount = amount
#         print(f'name is {self.name}, '
#               f'amount is {self.amount}')
# class Paypal:
#     def pay(self, name,amount):
#         self.name = name
#         self.amount = amount
#         print(f'name is {self.name}, '
#               f'amount is {self.amount}')
# # main=[CreditCard(),Phonepay(),Paypal()]
# # for i in main:
# #     i.pay('dashan',1000)  #-----using looping but better way go to fuctions
# def main(x):
#     x.pay('darshan',100)
# main(CreditCard())
# main(Phonepay())
# main(Paypal()) #---using fuction without crating object---
# a=CreditCard()   #-------using function with object----
# b=Phonepay()
# c=Paypal()
# main(a)
# main(b)
# main(c)
# #
# class dog:
#     def sound(self):
#         print("I'm a dog")
# class cat:
#     def sound(self):
#         print("I'm a cat")
# def main(x):
#     x.sound()
# main(cat())
# main(dog())
#
# class PDF:
#     def read(self):
#         print("Reading PDF")
# class file:
#     def read(self):
#         print("Reading file")
# class news:
#     def read(self):
#         print("Reading news")
# def main(x):
#     x.read()
# main(PDF())
# main(file())
# main(news())
#
# class human:
#     def fly(self):
#         print("Human fly")
# class airoplane:
#     def fly(self):
#         print("Airoplane fly")
# class bird:
#     def fly(self):
#         print("Bird fly")
# def main(x):
#     x.fly()
# main(human())
# main(airoplane())
# main(human())
#
# class shopping:
#     def payment(self,amount):
#         self.amount = amount
#         print(f'total payment{self.amount}')
# class order:
#     def payment(self,amount):
#         self.amount = amount
#         print(f'total payment{self.amount}')
# class Payment:
#     def payment(self,amount):
#         self.amount = amount
#         print(f'total payment{self.amount}')
# def main(x):
#     x.payment(10000)
# main(shopping())
# main(order())
# main(Payment())







