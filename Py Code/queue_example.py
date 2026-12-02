# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# class Queue:
#     def __init__(self):
#         self.front = None
#         self.rear = None
#     def enqueue(self, data):
#         nb = Node(data)
#         if self.front is None:
#             self.front = nb
#             self.rear = nb
#         else:
#             self.rear.next = nb
#             self.rear = nb
#     def dequeue(self):
#         if self.front is None:
#             print("Queue is empty")
#             return
#         data = self.front.next
#         self.front = self.front.next
#         if self.front is None:
#             self.rear = None
#         return data
#     def peek(self):
#         if self.front is None:
#             print("Queue is empty")
#             return
#         temp = self.front
#         print('first element is - ',self.front.data)
#     def size(self):
#         temp = self.front
#         cnt=0
#         while temp:
#             cnt += 1
#             temp = temp.next
#         print('total count ---> ',cnt)
#     def display(self):
#         if self.front is None:
#             print("Queue is empty")
#             return
#         temp = self.front
#         while temp:
#             print(temp.data,'------>',end=' ')
#             temp = temp.next
#         print(None)
# a=Queue()
# a.enqueue(1)
# a.enqueue(2)
# a.enqueue(3)
# a.enqueue(4)
# a.enqueue(5)
# print()
# print('###before removing front -->')
# a.display()
# a.dequeue()
#
# print()
# a.peek()
# print()
# a.size()
# print()
# print('after removing last front=20 and rear=5 ---->')
# a.display()
#
