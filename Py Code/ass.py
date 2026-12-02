# s='Python@1991'
# d=''
# for i in s:
#     if :
#         print(chr(ord(i)-32))
#     else:
#         print(i)
# print(d)


# a='GooD moRning'
# count=0
# for i in a:
#     if i in 'aeiouAEIOU':
#         count+=1
# print(count)
# a=['d.txt','f.png',]
# for i in a:
#     print(i.split('.')[0])
# s='hello good moring how are you'
# d={}
# for i in s.split():
#     d[i]=len(i)
# print(d)
# s='hi hello good morning'
# print(s[::-1])
# s='hi hello how are you'
# for i in s.split():
#     print(i[::-1],end=' ')

# s='Hi How are you'
# for i in s:
#     if i.isupper():
#       print(i)
# s='hi hello hoe are you'
# count=0
# for i in s.split(' '):
#   count+=1
# print(count)
# student={"A":{"Name":"Kiran","age":45},
#          "B":{"Name":"rock","age":55}}
# for i in student:
#     print(i)
#     for j in student[i]:
#         print(student.get(i,j))
# s='hi i am darshan and you'
# d=0
# for i in s.split():
#     if len(i)>d:
#         d=len(i)+d
# print(d)
# s={(10,20,30),(40,50,60)}
# l=[]
# for i in s:
#     for j in i:
#         l.append(j)
# print(l)
# s='hi hello welcome to python programing'
# d={}
# for i in s.split():
#     if i[0] not in d:
#         d[i[0]]=[i]
#     else:
#         d[i[0]]+=[i]
# print(d)
# l=[[1,2,3],[4,5,6],[7,8,9]]
# count=0
# for i in l:
#     for j in i:
#         count+=j
# print(count)
# s=['apple','ant','bat','ball']
# count={}
# for i in s:
#      first=i[0]
#      if first in count:
#             count[first]+=1
#      else:
#             count[first]=1
# print(count)
# s=[4,6,7,8]
# g=s[0]
# for i in s:
#     if i>g:
#         g=i
# print(g,end=" ")
# s = {
#     "A": {"math": 80, "science": 70},
#     "B": {"math": 60, "science": 90},
#     "C": {"math": 75, "science": 85}
# }
# for i in s:
#     total=0
#     for j in s[i]:
#         total+=s[i][j]
#     print(i,total)
#
#
#
# for name in s:
#     total = 0
#     for subject in s[name]:
#         total +=s[name][subject]
#     print(f"{name} Total Marks: {total}")
# v=[0,1,2,3,4,5,6]
# for i in v:
#     if i%2==0:
#         v.remove(i)
# print(v)
# s='hi hello pro gamer'
# d={}
# l=s.split(' ')
# for i in range (len(l)):
#     if l[i][0] not in d:
#         d[l[i][0]]=[]
#     d[l[i][0]].append(l[i])
# print(d)
# s=eval(input('enter string: '))
# i=0
# l=len(s)
# f=[]
# g=[]
# while i<l:
#     if s[i] not in 'aeiouAEIOU':
#         f.append(s[i])
#     else:
#         g.append(s[i])
#     i+=1
# print(f)
# print(g)
# l=['sun flower','lily flower','mari gold']
# e={}
# for i in l:
#     rev = i.split()
#     if rev[1] not in e:
#         e[rev[1]]=[rev[0]]
#     else:
#         e[rev[1]]+=[rev[0]]
# print(e)
# s='hello good moring'
# d={}
# for i in s.split():
#     d[i]=len(i)
# print(d)
# s=['de.txt','df.jpg','gh.png']
# d={}
# for i in s:
#     f=i.split('.')
#     d[f[0]]=f[1]
# print(d)
# s='123'
# d=s[::-1]
# print(d)
# s=[3,4,5,6,7]
# ss=[]
# for i in range(len(s)-1,-1,-1):
#     ss.append(s[i])
# print(len(s))
# fruits=['apple','banana','cherry']
# # Loop through fruits, break at "banana"
# for i in fruits:
#     print(i)
#     if i == 'banana':
#       break
# n=9
# for i in range(2,n//2):
#     if n%i==0:
#         print('not prime')
#         break
#     else:
#         print('prime')
# i=2
# num=9
# while i<=num//2:
#     if num%i==0:
#         print('not prime')
#         break
#     i+=1
# else:
#         print('prime')
# n=725
# rev=''
# c=0
# while n!=0:
#     re=n%10
#     rev+=str(re)
#     n=n//10
# print(rev)
# l=['python.py','hd.txt']
# f={}
# for i in l:
#     d = i.split(('.'))
#     f[d[-1]]=d[0]
# print(f)
# a='aabcddd'
# for i in a:
#     if a.count(i)==1:
#         print(i)
# n=7
# for i in range(2,n//2+1):
#     if n%2==0:
#         print('  prime')
#         break
# else:
#     print(' not prime')
# d=1234
# c=0
# while d!=0:
#     rem=d%10
#     c=c+rem
#     d=d//10
# print(c)
#
