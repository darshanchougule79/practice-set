from os import name
# class student:
#     name="darshan"
#     school_name="CHC"
#     marks=97
#     def data(self):
#         print(f'name---> {self.name}')
# x=student()
# x.data()

# class Darshan:
#     name='om'
#     age=23
#     salary=1000000
#     loc='pune'
# e=Darshan()
# print(e.age)
# print(e.salary)
# class om:
#     name='darshan'
#     age=23
# e=om()
# e1=om()
# #before modify
# print(om.age)
# print(e.age)
# print(e1.age)
# print()
# #after modify in main class
# om.age=18
# print(om.age)
# print(e.age)
# print(e1.age)
# print()
# #update in one object
# e.age=20   #lost the connection between main class and modify object variable
# print(om.age)
# print(e.age)
# print(e1.age)
# print()
# #again update after modify the object
# om.age=23
# print(om.age)
# print(e.age)
# print(e1.age)
# class amazon:
#     pname='iphone'
#     color='blue'
#     stock=5
#     def info(self):
#          print(f'name is {self.pname},'
#           f'color is {self.color},'
#           f'stock is {self.stock}')
# e=amazon()
# amazon.info(e) ##--->pass in brackets object name with using through class
#
# class check:
#     def palindrome(self,n):
#         if n == n[::-1]:
#             print('pali')
#         else:
#             print('not pali')
# a=check()
# a.palindrome('madam')

# class bank:
#     def account(self,name,balance):
#         self.name = name
#         self.balance = balance
#     def deposit(self,amount):
#         print(f'before deposit: {self.balance}')
#         self.balance += amount
#         print(f'after deposit: {self.balance}')
#     def withdraw(self,amount):
#         print(f'before withdraw: {self.balance}')
#         self.balance -= amount
#         print(f'after withdraw: {self.balance}')
#     def display_balance(self):
#         print(f'name: {self.name}')
#         print(f'balance: {self.balance}')
# x=bank()
# x.account('John',10000000)
# x.deposit(34000)
# x.withdraw(99000)
# x.display_balance()
# class student:
#     def information(self,name,school_name,marks,subject):
#         self.name=name
#         self.school_name=school_name
#         self.marks=marks
#         self.subject=subject
#     def Grade(self):
#         if self.marks>=90:
#             return "A+"
#         elif self.marks>=85:
#             return "A"
#         elif self.marks>=70:
#             return "B+"
#         elif self.marks>=65:
#             return "B"
#         elif self.marks>=50:
#             return "C"
#         else:
#             return "FAIL"
#     def results(self):
#         print(f'name---> {self.name},'
#               f'school_name---> {self.school_name},'
#               f'marks---> {self.marks}')
#         print(x.Grade())
# x=student()
# x.information('darshan','CHC',94,'Python')
# print(x.Grade()) ###here use print because in grade we use return keyword
# x.results()
#1
# class Person:
#     def about(self,name,age):
#         self.name = name
#         self.age = age
#
#     def details(self):
#         print(self.name,self.age)
# x = Person()
# x.about('darshan',23)
# x.details()
#2
# class dog:
#     name='bond'
#     breed='pomeleen'
#     def details(self):
#         print(self.name)
#         print(self.breed)
# d=dog()
# d.details()
#3
# class fan:
#     def store(self,brand,price):
#         print(brand,price)
# x=fan()
# x.store("apple",100)
# #4
# class emp:
#     def main(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def details(self):
#         print(self.name)
#         print(self.salary+5000)
# x=emp()
# x.main('darshan',180000)
# x.details()
#5
# class gameplayer:
#     def details(self,name,score):
#         self.name=name
#         self.score=score
#     def totalscore(self,add):
#         self.score+=add
#     def display(self):
#         print(self.name)
#         print(self.score)
# x=gameplayer()
# x.details("Bob",100)
# x.totalscore(40)
# x.display()
#6
# class bank:
#     def accout(self,name,balance):
#         self.name=name
#         self.balance=balance
#     def deposit(self,amount):
#         self.balance+=amount
#     def withdraw(self,amount):
#         self.balance-=amount
#     def display(self):
#         print(self.name)
#         print(self.balance)
# x=bank()
# x.accout('darshan',250000)
# x.deposit(100)
# x.display()
#7
# class mobile:
#     def info(self,brand,price):
#         self.brand = brand
#         self.price = price
#     def priceup(self,up):
#         self.price+=up
#     def pricedown(self,down):
#         self.price-=down
#     def final(self):
#         print(f'{self.brand}'
#               f',{self.price}')
# x=mobile()
# x.info('mi',13000)
# x.pricedown(50)
# x.priceup(100)
# x.final()
#8
# class account:
#     def info(self,acno,balance):
#         self.acno = acno
#         self.balance = balance
#     def check(self):
#         print(self.acno,self.balance)
# x = account()
# x.info(123456,2587000)
# x.check()
#10
# class marks:
#     def info(self,m1,m2,m3):
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
#     def total(self):
#         self.total = self.m1 + self.m2+self.m3
#         print(self.total)
#     def avg(self):
#         self.avg = self.total/3
#         print(self.avg)
# x=marks()
# x.info(46,57,87)
# x.total()
# x.avg()
#
# class exam:
#     date='23-mar-2026'  #class variable
#     @classmethod
#     def sub1(cls):
#         print(cls.date)
#     @classmethod
#     def sub2(cls):
#         print(cls.date)
#     @classmethod
#     def sub3(cls):
#         print(cls.date)
#     @classmethod
#     def sub4(cls):
#         y=cls()
#         y.date='1-3-2309'
#         print(y.date)
#
# x=exam()
# x.sub1()
# x.sub2()
# x.sub3()
# x.sub4()
# class show:
#     @classmethod
#     def demo(cls):
#         print(cls)
# x=show()
# x.demo()
# show.demo()
#
# class student:
#     def __init__(self):
#         print("hello")
# s=student()  #run only with object cration
#student.__init__(s) #-----> calling manually by using class name
#
# class amazon:
#     def __init__(self):
#         self.product_name='phone'
#         self.total_product=233
#         self.amount=2000
#         self.color='white'
#         self.address='pune'
#         print(self.product_name)
#         print(self.total_product)
#         print(self.amount)
#         print(self.color)
#         print(self.address)
#         print()
#     def print_info(self):
#         print(self.product_name)
#         print(self.total_product)
#         print(self.amount)
#         print(self.color)
#         print(self.address)
#         print()
# x=amazon()
# x.print_info()
# x.__init__()