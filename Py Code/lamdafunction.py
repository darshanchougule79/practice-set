# x=lambda a,b: a+b
# print(x(2,3))
#
# z=lambda a: (a**2,a*2) #------->error to aviod error use--->(a**2,a*2)
# print(z(5))
#
# a=lambda i :i+1
# print(a(3))
#
# a=lambda i :i*2
# print(a(3))
#
# a=lambda i :i**2
# print(a(10))
#
# q=lambda x:x%2==0
# print(q(4))#------------->bool
#
# a=lambda i : 'even' if i%2==0 else 'odd'
# print(a(3))
# print(a(4))
#wap to
# x=lambda a:a/3
# print(x(8))
#
# x=lambda a:a-3
# print(x(7))
#
# x=lambda a:a**3
# print(x(3))
#
# x=lambda a: abs(a)
# print(x(-20))
#
# z=lambda a:a+10
# print(z(5))
#
# z=lambda a):a%5==0
# # print(z(10)
#
# z=lambda a,b: a if a>b else b
# print(z(10,3))
# print(z(4,14))
#
# x=lambda a,b: a+b
# print(x(2,3))
#
# x=lambda a,b: a*b
# print(x(2,3))
#
# x=lambda a,b: a-b
# print(x(2,3))
#
# x=lambda a,b: a/b
# print(x(2,3))
#
# x=lambda a,b:a%b
# print(x(2,3))
#
# x=lambda a,b: a if a>b else b
# print(x(2,3))
#
# x=lambda a,b:a if a<b else b
# print(x(2,3))
#
# x=lambda a,b: a+b
# print(x(2,3))
#
# x=lambda a,b:'equal' if a==b else 'not equal'
# print(x(2,3))
#
# x= lambda a:'positive' if  a>0 else 'negative'
# print(x(13))
# #
# x=lambda a:'pass' if a>=35 else 'fail'
# print(x(43))
# print(x(13))
# #
# x=lambda a:a if a>10 else 0
# print(x(43))
# print(x(9))
#
# x=lambda a:'divisible' if a%5==0 else -1
# print(x(19))
# print(x(5))
#
# x=lambda a:'adult' if a>=18 else 'child'
# print(x(17))
# print(x(18))
# print(x(19))
# #
# l=[1,2,3]
# x=lambda a:'yes' if a in l else 'no' #-->x=lambda a:'yes' if a in [1,2,3] else 'no'
# print(x(3))
# print(x(18))
#
# x=lambda a:'upper' if a.isupper() else 'lower'
# print(x('hi'))
# print(x('HI'))
#
# x=lambda a:len(a)
# print(x('hi'))
# print(x('hello'))
# #
# x=lambda a:a[::-1]
# print(x('hi'))
# print(x('hello'))
# #
# x=lambda a:a**3
# print(x(4))
# print(x(44))
#
# x=lambda a:'palindrome' if a[::-1]==a else 'not palindrome'
# print(x('palindrome'))
# print(x('mam'))
#
# a={'hi':'hello','dj':'darshan','you':'by'}
# x=lambda a:(a.keys(),a.values(),a.items())
# print(x(a))
#
# x=lambda a:(a[0],a[-1])
# print(x('hii'))
# print(x('123'))
#
# x=lambda a:len(a)
# a=eval(input('enter a iterable: '))#enter a iterable: '12345'
# print(x(a))  #5
#
# l=[1,2,3,4,5]
# k=[]
# for i in l:
#     k.append(i**2)
# print(k)   #----------------->looping
# #
# print([i**2 for i in l]) #--->comprihension
# #
# a=[1,2,3]
# x=lambda a:[i**2 for i in a]
# print(x(a))    #---------------->lambda function
#
# l=['darshan','mam','123','121']
# for i in l:
#     if i==i[::-1]:
#         print('palindrome')
#     else:
#         print('not palindrome')
# #
# x=lambda l:['palindrome' if i==i[::-1] else 'not palindrome' for i in l]
# print(x(l))
#
# a=lambda x:[i for i in enumerate(x)]
# print(a([11,22,33,44]))
#
# l=[11,22,33,44,55]
# for i in range(len(l)):
#     print(l[i])
# #
# a=lambda l:[(i,l[i]) for i in range(len(l))]
# print(a(l))
#
# x=lambda a:[(a,len(a) if isinstance(a,(list,set,tuple,str,dict)) else type(a))]
# print(x([1,2,3]))
# #
# x=lambda a:((a,len(a),{a:len(a)}))
# print(x('python'))
#--------------->Map------------->
# a=[1,2,3,4]
# x=lambda a:a**2
# print(list(map(x,a)))
#
# a=['1','2','3','4','5','6','7','8','9']
# def data(a):
#     return float(a)
# v=map(data,a)
# print(list(v))
#
# x=[1,-4,6,-9,8,-23]
# def data(x):
#     if x<0:
#         return 0
#     else:
#         return x
# v=map(data,x)
# print(list(v))
# z=lambda x:0 if x<0 else x
# print(list(map(z,x)))
#
# a=[-1,7,-8,10]
# def data(a):
#     if a<0:
#         return 'positive'
#     else:
#         return 'negative'
# v=map(data,a)
# print(list(v))
#
# a=[-1,7,-9,10]
# x=lambda a:'positive' if a>0 else 'negative'
# print(list(map(x, a)))
#
# z=['Python','jAva','sqL','powerBi']
# def data(z):
#     return(z.upper()) #------>return(z.swapcase())
# print(list(map(data,z)))
#
# x=lambda z:z.upper()
# print(list(map(x,z)))
#
# k=[1,2,3,4]
# z=lambda k:k*2
# print((list(map(z,k))))
# k=[1,2,3,4]
# z=lambda k:str(k)
# print((list(map(z,k))))
#
# a=['darshan','om']
# z=lambda a:'Mr.'+a
# print(list(map(z,a)))
# def func(a):
#     return 'MR.'+a
# w=map(func,a)
# print(list(w))
#
# x=[1.3,2.6,3.7]
# a=lambda x:round(x)
# print(list(map(a,x)))

# num=[0,1,'','python']
# a=lambda num:bool(num)
# print(list(map(a,num)))
#
# c=['A','B','C']
# def data(c):
#     return ord(c)
# x=map(data,c)
# print(list(x))
#
# s=['mom','darsan','level','python']
# a=lambda s:s==s[::-1]
# print(list(filter(a,s)))



#------------------------->using filter-------------->
a=['python','darshan','dars','kk']
q=lambda a :len(a)
print(list(filter(q,a)))
#
# n=[1,2,3,4,5,6]
# def even(n):
#         return n%2==0
# print(list(filter(even,n)))
#
y=[10,12,13,14,15,16]
def odd(y):
    return y%2==1
print(list(filter(odd,y)))
#
# d=['apple','banana','orange','cherry','']
# def empty(d):
#     return d!=''
# print(list(filter(empty,d)))
#
# x=[-2,4,-6,7]
# def positive(x):
#     return x>0
# print(list(filter(positive,x)))
# #
# s=[3,'om',9,None,False,'']
# def value(s):
#     return bool(s)
# print(list(filter(value,s)))
#
# w=['apple','anuty','banana','ornage','cherry']
# def start(w):
#     return w.startswith('a')
# print(list(filter(start,w)))
# z=lambda w: w.startswith('b')
# print(list(filter(z,w)))
# #
# s='abc56hf7'
# def digit(s):
#     return s.isdigit()
# print(set(filter(digit, s)))
#
# n=[15,45,98,95,76,75]
# def Check(n):
#     if n%10==5:
#         return n
# a=filter(Check,n)
# print(list(a))
#
#practices------------------->
# y='Hello world'
# z=lambda y:len(y)
# print(z(y))
#
# a= lambda q:([i**2 for i in q])
# print(a([1,2,3,4,5]))
#
# a=lambda a,b,c:a if (a>b and a>c) else (b if b>c else c)
# print(a(40,20,30))
#
# d=lambda a:a%10
# print(d(789))

# d=lambda a:int(str(a)[0])
# print(d(112399))
# #
# a=lambda a,b: a+b
# print(a('hello','world'))
#
# a={'heelo':'sony','darsha':'hello','ok':'kk'}
# s=lambda a:a.keys()
# print(s(a))
#
# x=lambda a:(a[0],a[-1])
# print(x('hello'))
# print(x('world'))
#
# q=lambda a:len(a)
# a=eval(input('enter a iterable :'))
# print(q(a))
#
# l=[1,2,3,4,5]
# q=lambda l:([i**2 for i in l])
# print(q(l))
#
# l=[100,200,300,400]
# q=lambda l:({v:i for i,v in enumerate(l)})
# print(q(l))
#
# q=lambda a:(a,len(a)) if isinstance(a,(list,tuple,str, )) else type(a)
# print(q(5))
# print(q('hello'))
# print(q({'a':10,'v':20}))
#
# q=lambda a:a if len(a)%2==0 else a[::-1]
# print(q('darshan'))
# print(q('hell'))
#

