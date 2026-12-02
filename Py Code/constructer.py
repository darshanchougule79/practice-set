# --------->
#------------------->method/constructer overloading------------->
# class Dim:
#     def __init__(self):
#       print("constructor1")
#     def __init__(self, a):
#         print("constructor2")
#     def __init__(self,a=0 ,b=0):
#         print("constructor3")
# d = Dim(10)
#
#----->default constructer drawback we can't change value hence we can parameterized
# class Bank:
#     def __init__(self):
#         self.bname='sbi'
#         self.name='darshan'
#         self.acno=12345
#         self.balance=100000
#         self.adress='kop'
#         print(self.bname,self.name,self.acno,self.balance,self.adress)
# d=Bank()
# print()
# d1=Bank()
#
#case2 without calling info method only object creating
# class Bank:
#     def __init__(self):
#         self.bname='sbi'
#         self.name='darshan'
#         self.acno=12345
#         self.balance=100000
#         self.adress='kop'
#         self.info()      #----------->here we this for without calling default parameter
#     def info(self):
#         print(f'your bank name is {self.bname}'
#               f'your bank account number is {self.acno}'
#               f'your balance is {self.balance}'
#               f'your address is {self.adress}')
# d=Bank()
#
#------------>parameterized constructer for modification
# class bank:
#     def __init__(self):
#         self.balance = 00
#     def deposit(self, amount):
#         print(f'before deposit: {self.balance}')
#         self.balance+=amount
#         print(f'after deposit: {self.balance}')
#     def withdraw(self, amount):
#         print(f'before withdraw: {self.balance}')
#         self.balance-=amount
#         print(f'after withdraw: {self.balance}')
# d=bank()
# d.deposit(10000)
# print()
# d.withdraw(1000)
#
# class Constructer:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
#         self.info()
#     def info(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
#         print("Marks:",self.marks)
# s=Constructer('darshan','24',300)
#
# class Shopping:
#     def __init__(self,pname,price,qty):
#         self.pname=pname
#         self.price=price
#         self.qty=qty
#         print(f'product name is {self.pname}')
#         print(f'total price is {self.price}')
#         print(f'total quantity is {self.qty}')
# a=Shopping('mobile','10',15)
#






