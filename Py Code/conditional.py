# k=['python','java','apple','max']
# for i in range(len(k)) :
#     print(i,k[i],end=' ')
# x=eval(input("Enter a number:"))
# i=0
# l=len(x)
# while i<l:
#     if x[i]%2==0:
#         print(i,x[i])
#     i+=1
# x=eval(input("Enter a number:"))
# for i in x:
#     if i%2==0:
#         print(i,end=' ')
# a=eval(input('enter list :  '))
# for i in range(len(a)):
#     print(i,a[i],end=' ')

# num=int(input("Enter a number: "))
# num2=int(input("Enter another number :"))
# while num<=num2:
#    print(num)
#    num+=1
# start = int(input("Enter start number: "))
# end = int(input("Enter end number: "))
#
# while start <= end:
#     print(start)
#     start += 1
# a=[12,-12,-15,12,13,-16]
# positive=[]
# i=0
# while i<len(a):
#    if a[i]>0:
#       positive.append(a[i])
#    i+=1
# a = [12, -12, -15, 12, 13, -16]
# positive = []
# i = 0
#
# while i < len(a):
#     if a[i] > 0:
#         positive.append(a[i])
#     i += 1
#
# print(positive)


# s='python'
# i=0
# while i<len(s):
#    print(s[i],end=' ')
#    i+=1
# l=[23,45,25,32,46,33,71,90]
# i=0
# while i<len(l):
#    if l[i]%2==0:
#       print(l[i])
#    i=i+1
# n=int(input('enter end index : '))
# i=1
# while i<=n:
#    print(i**2)
#    i=i+1
# a=eval(input('enter list of charactersc: '))
# i=0
# q=[]
# while i<len(a):
#    if a[i].isupper():
#       q.append(a[i])
#    i+=1
# print(q)
# a = list(input("Enter characters: "))
# i = 0
# q = []
#
# while i < len(a):
#     if a[i].isupper():
#         q.append(a[i],end='')
#     else:
#        print(a[i].upper(),end='')
#        q.append(a[i])
#        i = i + 1
#
n=5
while n>0:
    print(n)
    n=n//2
else:
    print("n is greater than 0")


