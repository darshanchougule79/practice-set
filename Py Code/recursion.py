# recursion
# process of the calling itself again and agian by dividing problem into smaller parts
# by the helo of the recursion they give infinite output
# in recursion ww need to have
# >>base case
# >>recursive case
import math


# >>base case
# stop condition             we need to spicfiy the condition where is stop

# >>recursive case
# calling function itself by dividing  problem into smaller problem




#
# def count(num):
#     if num==0:
#         return 0
#     print(num)
#     return  count(num-1)
# count(5)

# def count(num):
#     if num==6:
#         return
#     print(num)
#     return count(num+1)
# count(1)


# def oneToFive(num):
#     if num==6:
#         return 1
#     return num*oneToFive(num+1)
# print(oneToFive(1))
# def cnt(n,res=0):
#     if n==0:
#         return res
#     return cnt(n//10,res*10+n%10)
# print(cnt(2344))
# def sum(n):
#     if n == 0:
#         return 0
#     return n%10+sum(n//10)
# print(sum(123))
# def even(n):
#     if n==11:
#         return
#     if n%2==0:
#         return n
#     return even(n+1)
# print(even(1))
# def sum(n):
#     if n == 0:
#         return 1
#     return n%10 +sum(n//10)
# print(sum(134))
# class Darshan:
#     name='om'
#     age=23
#     salary=1000000
#     loc='pune'
# e=Darshan()
# print(e.age)
# print(e.salary)
# def cnt(n):
#     if n == 0:
#         return 0
#     return 1+cnt(n//10)
# print(cnt(1234))
# def sum(n):
#     if n == 0:
#         return 0
#     return n%10+ sum(n//10)
# print(sum(123))
# n=1ime')0
# # for i in range(2,n//2+1):
# #     if n%i==0:
# #         print('not a prime')
# #         break
# # else:
# #          print('pr

# def digit(n):
#     if n==0:
#         return 1
#     return n%10*digit(n//10)
# print(digit(123))
# def rep_char(n):
#     return n.replace('e', 'i')
# print(rep_char('hello'))
#
#
#
# def str(n):
#      if n==n[::-1]:
#          return 'palindrome'
#      else:
#          return 'not palindrome'
# print(str('122'))
#
# def g(n):
#     return type(int((max(str(n)))))
# print(g(1234))

#
# def ext_lower(s,i=0,out=''):
#     if i>=len(s):
#         return out
#     if s[i].islower():
#         out=out+s[i]
#     return ext_lower(s,i=i+1,out=out)
# print(ext_lower('DarsRshan'))
#

#
# def add(s,i=0,sum=0):
#     if i>=len(s):
#         return sum
#     if type(s[i])==int:
#         sum+=s[i]
#     return add(s,i+1,sum)
# print(add(eval(input("Enter a list: "))))
#
# s='abccb'
# def acii(s,i=0,d={}):
#     if i>=len(s):
#         return d
#     if s[i] not in d:
#         d[s[i]]=ord(s[i])
#     else:
#         d[s[i]]=ord(s[i])
#     return acii(s,i+1)
# print(acii(s))
#
# a='hai Good morning manu'
# b=a.split()
# def dict(b,i=0,d={}):
#     if i>=len(b):
#         return d
#     if len(b[i])%2==1:
#         mid=b[i][len(b[i])//2]
#         d[b[i]]=mid
#     else:
#         d[b[i]]=b[i][0]+b[i][-1]
#     return dict(b,i+1)
# print(dict(b))
#
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)
# print(factorial(5))
#
a=[5,4+9j,'shiv','paru',6,['hello'],6]
def fact(a,i=0,s=[]):
    if i>=len(a):
        return s
    if type(a[i])==int :
        s.append(factorial(a[i]))
    else:
        s.append(a[i])
    return fact(a,i+1,s)
print(fact(a))



