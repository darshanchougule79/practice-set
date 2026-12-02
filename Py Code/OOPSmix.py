# from abc import ABC,abstractmethod
# class Vehical(ABC):
#     @abstractmethod
#     def start(self):
#         pass
# class Car(Vehical):
#     def __init__(self,make,model,year):
#         self.make = make
#         self.model = model
#         self.year = year
#     def Getter(self):
#         return [self.make,self.model,self.year]
#     def setter(self,year):
#         if year>0:
#             self.year=year
#         else:
#             print("year must be greater than 0")
#     def start(self):
#         print(self.make)
#     def moving(self):
#         print(self.make,self.model)
# class bike(Vehical):
#     def start(self):
#         print('bike start')
#     def moving(self):
#         print('bike moving')
# c=Car('bmw','gls',2025)
# print(c.Getter())
# c.setter(2024)
# print(c.Getter())
# c.start()
# c.moving()
# print()
# b=bike()
# b.start()
# b.moving()
#
# from abc import ABC, abstractmethod
# class user(ABC):
#     @abstractmethod
#     def get_role(self,uname):
#         pass
# class Customer(user):
#     def get_role(self):
#         return "Customer"
# class Admin(user):
#     def get_role(self):
#         return "Admin"
# x=Customer()
# print(x.get_role())
# y=Admin()
# print(y.get_role())


