# def add():
#     a=20
#     b=10
#     print(a+b)
# add()
# def num():
#     for i in range(1,11):
#         print(i,end=' ')
# num()
# def even():
#     for i in range(11):
#         if i % 2 == 0:
#             print(i)
# even()
# def l():
#     s=[]
#     for i in range(11):
#         s.append(i)
#     print(s)
# l()
# 1: Print numbers 1 to 5 using for loop
# def print_numbers():
#     for i in range(1, 6):
#         print(i)
#
#
# # 2: Print even numbers from 1 to 10
# def even_numbers():
#     for i in range(1, 11):
#         if i % 2 == 0:
#             print(i)
#
#
# # 3: Print odd numbers from 1 to 10
# def odd_numbers():
#     for i in range(1, 11):
#         if i % 2 != 0:
#             print(i)
#
#
# # 4: Check a fixed number is even or odd
# def check_even_odd():
#     num = 7
#     if num % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")
#
#
# # 5: Print multiplication table of 3
# def table_of_three():
#     for i in range(1, 11):
#         print("3 x", i, "=", 3 * i)
#
#
# # 6: Sum of numbers from 1 to 5
# def sum_numbers():
#     total = 0
#     for i in range(1, 6):
#         total += i
#     print("Sum:", total)
#
#
# # 7: Print numbers greater than 5 from list
# def greater_than_five():
#     nums = [2, 6, 8, 3, 1, 9]
#     for n in nums:
#         if n > 5:
#             print(n)
#
#
# # 8: Count even numbers in list
# def count_even():
#     nums = [1, 2, 3, 4, 5, 6]
#     count = 0
#     for n in nums:
#         if n % 2 == 0:
#             count += 1
#     print("Even count:", count)
#
#
# # 9: Print reverse numbers from 5 to 1
# def reverse_numbers():
#     for i in range(5, 0, -1):
#         print(i)
#
#
# # 10: Find largest number in list
# def largest_number():
#     nums = [4, 7, 2, 9, 5]
#     max_num = nums[0]
#     for n in nums:
#         if n > max_num:
#             max_num = n
#     print("Largest:", max_num)
# st=eval(input('enter itrable :'))
# def length(s):
#     if len(s)%2==0:
#         return st[-1]
#     else:
#         return st[0]
# print(length(st))
# a=int(input('enter number :'))
# b=int(input('enter number :'))
# def result(s,g):
#     if a>b:
#         return a+b
#     else:
#         return a-b
# print(result(a,b))
# s=input('enter string : ')
# def palindrome(g):
#     if s==s[::-1]:
#         return 'it is palindrome'
#     else:
#         return  'it is not palindrome'
# print(palindrome(s))
# def f(d):
#     cnt=0
#     for i in d:
#         cnt+=1
#     return cnt
# print(f(d ='darshan'))
# s='coding part is done'
# def ind(d):
#     a=d.index('g')
#     return a
# print(ind(s))
# l=[1,2,3,4,5]
# d=[]
# def square(x):
#     for i in x:
#         d.append(i**2)
#     return d
# print(square(l))
# def last(a):
#     n=a%10
#     return n
# print(last(a=189))
# def add(a,b,c):
#     return (a+b)-c
# print(add(4,7,8))
# def op(a):
#     return a**2,a**3,a//2
# print(op(16))
# def ch(a):
#     if a.isalpha():
#         return 'is alphabet'
#     elif a.isdigit():
#         return 'is digit'
#     else:
#         return 'is special character'
# print(ch(a='w'))
# def kay(**kwargs):
#     value=list(kwargs.values())
#     if value[-1]%2==1:
#         return value[-1]
#     else:
#         return len(kwargs)
# print(kay(a=10,b=20,c=30))
#
# def add(*args,**kwargs):
#     if len(args)%2==1:
#         return kwargs
#     else:
#         return args ,kwargs
# print(add(12,13)
# l=[[1,2,3,[4,5]],[6,7,[8,9]],[10,11,[12,13]]]
# n=[]
# for i in range(len(l)):
#     for j in range(len(l[i])):
#         # print(l[i][j])
#        if type(l[i][j])==list:
#            n.extend(l[i][j])
# print(n)
# def add(a,b):
#     return a,b
# q1,q2=add(3,4)
# print(q1,q2)
# def operations(a, b):
#     print(a + b)
#     print(a - b)
#     print(a * b)
#
#     if b != 0:
#         print(a / b)
#     else:
#         print("Division not possible")
#
#
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
#
# operations(a, b)
# def divisible_by_5(lst):
#     return [i for i in lst if i % 5 == 0]
#
# l = [34,55,60,56,78,90,25,40]
# print(divisible_by_5(l))
# import math
#
# def sqrt_iterator(lst):
#     return (math.sqrt(i) for i in lst)
#
# l = [25,36,49,81,9,16]
#
# for i in sqrt_iterator(l):
#     print(i)






















