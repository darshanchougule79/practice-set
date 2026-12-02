# for i in range(1,11):
#     print(i*2,end=' ')
# a=[1,4,3,2]
# for i in reversed(a):
#     print(i,end=' ')
# a='aeiou'
# for i in enumerate(a):
#     print(i,end='')
# from itertools import zip_longest
#
# a=['a','b','c']
# d=(1,3,5,6)
# c='darshan'
# for i in zip_longest(a,d,c,fillvalue='*'):
#     print(i,end='')
# print(list(enumerate('after')))
# from itertools import zip_longest
#
# a=[1,2]
# b='a'
# for i in zip_longest(a,b,fillvalue=(0,'*')):
#  print(i,end=' ')
# a='string'
# s={}
# for i in a:
#     s[i]=ord(i)
# print(s)
# s='never give up'
# length=0
# for i in s:
#     length=length+1
# print(length)
# l=['yellow','red','black','pink','orange','green','red','pink','yellow']
# a={}
# for i in l:
#     a.update({i:l.count(i)})
# print(a)
# even=[]
# odd=[]
# a=1
# for i in range(1,21,1):
#     if(i%2==0):
#         even.append(i)
#     else:
#      odd.append(i)
# print(even)
# print(odd)
# s='hello123'
# for i in s:
#     if i in 'aeiouAEIOU' or i.isdigit():
#          print(i)
# l=["vaidegi","rahul","shivam","kapil","patil"]
# for i in l:
#     if len(i)%2==0:
#       i.capitalize()
#     else:
#         print(i)
# print(l)
from itertools import count
from traceback import print_tb

# l=["hello",1,23.4,5+6j,"guys",[2,3,4],True,False]
# sum=0
# for i in l:
#     if isinstance(i,(int,float,complex,bool)):
#       sum=sum+i
# print(sum)
# sum=0
# for i in l:
#     if isinstance(i,(int,float,complex,bool)):
#         sum=sum+i
# print(sum)
# s='abcanchdfh'
# f={}
# for i in s:
#     f.update({i:s.count(i)})
# print(f)
# a='hi how are you'
# rev={}
# for i in a.split():
#     rev[i]=i[::-1]
# print(rev)
# even=[]
# odd=[]
# for i in range(21):
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(even)
# print(odd)
# s='hello123'
# for i in 'aeiouAEIOU' or s.isdigit():
#     print(i)
# s=["vaidegi","rahul","shivam","kapil","patil"]
# for i in s:
#     print(i.capitalize())
d={"apple":45,"mango":67,"cherry":90,"berry":23}
p={"Kashmir":"India","America":"us","UK":"Toronto","Africa":"Uganda"}
for k,v in (d.items(), p.items()):
    print(k,v)