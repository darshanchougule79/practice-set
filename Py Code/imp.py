# num=15
# for i in range(2,num//2):
#     if num % i == 0:
#         print('not prime')
#         break
# else:
#     print('prime')
# n=10
# str=''
# while n!=0:
#     if n%2==1:
#         str='1'+str
#     else:
#         n%2==0
#         str='0'+str
#     n=n//2
# print(str)
# num=1010
# op=0
# i=0
# while len(str(num))>0:
#     if i==1:
#         op=op+2**i
#     num=num//10
#     i=i+1
# print(op)
# l=['ant','apple','bat','ball']
# c=0
# for i in range(len(l)):
#     for j in range(i+1,len(l)):
#         print(l[i],l[j])
# st='darshan'
# for i in range (-1,-1-len(st),-1):
#     print(i,st[i])
# n=7
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j==n//2+1 or i==1:
#             print("*",end=" ")
#         else:
#             print(' ',end=" ")
#     print()
# n=7
# for i in range(1,n-1):
#     for j in range(1,n+1):
#         if i+j>=n-1 and j-i<=2 :
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()
# n=13
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j>=n//2+2 and i+j<=n*2-n//2 and j-i<=n//2 and j-i>=-(n//2):
#             print('*',end=' ')
#         else:
#             print(' ',end=' ')
#     print()
# l1=[1,2,3,4]
# l2=[3,4,5,6]
# for i in l1:
#     for j in l2:
#         if i==j:
#             print(i,j)
# l=[3,5,-2,8,11]
# l.sort(reverse=False)
#
# for i in l:
#     for j in l:
#         pass
# print(i*j)
# l={'sun flower','tiger animal','sanke animal','lotus flower','eagle bird','lily flower'}
# d={}
# for i in l:
#     rev=i.split()
#     if rev[-1] not in d:
#         d[rev[-1]]=[rev[0]]
#     else:
#         d[rev[-1]]+=[rev[0]]
# print(d)
# n=13
# for i in range(1,n//2+2):
#     for j in range(1,n+1):
#         if i+j>=n//2+2 and j-i<=n//2:
#             print(j,end=" ")
#         else:
#             print(' ',end=" ")
#
# s='a1b2c3d4'
# l=[i for i in s if i.isdigit()]
# print(l)
# l=[5,-3,7,-2,9]
# s=[0 if i<0 else i for i in l ]
# print(s)
# l=['hi','python','java','c','django']
# s=[len(i) for i in l if len(i)>3]
# print(s)
# s='p y t h o n'
# l=[i for i in s.split(' ')]
# print(l)
#------------->armstrong number---------->
# n=153
# res=0
# l=n
# for i in range(len(str(n))):
#     l=n%10
#     res=res+l**3
#     n=n//10
# print(res)
#
# l=['python','ai']
# print([j for i in l for j in i])
# l=[['hii','hello'],['python','is'],['very','easy']]
# print([j  for i in l for j in if len(j)>3])
# l=[[1,2],[3,4],[5,6]]
# print([j*2 for i in l for j in i])
# l=['a1b2','c3d4']
# print([j for i in l for j in i if j.isdigit()])
from itertools import zip_longest

# l=[1,2,3]
# a=['a','b']
# print([ (i,j) for i in l for j in a])
# l=[[1,2,3],[4,5,6],[7,8,9]]
# print([j for i in l for j in i if j%2==0])
# l=[[1,2,3],[4,5,6]]
# print([ 'E' if j%2==0  else 'O' for i in l for j in i])
# l=[[1,2,3],[4,5]]
# print([j**2 if j%2==0 else j**3 for i in l for j in i])
# l=['Python','AI']
# print([j.upper()  if j in 'aeiouAEIOU' else j for i in l for j in i])
# l=[[5,12,7],[20,3]]
# print(['big' if j>10 else j for i in l for j in i])
#
# l=[['hii','hello'],['python','is'],['data','science']]
# print([j for i in l  for j in i if len(j)>=5])









