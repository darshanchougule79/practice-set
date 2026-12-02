#First occerance
# y=[10,40,40,50,30,40,60]
# k=40
# ans=-1
# def sea(y,key):
#     li=0
#     hi=len(y)-1
#     while li<=hi:
#         mid=(li+hi)//2
#         if y[mid]==key:
#             ans=mid
#             hi=mid-1  #for first hi=mid-1
#         elif k>y[mid]:
#             li=mid+1
#         else:
#             hi=mid-1
#     return ans
# s=sea(y,k)
# print(s)

#
#last occernace
# y=[10,40,40,40,40,50,60]
# k=70
#
# def sea(y,k):
#     li=0
#     ans = -1
#     hi=len(y)-1
#     while li<=hi:
#         mid=(li+hi)//2
#         if y[mid]==k:
#             ans=mid
#             li=mid+1   #for last occernce li=mid+1
#         elif k>y[mid]:
#             li=mid+1
#         else:
#             hi=mid-1
#     return ans
# s=sea(y,k)
# print(s)

# #nth occerance
# y=[10,20,40,40,40,40,50,60]
# k=40
#
# def sea(y,k):
#     li=0
#     ans = -1
#     hi=len(y)-1
#     while li<=hi:
#         mid=(li+hi)//2
#         if y[mid]==k:
#             ans=mid
#             hi=mid-1   #first
#         elif k>y[mid]:
#             li=mid+1
#         else:
#             hi=mid-1
#     return ans
# # s=sea(y,k)
# # print(s)
# def nth(y,k,n):
#     if n<0:
#           return -1
#     first=sea(y,k)
#       if first==-1:
#           return -1
#     index=first+(n-1)
#     if index<len(y) and y[index]==k:
#         return index
#     else:
#         return -1
# f=nth(y,k,3)
# print(f)
#
# ------------------------------>count
# y=[10,40,40,40,40,40,50,60]
# k=40
# ans=-1
# def firstsc(y,key):
#     li=0
#     hi=len(y)-1
#     while li<=hi:
#         mid=(li+hi)//2
#         if y[mid]==key:
#             ans=mid
#             hi=mid-1  #for first hi=mid-1
#         elif k>y[mid]:
#             li=mid+1
#         else:
#             hi=mid-1
#     return ans
# def last(y,k):
#     li=0
#     ans = -1
#     hi=len(y)-1
#     while li<=hi:
#         mid=(li+hi)//2
#         if y[mid]==k:
#             ans=mid
#             li=mid+1   #for last occernce li=mid+1
#         elif k>y[mid]:
#             li=mid+1
#         else:
#             hi=mid-1
#     return ans
# # s=sea(y,k)
# # print(s)
# def nth(y,k):
#     first=firstsc(y,k)
#     if first==-1:
#         return 0
#     lastsc=last(y,k)
#     return lastsc-first+1
# f=nth(y,k)
# print(f)
#
# s=[2,3,40,40,50,60,70]
# k=40
# def search(s,k):
#     ans = -1
#     low=0
#     high=len(s)-1
#
#     while low<=high:
#         mid = (high + low) // 2
#         if k==s[mid]:
#             ans=mid
#             high=mid-1
#
#         elif k<s[mid]:
#             high = mid - 1
#         else:
#             low = mid + 1
#     return ans
#
# s=search(s,k)
# print(s)
#---------------->binary search
# arr=[10,34,53,60,82,90]
# x = 60
# def search(arr,x):
#     ans = -1
#     low = 0
#     high = len(arr)-1
#     while low <= high:
#         mid = (low+high)//2
#         if arr[mid] == x:
#             ans = mid
#             return ans
#         elif arr[mid] < x:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return ans
# print(search(arr,x))
#
#-------------------->nth occerance
# arr=[10,34,53,60,60,60,82,90]
# x = 60
# def last(arr,x):
#     ans = -1
#     low = 0
#     high = len(arr)-1
#     while low <= high:
#         mid = (low+high)//2
#         if arr[mid] == x:
#             ans = mid
#             high = mid - 1
#
#         elif arr[mid] < x:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return ans
#
# def occurrence(arr,x,n):
#     if n<=0:
#         return -1
#     firstsc=last(arr,x)
#     index=firstsc+(n-1)
#     if firstsc!=1 and 0<=index<=len(arr)-1 and arr[index]==x:
#         return index
#     else:
#         return -1
# print(occurrence(arr,x,1))
# print(occurrence(arr,x,2))
#
#count










