# def game():
#     score = 0
#     def play(points):
#         nonlocal score
#         score += points
#         return score
#     return play
# g=game()
# print(g(10))  # 10
# print(g(5))  # 15
# def add(a,b):
#      return a+b
# print(add(1,2))
# d={'a':10,'b':20,'c':30}
# print(d.keys())
# def ascii(s):
#     return {i:ord(i) for i in s}
# print(ascii('hello'))
# print(ascii('world'))
# def foo(a,b):
#     if b==1:
#         return a[1::2]
#     else:
#         return a[0::2]
# print(foo('TRACXN',1))
# print(foo('TRACXN',0))
# def foo(*args):
#     if len(args) >=5:
#         print(args)
#     else:
#         print('not it works!')
# foo(1,2,3,4,)
# def add(n):
#     if n==0:
#         return
#     print(n)
#     add(n-1)
# add(5)
# def check(*args):
#     if isinstance(args,(list,tuple,set)):
#         return args[::-1]
#     else:
#         return type(args)
# print(check([1,2,3],[1]))
