# import re
# x = "Morning Class"
# y = re.match("Morning", x)
#
# print(y.start())
# print(y.end())
# print(y.group())
# print(y)
# x="Morning Class"
# a=re.fullmatch("Morning Class",x)
# print(a.start())
# print(a.end())
# print(a.group())
# print()
# b=re.fullmatch("Morning Clas",x)
# print(b)
# print()
# c=re.fullmatch("ning Class",x)
# print(c)
# print()
# d=re.fullmatch("Morning",x)
# print(d)
# s='Good luck'
# e=re.search("G",s)
# print(e)
# e1=re.search("o",s)
# print(e1)
# e2=re.search("luck",s)
# print(e2)
# e3=re.search("F",s)
# print(e3)
#finditer()
# d="Python Programming Part"
# n=re.finditer("X",d)
# for i in n:
#     print(i,"------>P")
# print(list(n))
# sub()
#new_var=re.sub("PatterN","replace_char"
#                           ,string_name,count)
# x="Good Luck"
# y=re.sub("o","*",x,3)
# print(y)
#
# y1=re.sub("Good","Python",x)
# print(y1)
#
# y=re.subn("o","*",x,300)
# print(y)
#
# y1=re.subn("Good","Python",x)
# print(y1)
# s="GOOD luck Guys well COME TO ALL12345678"
# x=re.findall('[a-z]',s)
# print(x)
# print()
#
# r=re.findall('[^GOOD]',s)
# print(r)
# y=re.findall('[A-Z]',s)
# print(y)
# print()
# z=re.findall('[0-9]',s)
# print(z)
#
# z1=re.findall('[A-Za-z]',s)
# print(z1)

# d=re.findall('[A-Za-z0-9]',s)
# print(d)
#
# print()
#
# e=re.findall('[^A-Z]',s)
# print(e)
# w="ALL all 2345678 #$%^&*() "
# e=re.findall(r"\d+",w)
# print(e)
#
# print()
#
# e1=re.findall(r'\D',w)
# print(e1)
#
# print()
#
# e2=re.findall(" ",w)
# print(e2)
# print()
# e3=re.findall(r"\s",w)
# print(e3)
# import re
# x='abc~@ -_ + s1hy'
# y=re.findall('\\s',x) #------>only space
# print(y)
# print()
# y=re.findall('\\S',x) #------>apart from space
# print(y)
# print()
# y=re.findall('\\w',x)  #------>only words with '_'
# print(y)
# print()
# y=re.findall('\\W',x)  #----->only special char
# print(y)
# print()
# y=re.findall('^abc',x)  #---->only with '^' startswith
# print(y)
# print()
# y=re.findall('s1hy$',x)  #----->endswith using '$'
# print(y)
# print()
# d='aaabbbbhhhaaddda'
# t=re.finditer('a',d) #------> only single char show
# for i in t:
#     print(i)
# f=re.finditer('a+',d)  #------->if '+' it show group of char as well as single
# for i in f:
#     print(i)
# f=re.finditer('a*',d)  #------>if '*' use it will show group and also empty for other char
# for i in f:
#     print(i)
# f=re.finditer('a?',d)  #------->if '?' it show single and other char as a space or empty
# for i in f:
#     print(i)
#-------------------------------->join------------------->
# x='Python'
# print('*'.join(x))  #---------> P*y*t*h*o*n
#
# s=['python','java','sql']
# print(','.join(s))
#
# import re
# d=['Python.py','Java.pdf','SQL.txt']
# for i in d:
#     data=re.findall('[A-Za-z]+\.[A-Za-z]+',i)
#     print(''.join(data))
# a=['1234-5678-8888','1323-2434-5555'] #adharcard
# for i in a:
#     r=re.findall('[0-9]{4}-[0-9]{4}-[0-9]{4}',i)
#     print(r)

# s='ABCDE1234E' #PANCARD
# x=re.findall('[A-Z]{5}[0-9]{4}[A-Z]{1}',s)  #it covert into list
# print(x)

#ass------------>
#1
import re
from re import findall

# a=' the cost of book is 100'
# x=re.findall('\\d+',a) #//use--->'[0-9]'
# print(x)
#2
# b='hello HOW ARE YOU'
# x=re.findall('\\w+',b) #/w+
# print(x)
#3
# c='HELLO world welcome to python how sre you'
# x=re.findall(' ',c)
# x1=findall('\\s',c)
# print(len(x))
# print(len(x))
#4
# w='PYTHON12nRGS567exp2'
# x=re.findall('[0-9]',w)
# print(x)
# sum=0
# for i in x:
#     sum=sum+int(i)
# print(sum)
#5
# e='the cost of the book is 100'
# x=re.findall('[^0-9]+',e)
# print(x)
#6
# z='abcdefghijklmnopqrstuvwxyz'
# x=re.findall('[+abcd]+',z)
# print(x)
#7
# w='@darsHH&* hello* $£ 12^%8 '
# z=re.findall('\\W',w)
# print(z)
#8
# s=('downloading archive.zip '
#    'to download hero.py '
#    'afternoon.txt '
#    'and slicing.jpeg ')
# z=re.findall('[A-Za-z]+\\.[A-Za-z]+',s)
# print(z)
# z=re.findall('\\.[A-Za-z]+',s) #----->only for after '.'
# print(z)
# z=re.findall('[A-Za-z]+\\.',s)  #---->only brfore '.'
# print(z)
#9
# s=('kop 416119 '
#    'and chinchwad pincode is 24411 '
#    'also it in maha state123')
# z=re.findall('\\d{6}+',s)
# print(z)
# z=re.findall(r'\b\d{6}+',s)
# print(z)
# z=re.findall('[0-9]{6}+',s)
# print(z)
#10
# a='my aadhar card number is 1234-5678-1234'
# x=re.findall('[0-9]{4}-[0-9]{4}-[0-9]{4}',a) #use //d in place of [0-9]
# print(x)
#11
# z=('my pan card number is QWERW1234R '
#    'and your is asdfg1234i'
#    'father pan is QSDFG5432U')
# z=re.findall('[A-Z]{5}[0-9]{4}[A-Z]{1}',z)
# print(z)
#13
# a='https://www.google.com'
# x=re.findall('[A-Za-z]+',a)
# print(x)
# x=re.findall('.+',a)
# print(x)
#14
a=['Om Liii Kn',
   'Rhe Rj Gout ',
   'Ri Thry Tjfu',
   'Gfrj Grfj Tj']
for i in a:
    x=re.findall('[A-Z]',i)
    print(''.join(x))
    # print(''.join(x))
    # print(''.join(x))
