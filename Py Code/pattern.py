#
# # primary digonal
# for i in range(1,6):
#     for j in range(1,6):
#         if i==j:
#             print("*",end=' ')
#         else:
#             print(" ",end=' ')
#     print()
# # o/p --->
# # *
# #   *
# #     *
# #       *
# #         *
#
# """
# """
# # secondary digonal-->
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j==n+1 or i==j:
#             print("*",end=' ')
#         else:
#             print(" ",end=' ')
#     print()
# # o/p -->
# #         *
# #               *
# #             *
# #           *
# #         *
# #       *
# #     *
# #   *
# # *
# """
# """
# # to print middle matrix -- use--> 5 as digonal number.
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j==n//2+1 or j==n//2+1:
#             print("*",end=' ')
#         else:
#             print("#",end=' ')
#     print()
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==n//2+1 or j==n//2+1 or i==n:
#             print("*",end=' ')
#         else:
#             print("#",end=' ')
#     print()
# # o/p:--->
# # enter the digonal number:-->5
# # * # #
# # * # #
# # * * * * *
# # * # #
# # * * * * *
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==n or j==1:
#             print("*",end=' ')
#         else:
#             print("#",end=' ')
#     print()
# # o/p:-->
# # enter the digonal number:-->5
# # * # # # #
# # * # # # #
# # * # # # #
# # * # # # #
# # * * * * *
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
# for j in range(1,n+1):
# if i==n or j==1 or i==n or j==1:
#     print("*",end=' ')
#     else:
#         print("#",end=' ')
# # enter the digonal number:5
# # o/p:-->
# # enter the digonal number:-->5
# # * * * * *
# # * # # # *
# # * # # # *
# # * # # # *
# # * * * * *
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==n or j==1 or i==j or j==n:
#             print("*",end=' ')
#         else:
#             print("#",end=' ')
#     print()
# # o/p:--->
# # enter the digonal number:-->5
# # * # # # *
# # * * # # *
# # * # * # *
# # * # # * *
# # * * * * *
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==1 or i==n or i==n//2+1 or j==n//2+1 or i+j==n+1:
#             print("*",end=' ')
#         else:
#             print("-",end=' ')
#     print()
# # o/p--->
# # enter the digonal number:-->5
# # * * * * *
# # - - * * -
# # * * * * *
# # - * * - -
# # * * * * *
# """
# """
# n=int(input("enter the digonal number:-->"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==1 or j==1 or i==n or j==n or i==n//2+1 or j==n//2+1 or i+j==n+1 or i==j:
#             print("*",end=' ')
#         else:
#             print("  ",end=' ')
#     print()
# # o/p-->
# # enter the digonal number:-->7
# # * * * * * * *
# # * *    *    * *
# # *    * * *    *
# # * * * * * * *
# # *    * * *    *
# # * *    *    * *
# # * * * * * * *
# """
# """
# n=5
# for i in range(1,n+1):
#     for j in range(1,n):
#         if j==1 or j==n-1 or i==n-n//2:
#             print("*",end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p-->
# # * - - *
# # * - - *
# # * * * *
# # * - - *
# # * - - *
# """
# """
# n=2
# for i in range(1,5):
#     for j in range(1,n+1):
#         print("*",end=" ")
#     print()
# # o/p--->
# # * *
# # * *
# # * *
# # * *
# """
# """
# for i in range(1,4):
#     for j in range(1,6):
#         print("*",end=" ")
#     print()
# # o/p-->
# # * * * * *
# # * * * * *
# # * * * * *
# """
# """
# for i in range(1,6):
#     for j in range(1,6):
#         if i>=j:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p--->
# # * - - - -
# # * * - - -
# # * * * - -
# # * * * * -
# # * * * * *
# """
# """
# for i in range(1,6):
#     for j in range(1,6):
#         if i<=j:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p:-->
# # * * * * *
# # - * * * *
# # - - * * *
# # - - - * *
# # - - - - *
# """
# """
# n=5
# for i in range(1,6):
#     for j in range(1,n+1):
#         if i+j>=n+1:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p-->
# # - - - - *
# # - - - * *
# # - - * * *
# # - * * * *
# # * * * * *
# """
# """
# n=5
# for i in range(1,6):
#     for j in range(1,n+1):
#         if i+j<=n+1:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p--->
# # * * * * *
# # * * * * -
# # * * * - -
# # * * - - -
# # * - - - -
# """
# """
# n=7
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if i+j <= n*2 and j-i >=0:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p-->
# # * * * * * * * * * * * * *
# # - * * * * * * * * * * * -
# # - - * * * * * * * * * - -
# # - - - * * * * * * * - - -
# # - - - - * * * * * - - - -
# # - - - - - * * * - - - - -
# # - - - - - - * - - - - - -
# """
# """
# n=7
# for i in range(1,n+1):
#     for j in range(1,n*2):
#         if i+j>=n+1 and j-i<=n-1:
#             print("*", end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p:-->
# # - - - - - - * - - - - - -
# # - - - - - * * * - - - - -
# # - - - - * * * * * - - - -
# # - - - * * * * * * * - - -
# # - - * * * * * * * * * - -
# # - * * * * * * * * * * * -
# # * * * * * * * * * * * * *
# """
# # n=5
# # for i in range(1,6):
# #     for j in range(1,4):
# #         if i+j==4 and j-i>=-2:
# #             print('*',end='')
# #     else:
# #         print(" ",end=" ")
# #     print()
# # n=7   # ****
# # for i in range(1,n*2):
# #     for j in range(1,n+1):
# #         if i+j>=n+1 and j-i>=(n-1):
# #             print('*',end=' ')
# #         else:
# #             print('-',end=' ')
# #     print()
# """
# n=5
# for i in range(1,n*2):
#     for j in range(1,n+1):
#         if i+j<=n*2 and j-i<=0:
#             print('*',end=' ')
#         else:
#             print("-",end=" ")
#     print()
# # o/p---->
# # * - - - -
# # * * - - -
# # * * * - -
# # * * * * -
# # * * * * *
# # * * * * -
# # * * * - -
# # * * - - -
# # * - - - -
# """
# """
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j==4 or j-i==-2 or j-i==2 or i+j==8:
#             print("*",end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p--->
# # - - * - -
# # - * - * -
# # * - - - *
# # - * - * -
# # - - * - -
# """
# """
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i+j==n//2+2 or j-i==n//2 or j-i==-(n//2) or i+j==n*2-n//2:
#             print("*",end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p--->
# #     *
# #   *   *
# # *       *
# #   *   *
# #     *
# """
# """
# for i in range(1,6):
#     for j in range(1,6):
#         if i>=j:
#             print(j,end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# # o/p---> to print the i --->
# # 1
# # 2 2
# # 3 3 3
# # 4 4 4 4
# # 5 5 5 5 5
# #
# # o/p---> to print j  --->
# # 1
# # 1 2
# # 1 2 3
# # 1 2 3 4
# # 1 2 3 4 5
# """
# """
# n=5
# for i in range(n):
#     print(" "*(n-i-1) + '*'*(i+1))
#     for j in range(n-2,-1,-1):
#         print(' '*(n-i-1)+'* '*(i+1))
# # o/p:---->
# #    *
# #     *
# #     *
# #     *
# #     *
# #    **
# #    * *
# #    * *
# #    * *
# #    * *
# #   ***
# #   * * *
# #   * * *
# #   * * *
# #   * * *
# #  ****
# #  * * * *
# #  * * * *
# #  * * * *
# #  * * * *
# # *****
# # * * * * *
# # * * * * *
# # * * * * *
# # * * * * *
# """
# """
# n=3
# for i in range(1,n*2):
#     for j in range(1,n*2):
#         if (i+j<=6 and j-i>=0 and i<=n) or (i+j>=6 and i>=n and j-i<=0):
#             print("*",end=" ")
#         else:
#             print("-",end=" ")
#     print()
# # o/p--->
# # * * * * *
# # - * * * -
# # - - * - -
# # - * * * -
# # * * * * *
