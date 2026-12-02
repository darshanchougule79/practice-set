#
#
# -------------->crate nodes------------->
#
# class node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
# class singly_linked_list:
#     def __init__(self):
#         self.head = None
#     def display(self):
#         if self.head == None:
#             print('singly linked list is empty')
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data ,'-------------->' ,end='')
#                 temp = temp.next
#         print('None')
# s=singly_linked_list()
# n1=node(1)
# s.head=n1
# n2=node(2)
# n1.next=n2
# s.display()
#
#
#--------------->add first element ----------<
# class node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
#         self.last = None
# n1=node(3)
# n2=node(4)
# n3=node(5)
# class linked_list:
#     def __init__(self):
#         self.head = None
#     #for adding first element
#     def add_first(self, data):
#             nb = node(data)
#             nb.next = self.head
#             self.head = nb
#     def display(self):
#         if self.head == None:
#             print('singly linked list is empty')
#
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data ,'-------------->' ,end='')
#                 temp = temp.next
#             print('None')
# s=linked_list()
# s.head = n1
# n1.next = n2
# n2.next = n3
# s.add_first(2)
# # s.add_first(1)
# s.display()
#
#
# ----------adding element in last------------>
# class node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
#         self.last = None
# n1=node(3)
# n2=node(4)
# n3=node(5)
# class linked_list:
#     def __init__(self):
#         self.head = None
#     #for adding first element
#     def add_first(self, data):
#             nb = node(data)
#             nb.next = self.head
#             self.head = nb
#     def display(self):
#         if self.head == None:
#             print('singly linked list is empty')
#
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data ,'-------------->' ,end='')
#                 temp = temp.next
#             print('None')
# s=linked_list()
# s.head = n1
# n1.next = n2
# n2.next = n3
# s.add_first(2)
# # s.add_first(1)
# s.display()
#
#-------------->insert element at last---------->
#
from enum import nonmember


# class node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None
# n1=node(2)
# n2=node(3)
# n3=node(4)
# n4=node(7)
# n1.next=n2
# n2.next=n3
# n3.next=n4
# class ssl:
#     def __init__(self,data):
#         self.head =None
#     def first(self,data):
#         nb=node(data)
#         nb.next=self.head
#         self.head=nb
#     def last(self,data):
#         ne=node(data)
#         temp=self.head
#         while temp.next:
#             temp=temp.next
#         temp.next=ne
#
#     def diplay(self):
#         if self.head == None:
#             print("no data")
#         else:
#             temp=self.head
#             while temp:
#                 print(temp.data ,'------> ',end='')
#                 temp=temp.next
#             print('None')
# s=ssl(2)
# s.head=n1
# s.first(100)
# s.last(100)
# s.diplay()
#
#----------->at specific position--------------->
# class node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None
# n1=node(1)
# n2=node(2)
# n3=node(3)
# n4=node(4)
# class ssl:
#     def __init__(self):
#         self.head=None
#     def first(self,data):
#         nb=node(data)
#         nb.next=self.head
#         self.head=nb
#     def last(self,data):
#         ne=node(data)
#         temp=self.head
#         while temp.next:
#             temp=temp.next
#         temp.next=ne
#     def sp(self,position,data):
#         np=node(data)
#         temp=self.head
#         for i in range(position-1):
#             temp=temp.next
#         np.next=temp.next
#         temp.next=np
#     def display(self):
#         if self.head==None:
#             print('none')
#         else:
#             temp=self.head
#             while temp:
#                 print(temp.value,'---->',end='')
#                 temp=temp.next
#             print('None')
# s=ssl()
# s.head=n1
# n1.next=n2
# n2.next=n3
# n3.next=n4
# s.first(0)
# s.last(0)
# s.sp(3,100)
# s.display()
#
# -------------> delete first,last,specific position----------->
# class node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None
# n1=node(1)
# n2=node(2)
# n3=node(3)
# n4=node(4)
# class ssl:
#     def __init__(self):
#         self.head = None
#     def delete_first(self):
#         self.head=self.head.next
#     def delete_last(self):
#         temp=self.head
#         while temp.next.next:
#             temp=temp.next
#         temp.next=None
#     def sp_delete(self,pos):
#         if pos==0:
#             self.head=self.head.next
#             return
#         temp=self.head
#         for i in range(pos-1):
#             temp=temp.next
#         temp.next=temp.next.next
#
#
#     def display(self):
#         if self.head==None:
#             print("Empty List")
#         else:
#             temp=self.head
#             while temp:
#                 print(temp.value,'->',end=" ")
#                 temp=temp.next
#
#             print('None')
#
# s=ssl()
# s.head=n1
# n1.next=n2
# n2.next=n3
# n3.next=n4
# # s.delete_first()
# # s.delete_last()
# s.sp_delete(2)    #----->0,1  and 2nd position is delete
# s.display()