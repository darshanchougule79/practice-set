# class node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# class stack:
#     def __init__(self):
#         self.top=None
# #push -->add element at top
#
#     def push(self,data):
#         nb = node(data)
#         nb.next=self.top
#         self.top=nb
# # print top element after modification
#
#     def peek(self):
#         if self.top is None:
#             print("Stack is empty")
#             return
#         else:
#             print(f'this is top element ----> {self.top.data}')
# #------>delete element top
#     def pop(self):
#         if self.top is None:
#             print("Stack is empty")
#             return
#         else:
#             temp=self.top
#
#             print(f'this is last element which will be delete -->{temp.data}')
#             self.top = self.top.next
# #---------->show len of stack
#
#     def size(self):
#         if self.top is None:
#             print("Stack is empty")
#             return
#         temp=self.top
#         cnt=0
#         while temp:
#             cnt+=1
#             temp=temp.next
#         print(f'size of stack--->{cnt}')
#     def display(self):
#         if self.top is None:
#             print("Stack is empty")
#             return
#         else:
#             temp=self.top
#             while temp:
#                 print(temp.data,end=' ')
#                 temp=temp.next
# s=stack()
# s.push(10)
# s.push(20)
# s.push(30)
# s.push(40)
# s.push(50)
# s.pop()
# s.peek()
# s.size()
# s.display()
#
#
