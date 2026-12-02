# ---------------->single
# def outer(func):
#     def inner(*args):
#         print(func.__name__)
#         func(*args)
#     return inner
#
# @outer
# def show():
#     print('showing')
# def display():
#     print('displaying')
# def spam():
#     print('spaming')
# def egg():
#     print('egging')
# show()
# display()
# spam()
# egg()
# 2----------->multiple decoreter with multiple function--------->
# def outer(func):
#     def inner(*args):
#         print('welcome')
#         func(*args)
#     return inner
# def outer1(func):
#     def inner1(*args):
#         print('to all')
#         func(*args)
#     return inner1
# @outer
# @outer1
# def student(name,sub):
#     print(name,sub)
# student('darshan','python')
# @outer
# @outer1
# def student(name,sub):
#     print(name,sub)
# student('papa','python')
#
###########------------>dealy decoretor-------------->
# import time
# from turtledemo.penrose import start
# def Outer(func):
#     def inner(*args):
#         start=time.time()
#         func(*args)
#         time.sleep(4)
#         end=time.time()
#         print(end-start)
#     return inner
# @Outer
# def student(name,sub):
#         print(name,sub)
# student('darshan','python')
import time


#
# def outer(func):
#     def inner(*args):
#         print('Operation data->')
#         func(*args)
#     return inner
#
# @outer
# def show():
#     print('showing')
# @outer
# def display():
#     print('displaying')
# @outer
# def spam():
#     print('spaming')
# @outer
# def egg():
#     print('egging')
# show()
# display()
# spam()
# egg()
#-------------->parameterised decoreter----------------->
# def mostouter(f):   #---------> 'f' is parameter
#     def outer(func):
#         def inner(*args):
#             print(f)
#             func(*args)
#         return inner
#     return outer
# @mostouter('addition')
# def add(a,b):
#     print(a+b)
# @mostouter('subtraction')
# def subtract(a,b):
#     print(a-b)
# @mostouter('multiplication')
# def multiply(a,b):
#     print(a*b)
# @mostouter('division')
# def divide(a,b):
#     print(a/b)
# add(2,3)
# subtract(2,3)
# multiply(2,3)
# divide(36,9)
# ##---
# def outer(func):
#     def inner(a,b):
#         if a<b:
#             a,b=b,a
#             func(a,b)
#     return inner
# @outer
# def add(a,b):
#     print(a/b)
# add(3,10)
#
# from time import sleep
# import time
# def outer(func):
#     def inner():
#         start= time.time()   #current laptop time
#         func()               #func is called
#         end = time.time()    #again it will take the laptop time
#         execution_time = end-start
#         print(f"{func.__name__} took {execution_time} seconds")
#     return inner
# @outer
# def display():
#     sleep(3)
# display()

# def log(func):
#     def inner(*args,**kwargs):
#         print("i am logging")
#         func(*args,**kwargs)
#     return inner
#
# def register(func):
#     def wrapper(*args,**kwargs):
#         print("i have registered")
#         func(*args,**kwargs)
#     return wrapper
# @log
# @register
# def Employee(name,reg):
#     print(name,reg)
# name=eval(input("pass name:"))
# reg=eval(input("pass email id"))
# Employee(name,reg)

# def outer(func):
#     def inner(*args, **kwargs):
#         print(func.__name__)
#         print('op start')
#         func(*args, **kwargs)
#         print('op end')
#     return inner
# def outer1(func):
#     def inner(*args, **kwargs):
#         print(func.__name__)
#         print('op1 start')
#         func(*args, **kwargs)
#         print('op1 end')
#     return inner
# @outer
# def add(a, b):
#     print(a+b)
# add(2,3)
# @outer1
# def subtract(a, b):
#     print(a-b)
# subtract(2,3)
###
# def outer(func):
#     def inner(x):
#         func(x)
#         if x%2==0:
#             print('even')
#         else:
#             print('odd')
#
#     return inner
# @outer
# def check(x):
#     print(x)
# check(20)
##
# def outer(func):
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         print('total count is',count)
#         func()
#     return inner
# @outer
# def demo():
#     pass
# demo()
# demo()
# demo()
# demo()
###---------->parametrrized decoreter
# def mostouter(x):
#     def outer(func):
#         def inner(*args):
#             print(x)
#             func(*args)
#             time.sleep(1)
#
#         return inner
#
#     return outer
# @mostouter('addition')
# def add(x, y):
#     print(x + y)
# @mostouter('subtraction')
# def sub(x, y):
#     print(x - y)
# @mostouter('multiplication')
# def mult(x, y):
#     print( x * y)
# @mostouter('division')
# def div(x, y):
#     print(x / y)
# add(2,3)
# sub(2,3)
# div(2,3)
# mult(2,3)
##
# def mostouter(f):
#     def outer(func):
#             def inner(*args):
#                 print(func.__name__)
#                 func(*args)
#                 time.sleep(f)
#
#             return inner
#     return outer
# @mostouter(3)
# def cname(name):
#     print(name)
# cname('tcs')
# @mostouter(2)
# def mnumber(number):
#     print(number)
# mnumber(100878989)
# @mostouter(3)
# def address(address):
#     print(address)
# address('192.168.1.1')
##
import time
def outer(func):
    def inner(*args, **kwargs):
        start = time.time()
        time.sleep(4)
        end= time.time()
        print(end-start)
    return inner
@outer
def main():
    pass
main()










