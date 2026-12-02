# e=['welcome','spam','demo','sql','pen','men','hi']
# def demo(e):
#     l=[]
#     for i in e:
#         if len(i)%2==0:
#             l.append(i)
#         else:
#             l.append(i[::-1])
#     yield l
# s=demo(e)
# # print(s) #---------->object address
# # print(list(s))#---------->typecasting
# # for i in s:
# #     print(i)  #------------------->using looping to aviod object address
# print(next(s))


# print([i for i in range(1,10)])
# a=([i for i in range(1,10) if i%2==0])#------->comprihencane using list,set,dict and but in tuple it show objct address
# print(a)
#--------->to achieve in tuple using generater------->
# b=(i for i in range(1,10) if i%2==0)
# print(b) #------>show object address
# print(list(b)) #------------>use typecsting
#1
# def operations(a, b):
#     yield a + b
#     yield a - b
#     yield a * b
#     yield a / b if b != 0 else "Division not possible"
#
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))
#
# for i in operations(a, b):
#     print(i)
#-----2
# def divisible_by_5(lst):
#     for i in lst:
#         if i % 5 == 0:
#             yield i
#
# l = [34,55,60,56,78,90,25,40]
# print(list(divisible_by_5(l)))
#-----3
# import math
#
# def sqrt_generator(lst):
#     for i in lst:
#         yield math.sqrt(i)
#
# l = [25,36,49,81,9,16]
# #
# for i in sqrt_generator(l):
#     print(i)
#----4
# def word_length_gen(lst):
#     for word in lst:
#         yield (word, len(word))
#
# l = ["instagram","facebook","whatsapp","meta","oracle"]
#
# print(dict(word_length_gen(l)))
#------5
# def numeric_values(lst):
#     for i in lst:
#         if isinstance(i, (int, float)):
#             yield i
#
# l = ["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]
# print(list(numeric_values(l)))
#-----6
# def reverse_individual(lst):
#     for i in lst:
#         if isinstance(i, (str, int, float)):
#             yield str(i)[::-1]
#         else:
#             yield i
#
# l = ["flipkart","Amazon",78,[2,3,4],78,9.87,(5,3),45.36]
# print(list(reverse_individual(l)))
#-------7
# def odd_length_strings(lst):
#     for i in lst:
#         if len(i) % 2 != 0:
#             yield i
#
# l = ["alexa","siri","google","cortrena"]
# print(list(odd_length_strings(l)))
#--------8
# def square_cube(lst):
#     for i in lst:
#         yield i**2 if i % 2 == 0 else i**3
#
# l = [2,3,4,5,6,7]
# print(list(square_cube(l)))
#--------9
# def reverse_even_words(lst):
#     for i in lst:
#         if len(i) % 2 == 0:
#             yield i[::-1]
#
# l = ["hello","world","python","apple","google","walmart"]
# print(list(reverse_even_words(l)))
#
#---------10
# def group_words(s):
#     words = s.split()
#
#     def gen():
#         for word in words:
#             yield word[0], word
#
#     result = {}
#     for k, v in gen():
#         result.setdefault(k, []).append(v)
#
#     yield result  # generator returning dictionary


#s = "python is a programming language and programming is part of life"

# for i in s.split():
#     print(i)

