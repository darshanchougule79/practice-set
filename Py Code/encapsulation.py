#---------public-------
# class spam:
#     z=100
#     def demo(self):
#         print(self.z)
# v=spam()
# spam.demo(v)  #---using class name
# v.demo()      #----usimg object
#------------------------protected---------------------------->
# class Bank:
#     _bankname='sbi'
#     def _info(self):
#         print(self._bankname)
# x=Bank()
# x._info()
# x._bankname='icici'  #------updation---
# x._info()
#-----------------------------------private+protected-----------
# class Holder:
#     def __init__(self,bank_name,balance,name):
#         self.bank_name = bank_name
#         self._balance = balance
#         self._name = name
#     def Getter(self):
#         return self.bank_name ,self._balance,self._name #-----------getting the value inside the class
#     def Setter(self,bank,newname,newbalance):
#         self.bank_name=bank
#         self._name=newname
#         self._balance=newbalance
# z=Holder("bob",1000000,"darshan")
# print(z.Getter())
# z.Setter('sbi','darsn',2000000)
# print(z.Getter())
#
# class Test:
#     def __init__(self,name,sub,marks):
#         self.name = name
#         self._sub = sub
#         self.__marks = marks
#     @property  #getter method
#     def data(self):
#         return (getattr(self,"name",'name is misssing'), #public
#                 getattr(self,"_sub","sub is missing"), #protected
#                 getattr(self,"_Test__marks","marks is missing")) #private
#     @data.setter
#     def data(self,x):  #x parameter pointing all parameter
#         self.name,self._sub,self.__marks = x
#     @data.deleter
#     def data(self):
#         del self._sub
#         del self.__marks
# s=Test('darshan','python',102)
# print(s.data)   #getter
# s.data=('da','java',106)  #-----setter
# print(s.data)     #-------setter output
# del s.data        #-------deleter
# print(s.data)     #-------deleter calling in property
#------------------>rev 2nd time
# class Test:
#     def __init__(self,name ,sub,marks):
#         self.name = name
#         self._sub = sub
#         self.__marks = marks
#     def Getter(self):
#         return (getattr(self,"name",'missing the name'),
#                 getattr(self,"_sub",'missing the sub'),
#                 getattr(self,"_Test__marks",'missing the marks'))
#     def Setter(self,name,sub,marks):
#         self.name = name
#         self._sub = sub
#         self.__marks = marks
#     def deleter(self):
#         del self.name
#         del self._sub
#         del self.__marks
# x=Test('darshan','py',109)
# print(x.Getter())
# x.Setter('darshan','java',99)
# print(x.Getter())
# x.deleter()
# print(x.Getter())
# #
# class bank:
#     def __init__(self,bank_name,pin):
#         self.bank_name = bank_name
#         self.pin = pin
#     def Getter(self):
#         return (getattr(self,'bank_name','valuse are delete'),getattr(self,'pin','valuse are delete'))
#     def Setter(self,new_bank_name,new_pin):
#         self.bank_name = new_bank_name
#         self.pin = new_pin
#     def Deleter(self):
#         del self.bank_name
#         del self.pin
# x=bank('sbi',1234)
# print(x.Getter())
# x.Setter('hdfc','4321')
# print(x.Getter())
# x.Deleter()
# print(x.Getter())
#
# class Student:
#     def __init__(self,name,total_marks,grede):
#         self._name = name
#         self._total_marks = total_marks
#         self._grede = grede
#     def Getter(self):
#         return (getattr(self,'_name','name is missing'),
#                 getattr(self,'_total_marks','marks is missing'),
#                 getattr(self,'_grede','grede is missing'))
#     def Setter(self,new_name,new_total_marks,new_grede):
#         self._name = new_name
#         self._total_marks = new_total_marks
#         self._grede = new_grede
#     def Deleter(self):
#         del self._name
#         del self._total_marks
#         del self._grede
#
# x=Student('darshan',698,'A++')
# print(x.Getter())
# x.Setter('marian',699,'A++')
# print(x.Getter())
# x.Deleter()
# print(x.Getter())
# print(x.Getter())
#
# class Bank:
#     def __init__(self, name, balance):
#         self.name = name
#         self._balance = balance
#     def Getter(self):
#         return (getattr(self,'name','enter value'), getattr(self,'_balance','enter value'))
#     def Setter(self, new_name,new_balance):
#         self._balance = new_balance
#         self.name = new_name
#     def Deleter(self):
#         del self._balance
#         del self.name
# x=Bank("SBI", 100)
# print(x.Getter())
# x.Setter("HDFC", 1000000)
# print(x.Getter())
# x.Deleter()
# print(x.Getter())
# #
# class Company:
#     def __init__(self, TV,role,YOP):
#         self.TV = TV
#         self.role = role
#         self._YOP = YOP
#     def Getter(self):
#         return(getattr(self,'Tv','delete the value'),
#                getattr(self,'role','delete the value')
#                ,getattr(self,'_YOP','delete the value'))
#     def Setter(self,newTV,newrole,newYOP):
#         self.TV = newTV
#         self.role = newrole
#         self._YOP = newYOP
#     def Deleter(self):
#         del self.TV
#         del self.role
#         del self._YOP
# x=Company('b','HR',2026)
# print(x.Getter())
# x.Setter('h','elc',2022)
# print(x.Getter())
# x.Deleter()
# print(x.Getter())
#
# class Company:
#     def __init__(self, name):
#         self.name = name
#     @property
#     def data(self):
#         return (getattr(self, 'name','delete'))
#     @data.setter
#     def data(self, value):
#         self.name = value
#     @data.deleter
#     def data(self):
#         del self.name
# x=Company("IBM")
# print(x.data)
# x.data=('wipro')
# print(x.data)
# del x.data
# print(x.data)
# #
# class Amazon:
#     def __init__(self, product_name,price,address):
#         self._product_name = product_name
#         self._price = price
#         self._address = address
#     @property
#     def data(self):
#         return(getattr(self, '_product_name','deleted'),
#                getattr(self, '_price','deleted'),
#                getattr(self, '_address','deleted'))
#     @data.setter
#     def data(self, x):
#         self._product_name,self._address,self._price = x
#     @data.deleter
#     def data(self):
#         del self._product_name,self._address, self._price
# x=Amazon('Phone',45000,'kolhpur')
# print(x.data)
# x.data=('mobile','23000','kop')
# print(x.data)
# del x.data
# print(x.data)
#
# class School:
#     def __init__(self,fee,loc,total_marks):
#         self.fee = fee
#         self._loc = loc
#         self.__total_marks = total_marks
#     def Getter(self):
#         return (getattr(self,'fee','valus delete'),
#                 getattr(self,'_loc','valus delete'),
#                 getattr(self,'_School__total_marks','valus delete'))
#     def Setter(self,new_fee,new_loc,new_total_marks):
#         self.fee = new_fee
#         self._loc = new_loc
#         self.__total_marks = new_total_marks
#     def deleter(self):
#         del  self._loc, self.__total_marks
# x=School(100,'kop',99)
# print(x.Getter())
# x.Setter(80,'pune',88)
# print(x.Getter())
# x.deleter()
# print(x.Getter())
#
# class School:
#     def __init__(self, name,loc,marks):
#         self.name = name
#         self._loc = loc
#         self.__marks = marks
#
#     @property
#     def data(self):
#         return (getattr(self,'name','deleted'),
#                 getattr(self,'_loc','deleted'),
#                 getattr(self,'_School__marks','deleted'))
#
#     @data.setter
#     def data(self,value):
#         self.__marks,self.name,self._loc = value
#     @data.deleter
#     def data(self):
#         del self.__marks,self.name,self._loc
# x=School('chc','kop',90)
# print(x.data)
# x.data=('dyp','talsande',98)
# print(x.data)
# del x.data
# print(x.data)



























