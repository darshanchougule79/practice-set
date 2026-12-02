#
#doublely linked list
#-------->add element in first last and specific position------->
#
# class node:
#     def __init__(self, data):
#         self.previus=None
#         self.data = data
#         self.next = None
# n1 = node(1)
# n2 = node(2)
# n3 = node(3)
# n4 = node(4)
# n5 = node(5)
#
# class doublelylinkedlist:
#     def __init__(self):
#         self.head = None
#     def first(self,data):
#         nb=node(data)
#         nb.next=self.head
#         self.head.previus=nb
#         self.head=nb
#     def last(self,data):
#         ne=node(data)
#         temp=self.head
#         while temp.next:
#             temp=temp.next
#         temp.next=ne
#         ne.previus=temp
#     def sp(self,data,pos):
#         ns=node(data)
#         temp=self.head
#         for i in range(pos-1):
#             temp=temp.next
#         ns.next=temp.next
#         temp.next=ns
#         ns.previus=temp
#     def display(self):
#         if self.head == None:
#             print("List is empty")
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data,'<---> ',end=' ')
#                 temp = temp.next
#             print('None')
# d=doublelylinkedlist()
# # d.head=n1
# # n1.next = n2
# # n2.previus=n1
# # n2.next = n3
# # n3.previus=n2
# # n3.next = n4
# # n4.previus=n3
# # n4.next = n5
# # n5.previus=n4
# # d.display()
# d.head=n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n2.previus=n1
# n3.previus=n2
# n4.previus=n3
# n5.previus=n4
# d.first(10000)
# d.last(10000)
# d.sp(10000,3)
# d.display()
#
# class node:
#     def __init__(self, data):
#         self.previus=None
#         self.data = data
#         self.next = None
# n1 = node(1)
# n2 = node(2)
# n3 = node(3)
# n4 = node(4)
# n5 = node(5)
#
# class doublelylinkedlist:
#     def __init__(self):
#         self.head = None
#     def first(self,data):
#         nb=node(data)
#         nb.next=self.head
#         self.head.previus=nb
#         self.head=nb
#     def last(self,data):
#         ne=node(data)
#         temp=self.head
#         while temp.next is not None:
#             temp=temp.next
#         temp.next=ne
#         ne.previus=temp
#     def sp(self,data,pos):
#         ns=node(data)
#         temp=self.head
#         for i in range(pos-1):
#             if temp is None:
#                 print("invalid position")
#                 return
#             temp=temp.next
#         if temp is None:
#             print("invalid position")
#             return
#         next_node=temp.next
#         ns.next=next_node
#         ns.previus=temp
#         temp.next = ns
#         if next_node is not None:
#             next_node.previus=ns
#     def display(self):
#         if self.head == None:
#             print("List is empty")
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data,'<---> ',end=' ')
#                 temp = temp.next
#             print('None')
# d=doublelylinkedlist()
# # d.head=n1
# # n1.next = n2
# # n2.previus=n1
# # n2.next = n3
# # n3.previus=n2
# # n3.next = n4
# # n4.previus=n3
# # n4.next = n5
# # n5.previus=n4
# # d.display()
# d.head=n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n2.previus=n1
# n3.previus=n2
# n4.previus=n3
# n5.previus=n4
# d.first(10000)
# d.last(10000)
# d.sp(2000,12)
# d.display()
#--------------------->delete first,lastand specific----------->
# class node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# n1 = node(1)
# n2 = node(2)
# n3 = node(3)
# n4 = node(4)
# n5 = node(5)
#
# class doublelylinkedlist:
#     def __init__(self):
#         self.head = None
#     def first(self,data):
#         nb=node(data)
#         nb.next=self.head
#         self.head.prev=nb
#         self.head=nb
#     def last(self,data):
#         ne=node(data)
#         temp=self.head
#         while temp.next is not None:
#             temp=temp.next
#         temp.next=ne
#         ne.prev=temp
#     def sp(self,data,pos):
#         ns=node(data)
#         temp=self.head
#         for i in range(pos-1):
#             if temp is None:
#                 print("invalid position")
#                 return
#             temp=temp.next
#         if temp is None:
#             print("invalid position")
#             return
#         next_node=temp.next
#         ns.next=next_node
#         ns.prev=temp
#         temp.next = ns
#         if next_node is not None:
#             next_node.prev=ns
#     def delete_first(self):
#         self.head=self.head.next
#         self.head.prev=None
#     def delete_last(self):
#         temp=self.head
#         while temp.next.next:
#             temp=temp.next
#         temp.next.prev=None
#         temp.next=None
#     def delete_sp(self,pos):
#         if pos==0:
#             self.delete_first()
#             return
#         temp=self.head
#
#         for i in range(pos-1):
#             if temp.next is None:
#                 print("invalid position")
#                 return
#             temp=temp.next
#         if temp and temp.next and temp.next.next is None:
#             print('invalid position')
#             return
#
#         temp.next=temp.next.next
#         temp.next.prev = temp
#
#     def display(self):
#         if self.head == None:
#             print("List is empty")
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data,'<---> ',end=' ')
#                 temp = temp.next
#             print('None')
# d=doublelylinkedlist()
# # d.head=n1
# # n1.next = n2
# # n2.previus=n1
# # n2.next = n3
# # n3.previus=n2
# # n3.next = n4
# # n4.previus=n3
# # n4.next = n5
# # n5.previus=n4
# # d.display()
# d.head=n1
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n5
# n2.prev=n1
# n3.prev=n2
# n4.prev=n3
# n5.prev=n4
# # d.first(10000)
# # d.last(10000)
# # d.sp(2000,1)
# # d.delete_last()
# d.delete_sp(3)
# d.display()
#
#
# class node:
#     def __init__(self, data):
#         self.prev = None
#         self.data = data
#         self.next = None
#
#
# n1 = node("Google")
# n2 = node("YouTube")
# n3 = node("Gmail")
# n1.next = n2
# n2.next = n3
# n3.prev = n2
# n2.prev = n1
#
#
# class ssl:
#     def __init__(self):
#         self.head = None
#
#     def addfirsr(self, data):
#         nb = node(data)
#         temp = self.head
#         if self.head == None:
#             print('empty')
#             return
#         nb.next = self.head
#         self.head = nb
#
#     def last(self, data):
#         ne = node(data)
#         if self.head == None:
#             print('empty')
#             return
#         ne = node(data)
#         temp = self.head
#         while temp.next:
#             temp = temp.next
#         temp.next = ne
#         ne.prev = temp
#
#     def display(self):
#         # temp = self.head
#         if self.head == None:
#             print('it si empty')
#             return
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data, '<--->', end=' ')
#                 temp = temp.next
#             print('None')
#
#
# s = ssl()
# s.head = n1
# s.last('Instagram')
#
# s.display()
#
#
class node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None


n1 = node("Google")
n2 = node("YouTube")
n3 = node("Gmail")
n1.next = n2
n2.next = n3
n3.prev = n2
n2.prev = n1


class ssl:
    def __init__(self):
        self.head = None

    def addfirsr(self, data):
        nb = node(data)
        temp = self.head
        if self.head == None:
            print('empty')
            return
        nb.next = self.head
        self.head = nb

    def last(self, data):
        ne = node(data)
        if self.head == None:
            print('empty')
            return
        ne = node(data)
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = ne
        ne.prev = temp.next

    def delsp(self, pos):
        if pos == 0:
            self.head = self.head.next
            self.head = None
        temp = self.head
        for i in range(pos - 1):
            temp.next = temp.next.next
            temp.next.prev = temp

    def display(self):
        if self.head == None:
            print('it si empty')
            return
        else:
            temp = self.head
            while temp:
                print(temp.data, '--->', end='')
                temp = temp.next
            print('None')


s = ssl()
s.head = n1
s.last('Instagram')
s.last('Youtube')
s.delsp(3)
s.display()


