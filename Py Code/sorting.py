#----------------> bouble sort
#
# x=[2,23,34,566,776,5,33,334,233]
# for i in range(len(x)-1):
#     if x[i]>x[i+1]:
#         x[i],x[i+1]=x[i+1],x[i]
# print(x)
# for i in range(len(x)-2):
#     if x[i]>x[i+1]:
#         x[i],x[i+1]=x[i+1],x[i]
# print(x)
# for i in range(len(x)-3):
#     if x[i]>x[i+1]:
#         x[i],x[i+1]=x[i+1],x[i]
# print(x)
# for i in range(len(x)-4):
#     if x[i]>x[i+1]:
#         x[i],x[i+1]=x[i+1],x[i]
# # print(x)
# x=[34,25,43,16,11,0.5]
# for i in range(len(x)):
#     print(i)
#     for j in range(len(x)-1-i):
#         if x[j]>x[j+1]:
#             x[j],x[j+1]=x[j+1],x[j]
# print(x)
#
#
# print()
# for i in range(len(x)):
#     for j in range(len(x)-1-i):
# #         if x[j]>x[j+1]: #for asending >
# #             x[j],x[j+1]=x[j+1],x[j]
# # print(x)
#      print(i,j)
#
# d=[12,33,23,24,34,5,65,67,2,46]
# print(sorted(d))
# for i in range(len(d)):
#     for j in range(len(d)-1-i):
#         if d[j] < d[j+1]:    #for < decending
#             d[j],d[j+1]=d[j+1],d[j]
# print(d)
#
# a=[5,2,8,1,9]
# swap=0
# intreation=0
# for i in range(len(a)):
#
#     for j in range(len(a)-1-i):
#
#         if a[j]>a[j+1]:
#           a[j],a[j+1]=a[j+1],a[j]
#           intreation += 1   #4
#         swap+=1   #10
# print(intreation)
# print(swap)
#
#------------------------>selelction sort --> take one assumed position(min value)
# x=[100,2,20,35,40,9,18]
# minp=0
# for i in range(1,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[0],x[minp]=x[minp],x[0]
# print(x)
# for i in range(2,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[1],x[minp]=x[minp],x[1]
# print(x)
# for i in range(3,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[2],x[minp]=x[minp],x[2]
# print(x)
# for i in range(4,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[3],x[minp]=x[minp],x[3]
# print(x)
# for i in range(5,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[4],x[minp]=x[minp],x[4]
# print(x)
# for i in range(6,len(x)):
#       if x[minp]>x[i]:  #if 100>2 --true
#         minp=i
# x[5],x[minp]=x[minp],x[5]
# print(x)
#
# s=[1000,250,1500,50,33,2,0.5]
# for i in range(len(s)-1):
#     mid=i
#     for j in range(i+1,len(s)):
#         if s[j]<s[mid]:
#             mid=j
#     s[i],s[mid]=s[mid],s[i]
# print(s)
# for i in range(len(s)):
#     print(i,end=" ")
#
# x=[34,25,43,16,11,0.5,1]
# for i in range(len(x)-1):
#     min=i
#     for j in range(i+1,len(x)):
#         if x[j]<x[min]:
#             min=j
#     x[i],x[min]=x[min],x[i]
# print(x)
#------------------------------>insertion sort
#
# s=[7,3,11,5,2,6,1]
# for pass_value in range(1,len(s)):
#     i=pass_value
#     while i!=0 and s[i]<s[i-1]:
#         s[i],s[i-1]=s[i-1],s[i] #after true it swap and decrement
#         i-=1
# print(s)
#
# s=[11,17,5,1,6,0,1]
# for i in range(1,len(s)):
#     d=i
#     while d!=0 and s[d]<s[d-1]:
#         s[d],s[d-1]=s[d-1],s[d]
#         d-=1
# print(s)
# x=[34,25,43,16,11,0.5]
# for i in range(1,len(x)):
#     while i!=0 and x[i]<x[i-1]:
#         x[i],x[i-1]=x[i-1],x[i]
#         i=i-1
#     print(x)

#
#------------>merge sort
#
# x=[1,8,7,5,3,6]
#
# def merge(x,l,r):
#     k=0
#     i=0
#     j=0
#     while i<len(l) and j<len(r):
#         if l[i]<r[j]:
#             x[k]=l[i]
#             i+=1
#             k=k+1
#         else:
#             x[k]=r[j]
#             j=j+1
#             k=k+1
#     while i<len(l):
#         x[k]=l[i]
#         i+=1
#         k=k+1
#     while j<len(r):
#         x[k]=r[j]
#         j=j+1
#         k=k+1
# def merge_sort(x,li,hi):
#     if li>=hi:
#         return
#     mid=(li+hi)//2
#     left=x[:mid+1:]
#     right=x[mid+1::]
#     print(left,right)
#     merge_sort(left,0,len(left)-1)
#     merge_sort(right,0,len(right)-1)
#     merge(x, left, right)
# merge_sort(x,0,len(x)-1)
# print(x)
from unittest import result

from numpy.matlib import empty
#
# x=[1,8,7,5,3,6,4]
# def merge_sort(x):
#     if len(x)<=1:
#         return x
#     mid=len(x)//2
#     left=merge_sort(x[:mid])
#     right=merge_sort(x[mid:])
#     return merge(left,right)
# def merge(left,right):
#     print("left:",left)
#     print("right:",right)
#     i,j=0,0
#     empty=[]
#     while i<len(left) and j<len(right):
#         if left[i]<=right[j]:
#             empty.append(left[i])
#             i=i+1
#         else:
#             empty.append(right[j])
#             j=j+1
#     empty.extend(left[i:])
#     empty.extend(right[j:])
#
#     return empty
# print(merge_sort(x))
#
# x=[23,77,12,45,2,4,8,11,3]
# def divide(x):
#     if len(x)<=1:
#         return x
#     middle=len(x)//2
#     left=divide(x[:middle])
#     right=divide(x[middle:])
#     print(left)
#     print(right)
#     return merge(left,right)
# def merge(left,right):
#     i=0
#     j=0
#     empty=[]
#     while i<len(left) and j<len(right):
#         if left[i]<=right[j]:
#             empty.append(left[i])
#             i+=1
#         else:
#             empty.append(right[j])
#             j+=1
#
#     empty.extend(left[i:])
#     empty.extend(right[j:])

#     return empty
# print(divide(x))
#
#------------->quick sort -------------------<
# z=[4,3,2,1]
# def sorting(z,low,high):
#     p=z[low]
#     i=low+1
#     j=high
#     while i<=j:
#         while i<=j and z[i]<p:
#             i=i+1
#         while i<=j and z[j]>p:
#             j=j-1
#         if i<=j:
#             z[i],z[j]=z[j],z[i]
#             i+=1
#             j-=1
#     z[low],z[j]=z[j],z[low]
#     return j
# def quick(z,low,high):
#     if low>=high:
#         return
#     j=sorting(z,low,high)
#     quick(z,low,j-1)
#     quick(z,j+1,high)
# quick(z,0,len(z)-1)
# print(z)
#
# s=[10,56,23,90,11,45,1,23,0.5]
# def sorting(s,low,high):
#     p=s[low]
#     i=low+1
#     j=high
#     while i<=j:
#         while i<=j and s[i]<p:
#             i=i+1
#         while i<=j and s[j]>p:
#             j=j-1
#         if i<=j:
#             s[i],s[j]=s[j],s[i]
#             i=i+1
#             j=j-1
#     s[low],s[j]=s[j],s[low]
#     return j
# def quick(s,low,high):
#     if low>=high:
#         return
#     j=sorting(s,low,high)
#     quick(s,low,j-1)
#     quick(s,j+1,high)
# quick(s,0,len(s)-1)
# print(s)




















