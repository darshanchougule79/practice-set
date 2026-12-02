# -------------->single level inhritance------------>
# class parent:
#     money = 10000
#     def show(self):
#         print(self.money)
# class child(parent):
#     bike='bmw'
#     def Bike(self):
#         print(self.bike)
#         print(self.money)
# s=child()
# s.show()
# s.Bike()
#
#case------->2.1
# class Parent:
#     sub='python'
#     def show(self):
#         print(self.sub)
# class Child(Parent):
#     mock_rating=1
#     def data(self):
#         print(f'your subject is {self.sub}')
#         print(f'and mock rating is {self.mock_rating}')
# s=Child()
# s.data()
##
#case--------->3
# class Flifkart:
#     def product_info(self):
#         print("Product info")
# class Customer(Flifkart):
#     def product_info(self):
#         super().product_info()
#         print("Customer info")
# s=Customer()
# s.product_info()
#
#case---------->4
# class Student:
#     def info(self,clgname,loc):
#         self.clgname = clgname
#         self.loc = loc
#         print(f'student clg name is {self.clgname}\n'
#               f' loc is {self.loc}')
# class Student2(Student):
#     # def info(self, clgname, loc, stuname, age, marks):  #------>first way
#     # super().info(clgname='dyp',loc='kop')
#     def info(self,clgname,loc,stuname,age,marks):        #------->second way
#         super().info(clgname,loc)
#         self.stuname = stuname
#         self.age = age
#         self.marks = marks
#         print(f'student name is {self.stuname}\n'
#               f' age is {self.age}\n'
#               f' marks is {self.marks}\n')
# s=Student2()
# s.info('chc','kop','darshan',24,99)
#
# class Amazon:
#     def Shopping(self,pname,qutity,price):
#         self.pname=pname
#         self.qutity=qutity
#         self.price=price
#         print(f'product name is {self.pname} '
#               f'total quentity is {self.qutity} '
#               f'price is {self.price}')
# class Customer(Amazon):
#     def Shopping(self,pname,qutity,price,cname,address):
#         super().Shopping(pname,qutity,price)
#         self.cname=cname
#         self.address=address
#         print(f'customer name is {self.cname} '
#               f'address is {self.address}')
# s=Customer()
# s.Shopping('mobile',1,18000,'darshan','kolhapur')
#
# class Bank:
#     def __init__(self,bname,branch,loc):
#         self.bname=bname
#         self.branch=branch
#         self.loc=loc
#     def show(self):
#         print(f'bank name is {self.bname}')
#         print(f'branch is {self.branch}')
#         print(f'loc is {self.loc}')
# class Account_holder(Bank):
#     def __init__(self,bname,branch,loc,accountname,acno,bal):
#         super().__init__(bname, branch, loc)  # -------->first super function use here to acess data
#         self.accountname=accountname
#         self.bal=bal
#         self.acno=acno
#     def show(self):
#         super().show()  #-------------->also here super function for print function accessing
#         print()
#         print(f'your account holder name is {self.accountname}')
#         print(f'your account holder bank is {self.bal}')
#         print(f'your account holder account number is {self.acno}')
# s=Account_holder('bob','kop','chinchwad','darshan',123423,400000)
# s.show()
#
# class Flipkart:
#     def __init__(self,catagery,quntity,price):
#         self.catagery=catagery
#         self.quntity=quntity
#         self.price=price
#     def show(self):
#         print(f'catagery is {self.catagery}')
#         print(f'quntity is {self.quntity}')
#         print(f'price is {self.price}')
# class Ekart(Flipkart):
#     def __init__(self,catagery,quntity,price,cname,mobileno,address):
#         super().__init__(catagery,quntity,price)
#         self.cname=cname
#         self.mobileno=mobileno
#         self.address=address
#     def spam(self):
#         print()
#         print(f'cname is {self.cname}')
#         print(f'mobileno is {self.mobileno}')
#         print(f'address is {self.address}')
# s=Ekart('Electronics',12,12000,'darshan',7798787878,'chinchwad')
# s.show()
# s.spam()
#
#
#
# class Company:
#     def __init__(self,eid,ename,department):
#         self.eid=eid
#         self.ename=ename
#         self.department=department
#         print(f'eid={self.eid} ')
#         print(f'ename={self.ename} ')
#         print(f'department={self.department}')
#     def Employee(self,):
#         print(f'emplyee id is {self.eid}')
#         print(f'emplyee name is {self.ename}')
#     def Role(self):
#         print(f'department is: {self.department}')
# class old_employee(Company):
#     def __init__(self,eid,ename,department,year_of_experience,salar,loc):
#         super().__init__(eid,ename,department)
#         self.year_of_experience=year_of_experience
#         self.salar=salar
#         self.loc=loc
#     def oldempinfo(self):
#         print(f'year_of_experience is {self.year_of_experience}')
#         print(f'salar is {self.salar}')
#     def Role(self):
#         super().Role()
#         print(f'location is {self.loc}')
# s=old_employee(101,'darshan','elec',4,20000,'kolhapur')
# s.oldempinfo()
# s.Role()
#
# class pvr:
#     def __init__(self,mname,total_ticket,time):
#         self.mname=mname
#         self.total_ticket=total_ticket
#         self.time=time
#     def show(self,rating):
#         self.rating=rating
#         print(f'movie name is {self.mname}')
#         print(f'total ticket is {self.total_ticket}')
#         print(f'time is {self.time}')
#         print(f'rating is {self.rating}')
# class triler(pvr):
#     def __init__(self,mname,total_ticket,time,actor,buguet):
#         super().__init__(mname,total_ticket,time)
#         self.actor=actor
#         self.buguet=buguet
#     def display(self,date,rowno):
#         self.date=date
#         self.rowno=rowno
#         print(f'actor is {self.actor}')
#         print(f'bugue is {self.buguet}')
#         print(f'date is {self.date}')
#         print(f'rowno is {self.rowno}')
# s=triler('pk',100,'2hr','amir','189cr')
# s.show('1')
# s.display('2-jan-2099',12)
#
# class x:
#     def show(self):
#         print('ok')
# class y(x):
#     def show(self):
#         super().show()
#         print('ok2')
# class z(y):
#     def show(self):
#         super().show()
#         print('ok3')
#s=z()
# s.show()
#
# class x:
#     def __init__(self):
#         print('ok')
# class y(x):
#     def __init__(self):
#         super().__init__()
#         print('ok2')
#
# class z(y):
#     def __init__(self):
#         super().__init__()
#         print('ok3')
# #
# s=z()
#
# class College:
#     def info(self,name,fees,location):
#         self.name=name
#         self.fees=fees
#         self.location=location
#         print(f'college name is {self.name} ')
#         print( f'fees is {self.fees} ')
#         print(f'current location is {self.location}')
# class Student(College):
#     def sub_info(self,total_sub,exam_date,marks):
#         self.total_sub=total_sub
#         self.exam_date=exam_date
#         self.marks=marks
#         print(f'total sub is {self.total_sub} ')
#         print(f'exam date is {self.exam_date} ')
#         print(f'marks is {self.marks} ')
# class result(Student):
#     def pass_fail(self,Grade,hightest_marks):
#         self.Grade=Grade
#         self.hightest_marks=hightest_marks
#         print(f'Grade is {self.Grade} ')
#         print(f'hightest_marks is {self.hightest_marks} ')
# s=result()
# s.pass_fail('A','99')
#
# print()
# s.sub_info(7,'21-jan-2016',86)
# print()
# s.info('DYP',75000,'kolhapur')
#
# class Employee:
#     def emp_info(self,dept,eid):
#         self.dept = dept
#         self.eid = eid
#         print(f'department is {self.dept} ')
#         print(      f'and eid is {self.eid}')
#     def Role(self,designation,exp):
#         self.designation = designation
#         self.exp = exp
#         print(f'designation is {self.designation}')
#         print(f'location is {self.exp}')
# class Event(Employee):
#     def singer(self,name,total_song,amount):
#         self.name = name
#         self.total_song = total_song
#         self.amount = amount
#         print(f'singer name is {self.name}')
#         print(f'total_song is {self.total_song} ')
#         print(f'total amount is {self.amount} ')
# class company(Event):
#     def Role(self,companyname,totalemp,highest_salary):
#         super().Role(designation='kop',exp=4)
#         self.companyname = companyname
#         self.totalemp = totalemp
#         self.highest_salary = highest_salary
#         print(f'company name is {self.companyname} ')
#         print(f'total emp is {self.totalemp} ')
#         print(f'highest salary is {self.highest_salary} ')
# s=company()
# s.Role('chougule',40,45000)
# print()
# s.singer('darshan','5',15000)
# print()
# s.emp_info('singing',101)
#
# class A:
#     def __init__(self):
#         print('class A')
# class B(A):
#     def __init__(self):
#         super().__init__()
#         print('class B')
# class C(B):
#     def __init__(self):
#         super().__init__()
#         print('class C')
# s=C()
#
# class team1:
#     def emp(self,name,age):
#         self.name = name
#         self.age = age
#     def data(self):
#         print(self.name)
#         print(self.age)
# class team2(team1):
#     def emp(self,dept,salary):
#         super().emp(name='darshan',age=20)
#         self.d = dept
#         self.s= salary
#     def info(self):
#         print(self.d,self.s)
# class team3(team2):
#     def emp(self,id,exp,role):
#         super().emp(dept='cs',salary=200000)
#         self.id = id
#         self.exp = exp
#         self.role = role
#     def empdata(self):
#         print(self.id,self.exp,self.role)
# s=team3()
# s.emp(id=1,exp=10,role='manager')
# s.empdata()
# s.data()
# s.info()

#------>using constructer with method  overloading with multilevel inheritance
# class person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def show(self):
#         print(f'person name is {self.name}')
#         print(      f'age is {self.age}')
# class student(person):
#     def __init__(self,name,age,rollno):
#         super().__init__(name,age)
#         self.rollno = rollno
#     def info(self):
#         print(f'student rollno is {self.rollno}')
# class result(student):
#     def __init__(self,name,age,rollno,m1,m2,m3):
#         super().__init__(name,age,rollno)
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
#     def total(self):
#       total = self.m1 + self.m2 + self.m3
#       avg= total/3
#       print(f'total is {total}')
#       print(      f'average is {avg}')
# s=result('darshan',14,32,57,56,99)
# s.show()
# s.info()
# s.total()
#
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         print(f'student name is {self.name}')
#         print(f'student age is {self.age}')
# class teacher(student):
#     def __init__(self,name,age,subject):
#         super().__init__(name,age)
#         self.subject=subject
#         print(f'subject subject is {self.subject}')
# class result(teacher):
#     def __init__(self,name,age,subject,total_class,total_hour,marks):
#         super().__init__(name,age,subject)
#         self.total_class=total_class
#         self.total_hour=total_hour
#         self.marks=marks
#         print(f'total class is {self.total_class}')
#         print(f'total hour is {self.total_hour}')
#         print(f'marks is {self.marks}')
# s=result('darshan',24,'python',35,72,86)
#
# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def spam(self):
#         print(f'student name is {self.name}')
#         print(f'student age is {self.age}')
# class teacher(student):
#     def __init__(self,name,age,subject):
#         super().__init__(name,age)
#         self.subject=subject
#     def show(self):
#         print(f'subject subject is {self.subject}')
# class result(teacher):
#     def __init__(self,name,age,subject,total_class,total_hour,marks):
#         super().__init__(name,age,subject)
#         self.total_class=total_class
#         self.total_hour=total_hour
#         self.marks=marks
#     def display(self):
#         print(f'total class is {self.total_class}')
#         print(f'total hour is {self.total_hour}')
#         print(f'marks is {self.marks}')
# s=result('darshan',24,'python',35,72,86)
# s.spam()
# s.show()
# s.display()
# class Amazon:
#     def __init__(self,pname,price,quntity,pid):
#         self.pname=pname
#         self.price=price
#         self.quantity=quntity
#         self.id=pid
#     def show(self):
#         print(f'product pname is {self.pname}')
#         print(f'product price is {self.price}')
#         print(f'product quantity is {self.quantity}')
#         print(f'product id is {self.id}')
# class Flipkart(Amazon):
#     def __init__(self,pname,price,quntity,pid,cid,adress):
#         super().__init__(pname,price,quntity,pid)
#         self.cid=cid
#         self.adress=adress
#     def show(self):
#         print()
#         super().show()
#         print(f'customer id is {self.cid}')
#         print(f'customer adress is {self.adress}')
# class customer(Flipkart):
#     def __init__(self,pname,price,quntity,pid,cid,adress,cname,mobile_no):
#         super().__init__(pname,price,quntity,pid,cid,adress)
#         self.cname=cname
#         self.mobile_no=mobile_no
#     def show(self):
#         super().show()
#         print()
#         print(f'customer name is {self.cname}')
#         print(f'customer mobile_no is {self.mobile_no}')
# s=customer('iphone',30000,1,1001,201,'kolhapur','darshan',7709270888)
# s.show()

#--------->multiple inheritance----------->
# class father:
#     def skill(self):
#         print("I am father")
# class mother:
#     def show(self):
#         print("I am mother")
# class child(father,mother):
#     def joy(self):
#         print("I am child")
# x=child()
# x.skill()
# x.show()
# x.joy()
#
# class a:
#     def show(self):
#         print("a")
#         super().show()
# class B:
#     def show(self):
#         print("B")
# class C(a, B):
#     def show(self):
#         super().show()
#         print("C")
# x=C()
# x.show()
# print(C.__mro__)
#
# class a:
#     def __init__(self):
#         print("a")
#         super().__init__()
# class B:
#     def __init__(self):
#         print("B")
# class C(a, B):
#     def __init__(self):
#         super().__init__()
#         print("C")
# x=C()
# print(C.__mro__)
#
# class a:
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print(self.name)
# class b:
#     def __init__(self,age):
#         self.age=age
#     def show(self):
#         print(self.age)
# class c(a,b):
#     def __init__(self,name,age,salary):
#         a.__init__(self,name)
#         b.__init__(self,age)
#         self.salary=salary
#     def resuit(self):
#         print(self.salary)
# x=c('darshan',23,240000)
# x.display()
# x.resuit()
# x.show()
#
# class match:
#     def playerdata(self,name,country,runs):
#         self.name=name
#         self.country=country
#         self.runs=runs
#         print(f'player name is {self.name}')
#         print(f'player country is {self.country}')
#         print(f'player runs is {self.runs}')
# class IPL:
#     def ipldata(self,totalteam,highestruns,lowestruns):
#         self.totalteam=totalteam
#         self.highestruns=highestruns
#         self.lowestruns=lowestruns
#         print(f'totalteam is {self.totalteam}')
#         print(f'highestruns is {self.highestruns}')
#         print(f'lowestruns is {self.lowestruns}')
# class BCCL(match,IPL):
#     def total_revenue(self,total_revenue,ipl_amount,one_player_amount,total_team_amount):
#         self.total_revenue=total_revenue
#         self.ipl_amount=ipl_amount
#         self.one_player_amount=one_player_amount
#         self.total_team_amount=total_team_amount
#         print(f'total_revenue is {self.total_revenue}')
#         print(f'ipl_amount is {self.ipl_amount}')
#         print(f'one_player_amount is {self.one_player_amount}')
#         print(f'total_team is {self.total_team_amount}')
# s=BCCL()
# s.total_revenue('1000cr','100cr','32cr','14000cr')
# s.playerdata('darshan','india',14000)
# s.ipldata(8,272,49)
#
# class match:
#     def __init__(self,name,country,runs):
#         self.name=name
#         self.country=country
#         self.runs=runs
#         print(f'player name is {self.name}')
#         print(f'player country is {self.country}')
#         print(f'player runs is {self.runs}')
# class IPL:
#     def __int__(self,totalteam,highestruns,lowestruns):
#         self.totalteam=totalteam
#         self.highestruns=highestruns
#         self.lowestruns=lowestruns
#         print(f'totalteam is {self.totalteam}')
#         print(f'highestruns is {self.highestruns}')
#         print(f'lowestruns is {self.lowestruns}')
# class BCCL(match,IPL):
#     def __init__(self,name,country,runs,totalteam,highestruns,lowestruns,total_revenue,ipl_amount,one_player_amount,total_team_amount):
#         self.total_revenue=total_revenue
#         self.ipl_amount=ipl_amount
#         self.one_player_amount=one_player_amount
#         self.total_team_amount=total_team_amount
#         super().__int__(name,country,runs)
#         super().__int__(totalteam,highestruns,lowestruns)
#         print(f'total_revenue is {self.total_revenue}')
#         print(f'ipl_amount is {self.ipl_amount}')
#         print(f'one_player_amount is {self.one_player_amount}')
#         print(f'total_team is {self.total_team_amount}')
# a=BCCL('darshan','india',14000,8,282,49,'100cr',12000,'100000cr',234)
#
# class Amazon:
#     def __init__(self,categary,quantity ):
#         self.categary = categary
#         self.quantity = quantity
#         print(f'product categary: {self.categary}')
#         print(f'product quantity: {self.quantity}')
#
# class Meesho:
#     def __init__(self,p_name,color,price,feature):
#         self.p_name = p_name
#         self.color = color
#         self.price = price
#         self.feature = feature
#         print(f'product name: {self.p_name}')
#         print(f'product color: {self.color}')
#         print(f'product price: {self.price}')
#         print(f'product feature: {self.feature}')
#
#
# class Customer(Amazon, Meesho):
#     def __init__(self,categary,quantity,p_name,color,price,feature,c_name,address,mobileno):
#         Amazon.__init__(self,categary,quantity)
#         Meesho.__init__(self,p_name,color,price,feature)
#         self.c_name = c_name
#         self.address = address
#         self.mobileno = mobileno
#         print(f'customer name is : {self.c_name}')
#         print(f'customer address is : {self.address}')
#         print(f'customer mobileno is : {self.mobileno}')
# s=Customer('electonics',25,'iphone','red',25000,'3000mhp','darshan','kolhapur',9900990099)
#
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def data(self):
#         print(f'person name is {self.name}')
#         print(f'person age is {self.age}')
# class Company:
#     def __init__(self, c_name,loc,dept,revenue):
#         self.c_name = c_name
#         self.loc = loc
#         self.dept = dept
#         self.revenue = revenue
#     def data(self):
#         print(f'company name is {self.c_name}')
#         print(f'company location is {self.loc}')
#         print(f'company department is {self.dept}')
#         print(f'company revenue is {self.revenue}')
# class Employee(Person, Company):
#     def __init__(self,name,age,c_name,loc,dept,revenue,sal,eid):
#         self.sal = sal
#         self.eid = eid
#         Person.__init__(self,name,age)
#         Company.__init__(self,c_name,loc,dept,revenue)
#     def data(self):
#         super().data()       #------------------>don't use double super() function
#         Company.data(self)
#         print(f'emploee salary is {self.sal}')
#         print(f'employee eid is {self.eid}')
#
# s=Employee('darshan',24,'j.p.morgan','america','finance','4 trilian','23cr',101)
# s.data()
#

#--------hirarchical---------->

# class Father:
#     def money(self):
#         print("Father Money")
# class BOY(Father):
#     def money(self):
#         #Father.money(self)    #by using class to method overriding
#         super().money()       #by using super() keyword
#         print("BOY Money")
#         print()
# class girl(Father):
#     def money(self):
#         super().money()
#         print("Girl Money")
# b=BOY()
# b.money()


# c=girl()
# c.money()


# class School:
#     def school_info(self,s_name,address,fee,contact):
#         self.s_name=s_name
#         self.address=address
#         self.fee=fee
#         self.contact=contact
#     def data(self):
#         print(self.s_name)
#         print(self.address)
#         print(self.fee)
#         print(self.contact)
# class Student(School):
#     def school_info(self,s_name,address,fee,contact,name,score):
#         super().school_info(s_name,address,fee,contact)
#         self.name=name
#         self.score=score
#     def student_info(self):
#         print(self.s_name)
#         print(self.score)
# class Teacher(School):
#     def school_info(self,s_name,address,fee,contact,tname,salary):
#         super().school_info(s_name,address,fee,contact)
#         self.tname=tname
#         self.salary=salary
#     def teacher_info(self):
#         print(self.tname)
#         print(self.salary)
# x=Student()
# x.school_info('chc','kop',123,334,'darshan',87)
# x.data()
# x.student_info()
# print()
# v=Teacher()
# v.school_info('chc','kop',123,434,'prabhusir',1300)
# v.data()
# v.teacher_info()
#
# class School:
#     def __init__(self,s_name,address,fee,contact):
#         self.s_name=s_name
#         self.address=address
#         self.fee=fee
#         self.contact=contact
#     def data(self):
#         print(self.s_name)
#         print(self.address)
#         print(self.fee)
#         print(self.contact)
# class Student(School):
#     def __init__(self,s_name,address,fee,contact,name,score):
#         super().__init__(s_name,address,fee,contact)
#         self.name=name
#         self.score=score
#     def student_info(self):
#         print(self.s_name)
#         print(self.score)
# class Teacher(School):
#     def __init__(self,s_name,address,fee,contact,tname,salary):
#         super().__init__(s_name,address,fee,contact)
#         self.tname=tname
#         self.salary=salary
#     def teacher_info(self):
#         print(self.tname)
#         print(self.salary)
#
# x=Student('chc','kop',123,334,'darshan',87)
# x.data()
# x.student_info()
# print()
# v=Teacher('chc','kop',123,434,'prabhusir',1300)
# v.data()
# v.teacher_info()
#
# class Dog:
#    def __init__(self,name,age):
#       self.name=name
#       self.age=age
#    def bark(self):
#      print(self.name+ 'says Woof!')
# d1=Dog("Buddy",3)
# d1.bark()
# class First:
#     def display(self):
#         print("First day")
# class student(First):
#     def student_info(self,name):
#         self.name = name
#         print("Student info "+self.name)
# class clg_data(student):
#     def clg_info(self,cname):
#         self.cname = cname
#         print("Clg info "+self.cname)
# class second(First):
#     def show(self):
#         print("Second day")
# class exam_data:
#     def subject_info(self,subject1,subject2):
#         self.subject1 = subject1
#         self.subject2= subject2
#         print(f"Subject info {self.subject1} and {self.subject2}")
# class result(clg_data,exam_data):
#     def demo(self):
#         print("Demo")
#     # def all_method_collection_in_one(self):
#     #     self.display()
#     #     self.student_info('darshan')
#     #     self.clg_info('dyp')
#     #     self.subject_info('py','java')
#     #     self.demo()
# x=result()
# # x.all_method_collection_in_one()
# x.display()
# x.student_info('darshan')
# x.clg_info('dyp')
# x.demo()
# x.subject_info('py','java')
# e=second()
# e.show()
# class Amazon:
#     def display(self):
#        print("welcome to Amazon A")
# class product_info(Amazon):
#     def p_data(self,product_name,price):
#         self.product_name = product_name
#         self.price = price
#     def p_info(self):
#         print(f'product name {self.product_name},price is {self.price}')
# class delivery_info(product_info):
#     def location(self,address):
#         self.address = address
#         print("location",self.address)
# class payment_info(Amazon):
#     def mode(self,payment):
#         self.payment = payment
#         print('payment mode',self.payment)
# class product_quility:
#     def feedback(self,rating):
#         self.rating = rating
#         print("rating is",self.rating)
# class customer_info(delivery_info,product_quility):
#     def customer(self,customer_name,):
#         self.customer = customer_name
#         print("customer is",self.customer)
# x=customer_info()
# x.display()
# x.p_data('pc',1200)
# x.p_info()
# x.location('kop')
# x.feedback('5')
# x.customer('darshan')
# print(customer_info.__mro__)
#
#
# z=payment_info()
# z.mode('cash')
# print(payment_info.__mro__)
#
# class player:
#     def __init__(self,name):
#         self.name=name
#     def playername(self):
#         print(self.name)
# class batsman(player):
#     def __init__(self,name,run):
#         player.__init__(self,name)
#         self.run=run
#     def runs(self):
#         print(self.run)
# class bowler(player):
#     def __init__(self,name,wicket):
#         player.__init__(self,name)
#         self.wicket=wicket
#     def wickets(self):
#         print(self.wicket)
# class player_info(batsman,bowler):
#     def __init__(self,name,run,wicket,cuntery_name):
#         batsman.__init__(self,name,run)
#         bowler.__init__(self,name,wicket)
#         self.cun_name=cuntery_name
#     def cuntery_name(self):
#         print(self.cun_name)
# x=player_info("darshan",5,6,"india")
# x.playername()
# x.runs()
# x.wickets()
# x.cuntery_name()
#
# class one:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display(self):
#         print(self.name)
#         print(f'your marks is {self.marks}')
# class two(one):
#     def __init__(self,name,marks,age):
#         one.__init__(self,name,marks)
#         self.age=age
#     def show(self):
#         print(f'your age {self.age}')
# class three(two):
#     def __init__(self,name,marks,age,batch):
#         two.__init__(self,name,marks,age)
#         self.batch=batch
#     def batchname(self):
#         print(f'batch is {self.batch}')
# class Teacher:
#     def __init__(self,sub1,sub2):
#         self.sub1=sub1
#         self.sub2=sub2
#     def subject(self):
#         print(self.sub1)
#         print(self.sub2)
# class four(three,Teacher):
#     def __init__(self,name,marks,age,batch,sub1,sub2,clg_name):
#         three.__init__(self,name,marks,age,batch)
#         Teacher.__init__(self,sub1,sub2)
#         self.clg_name=clg_name
#     def collegedata(self):
#         print(self.clg_name)
# x=four('darshan',34,18,'a1','py','java','dyp')
# x.display()
# x.show()
# x.batchname()
# x.subject()
# x.collegedata()
# print(four.__mro__)
#
# class one:
#     def __init__(self,name,marks,**kwargs):
#         self.name=name
#         self.marks=marks
#         super().__init__(**kwargs)
#     def display(self):
#         print(self.name)
#         print(f'your marks is {self.marks}')
# class two(one):
#     def __init__(self,name,marks,age,**kwargs):
#         super().__init__(name,marks,**kwargs)
#         self.age=age
#     def show(self):
#         print(f'your age {self.age}')
# class three(two):
#     def __init__(self,name,marks,age,batch,**kwargs):
#         super().__init__(name,marks,age,**kwargs)
#         self.batch=batch
#     def batchname(self):
#         print(f'batch is {self.batch}')
# class Teacher:
#     def __init__(self,sub1,sub2):
#         self.sub1=sub1
#         self.sub2=sub2
#     def subject(self):
#         print(self.sub1)
#         print(self.sub2)
# class four(three,Teacher):
#     def __init__(self,name,marks,age,batch,sub1,sub2,clg_name,**kwargs):
#         super().__init__(name=name,marks=marks,age=age,batch=batch,sub1=sub1,sub2=sub2,**kwargs)
#         self.clg_name=clg_name
#     def collegedata(self):
#         print(self.clg_name)
# x=four('darshan',45,18,'a1','py','java','dyp')
# x.display()
# x.display()
# x.show()
# x.batchname()
# x.subject()
# x.collegedata()
#
# class Person:
#     def info(self,pname):
#         self.name=pname
#         print(f'person name is {self.name}')
# class Company(Person):
#     def cinfo(self,age,location):
#         self.age = age
#         self.location=location
#         print(f'company location is {self.location}')
# class student(Company):
#     def sinfo(self,cname,interview_date,salary):
#         self.cname=cname
#         self.interview_date=interview_date
#         self.salary=salary
#         print(f'company cname is {self.cname}')
#         print(f'company interview_date is {self.interview_date}')
#         print(f'company salary is {self.salary}')
# class preparation:
#     def preparation(self,total_question,total_round):
#         self.total_question=total_question
#         self.total_round=total_round
#         print(f'total question is {self.total_question}')
#         print(f'total round is {self.total_round}')
# class study_data(student, preparation):
#     def display (self):
#         print('its working')
# s=study_data()
# s.display()
# s.preparation(12,4)
# s.sinfo('wipro','12-jan-2026',70000)
# s.cinfo(18,'kop')
# s.info('darshan')
# print(study_data.__mro__)

#--------------composition without using inheritance we take property fron one class to another class------->
#------>there are three way
#
#------->1]by object without inheritace
# class Parent:
#     name='python'
#     def show(self):
#         print("Parent class")
# class Child:
#     def dislay(self):
#         y=Parent()  #----->create object for parent class using object
#         y.show()    #------>then call method using object
#         print(y.name)  #----->then class variable
#
#         print("Child class")
# x=Child()
# x.dislay()
# ##
# #--------->by using class name without inherite
# class Parent:
#     name='python'
#     def show(self):
#         print("Parent class")
# class Child:
#     def dislay(self):
#         Parent.show(self)
#         print(Parent.name)
#
#         print("Child class")
# x=Child()
# x.dislay()
#
# class Flipkart():
#     def product(self,color,address):
#         self.color=color
#         self.address=address
#         print(f'product color is {self.color}')
#         print(f'product address is {self.address}')
# class Customer:
#     def collection(self,total_product,price):
#         self.total_product=total_product
#         self.price=price
#         # s=Flipkart()
#         # s.product('red','kolhapur')
#         Flipkart.product(self,'red','kolhapur')
#         print(f'collection total product is {self.total_product}')
#         print(f'collection price is {self.price}')
# x=Customer()
# x.collection(12,50000)
#
#----------->3]by using intance varible
# class Flipkart():
#     def product(self,color,address):
#         self.color=color
#         self.address=address
#         print(f'product color is {self.color}')
#         print(f'product address is {self.address}')
# class Customer:
#     def collection(self,total_product,price):
#         self.total_product=total_product
#         self.price=price
#         self.Flipkart=Flipkart()
#         self.e.product(self,'red','kolhapur')
#         print(f'collection total product is {self.total_product}')
#         print(f'collection price is {self.price}')
# x=Customer()
# x.collection(12,50000)
#
#---------->using constructer
# class test:
#     def __init__(self,bal):
#         self.bal = bal
#         print(f' total balance is {self.bal}')
# class data:
#     def __init__(self,pin):
#         self.pin = pin
#         self.test=test(200000000) #-------------->instance varible
#         print(f' total pin is {self.pin}')
# s=data(1234)
#
# class Student:
#     def __init__(self,name,age,subject):
#         self.name=name
#         self.age=age
#         self.subject=subject
#     def data(self):
#         print(f'student name is {self.name}')
#         print(f'student age is {self.age}')
#         print(f'student subject is {self.subject}')
# class marks:
#     def __init__(self,s1,s2,s3):
#         self.s1=s1
#         self.s2=s2
#         self.s3=s3
#         self.Student=Student('darshan',13,'pyhton')
#         self.Student.data()
#     def total_marks(self):
#
#         print(f'first subject marks is {self.s1}')
#         print(f'second subject marks is {self.s2}')
#         print(f'third subject marks is {self.s3}')
# s=marks(1,2,3)
# s.total_marks()














