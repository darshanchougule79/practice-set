# from abc import ABC, abstractmethod
# class test(ABC):
#     @abstractmethod
#     def sub1(self,sub):
#         pass
#     @abstractmethod
#     def sub2(self,sub):
#         pass
# class info(test):
#     def sub1(self,sub):
#         print(sub)
#     def sub2(self,sub):
#         print(sub)
# x=info()
# x.sub1("python")
# x.sub2("java")
#
# from abc import ABC, abstractmethod
# class Bank(ABC):   #------------>abstract class
#     @abstractmethod #------------->abstract method
#     def __init__(self,name,balance):
#         pass
#     @abstractmethod
#     def Deposit(self,amount):
#         pass
#     @abstractmethod
#     def Withdraw(self,amount):
#         pass
# class info(Bank):       #--------->child class //concraete class
#     def __init__(self,name,balance):
#         self.name=name
#         self.balance=balance
#         print(f'{self.name} balance : {self.balance}')
#     def Deposit(self,amount):
#         self.balance+=amount
#         print(f'after deposit total amount : {self.balance}')
#     def Withdraw(self,amount):
#         self.balance-=amount
#         print(f'after withdraw total : {self.balance}')
# a=info(name='darshan',balance=100)
# a.Deposit(100)
# a.Withdraw(10)
#
# from abc import ABC, abstractmethod
# class Shpping(ABC):
#     @abstractmethod
#     def __init__(self,pname,totalp,price):
#         pass
#     @abstractmethod
#     def Deliver(self,address):
#         pass
#     @abstractmethod
#     def Payment(self,pmode):
#         pass
# class info(Shpping):
#     def __init__(self,pname,totalp,price):
#         self.pname=pname
#         self.totalp=totalp
#         self.price=price
#         print(f'product name {self.pname}')
#         print(f'quntity {self.totalp}')
#         print(f'price {self.price}')
#     def Deliver(self,address):
#         self.address=address
#         print(self.address)
#     def Payment(self,pmode):
#         self.pmode=pmode
#         print(self.pmode)
# x=info('mobile',12,200)
# x.Deliver('kop')
# x.Payment('online')
#
# class Employee(ABC):
#     @abstractmethod
#     def ename(self, name):
#         pass
#     @abstractmethod
#     def erole(self,role):
#         pass
#     @abstractmethod
#     def einfo(self,age,sal,yoe):
#         pass
# class Company(Employee):
#     def ename(self,name):
#         self.ename=name
#         print(name)
#     def erole(self,role):
#         self.erole=role
#         print(role)
#     def einfo(self,age,sal,yoe):
#         self.age=age
#         self.sal=sal
#         self.yoe=yoe
#         print(age,sal,yoe)
# x=Company()
# x.ename("AK")
# x.erole("electician")
# x.einfo(24,12000,3)
#
# class Bank(ABC):
#     @abstractmethod
#     def Balance(self,bal):
#         pass
#     @abstractmethod
#     def Deposit(self, amount):
#         pass
#     @abstractmethod
#     def Withdraw(self, amount):
#         pass
# class Transaction(Bank):
#     def __init__(self,bname,holder_name,IFSC_CODE):
#         self.bname = bname
#         self.holder_name = holder_name
#         self.IFSC_CODE = IFSC_CODE
#
#     def Balance(self,bal):
#         self.balance = bal
#         print(f'bank name is: {self.bname}')
#         print(f'holder name is: {self.holder_name}')
#         print(f'IFSC CODE is: {self.IFSC_CODE}')
#         print(f'total balance: {self.balance}')
#     def Deposit(self, amount):
#         print(f'before deposit amount is: {self.balance}')
#         self.balance += amount
#         print(f'total after deposit balance: {self.balance}')
#     def Withdraw(self, amount):
#         print(f'after withdraw amount is: {self.balance}')
#         self.balance -= amount
#         print(f'avalable balance after withdraw: {self.balance}')
# x=Transaction('SBI','darshan',22334455)
# x.Balance(100)
# x.Deposit(300)
# x.Withdraw(100)
# x.Deposit(300)
# x.Deposit(300)
# x.Withdraw(100)
#
# class Test(ABC):
#     @abstractmethod
#     def __init__(self,name,marks,grade):
#         pass
#     @abstractmethod
#     def data(self,clg_name,location):
#         pass
# class Check(Test):
#     def __init__(self,name,marks,grade):
#         self.name=name
#         self.marks=marks
#         self.grade=grade
#         print(f'student name is {self.name}')
#         print(f'marks is {self.marks}')
#         print(f'grade is {self.grade}')
#     def data(self,clg_name,location):
#         self.cname=clg_name
#         self.location=location
#         print(f'student name is {self.cname}')
#         print(f'location is {self.location}')
# x=Check('darshan',99,'A++')
# x.data('DYP','kolhapur')
#
# class Online_Shopping(ABC):
#     @abstractmethod
#     def clothbrands(self,brand_name):
#         pass
#     @abstractmethod
#     def cloth_price(self,price):
#         pass
#     @abstractmethod
#     def cloth_coler(self,coler_name):
#         pass
#     @abstractmethod
#     def total_amount(self,total_price):
#         pass
# class Customer(Online_Shopping):
#     def clothbrands(self,brand_name):
#         self.brand_name = brand_name
#         print(f'brand_name: {self.brand_name}')
#     def cloth_price(self,price):
#         self.price = price
#         print(f'price: {self.price}')
#     def cloth_coler(self,coler_name):
#         self.coler_name = coler_name
#         print(f'coler_name: {self.coler_name}')
#     def total_amount(self,total_price):
#         self.total_price = total_price
#         print(f'total_price: {self.total_price}')
# x=Customer()
# x.clothbrands('polo')
# x.cloth_price(100)
# x.cloth_coler('red')
# x.total_amount(1200)
#
# class Bank(ABC):
#     @abstractmethod
#     def balance(self,balance):
#         pass
#
#     @abstractmethod
#     def deposit(self, amount):
#         pass
#     @abstractmethod
#     def withdraw(self, amount):
#         pass
# class Transaction(Bank):
#     def __init__(self,bname,acno):
#         self.bname=bname
#         self.acno=acno
#     def balance(self,balance):
#         self.balance=balance
#     def deposit(self, amount):
#         print(f'your balance before deposit is: {self.balance}')
#         self.balance+=amount
#         print(f'balence after deposit: {self.balance}')
#     def withdraw(self, amount):
#         self.amount=amount
#         if self.amount <= self.balance:
#             self.balance -= amount
#         else:
#             print("You don't have enough money to withdraw")
#
# x=Transaction('SBI',1233)
# x.balance(100)
# x.deposit(100)
# x.withdraw(1000)







