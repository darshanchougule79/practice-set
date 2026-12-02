# # x=[70,35,11,7,45,90,100,1,85,23,11]
# # class node:
# #     def __init__(self,data):
# #         self.data = data
# #         self.left = None
# #         self.right = None
# # def insert_data(root,data):
# #     if root is None:
# #         return node(data)
# #     if data < root.data:
# #         root.left = insert_data(root.left,data)
# #     else:
# #         root.right = insert_data(root.right,data)
# #     return root
# # root=None
# # for i in x:
# #     root = insert_data(root,i)
# # def Inorder(root):
# #     if root is  None:
# #         return
# #     Inorder(root.left)
# #     print(root.data,end=" ")
# #     Inorder(root.right)
# # Inorder(root)
# #
# #
# #
# #
# #
# # d=[66,90,23,11,0.5,45,10,900,1,1.5]
# # class Node:
# #     def __init__(self,data):
# #         self.data=data
# #         self.left=None
# #         self.right=None
# # def Insert(root,data):
# #     if root is None:
# #         return Node(data)
# #     if data<root.data:
# #         root.left=Insert(root.left,data)
# #     else:
# #         root.right=Insert(root.right,data)
# #     return root
# # root=None
# # for i in d:
# #     root=Insert(root,i)
# # def Inorder(root):
# #     if root is  None:
# #         return
# #     Inorder(root.left)
# #     print(root.data,end=" ")
# #     Inorder(root.right)
# # Inorder(root)
# # print()
# # def samllest(root):          #finding samllerr number
# #     if root is None:
# #         return
# #     while root.left is not None:
# #         root = root.left
# #     return root.data
# # print('small element is ',samllest(root))
# # def Bigger(root):          #finding biggerr number
# #     if root is None:
# #         return
# #     while root.right is not None:
# #         root = root.right
# #     return root.data
# # print('big number in this is--> ',Bigger(root))
# # print()
# # #
# # def search(root,data):           #searching element
# #     if root is None:
# #         return False
# #     if root.data == data:
# #         return True
# #     if data < root.data:
# #         return search(root.left,data)
# #     else:
# #         return search(root.right,data)
# #
# # print('searching element is --> ',search(root,900))
# #
# from circularlinkedlist import node
#
# #
# #
# # d=[66,90,23,11,0.5,45,10,900,1,1.5]
# # class Node:
# #     def __init__(self,data):
# #         self.data=data
# #         self.left=None
# #         self.right=None
# # def Insert(root,data):
# #     if root is None:
# #         return Node(data)
# #     if data<root.data:
# #         root.left=Insert(root.left,data)
# #     else:
# #         root.right=Insert(root.right,data)
# #     return root
# # root=None
# # for i in d:
# #     root=Insert(root,i)
# # def Inorder(root):
# #     if root is  None:
# #         return
# #     Inorder(root.left)
# #     print(root.data,end=" ")
# #     Inorder(root.right)
# # Inorder(root)
# # print()
# # def total_leaf(root):
# #     if root is None:
# #         return 0
# #     cnt=0
# #     if root.left is None and root.right is None:
# #         cnt+=1
# #     return cnt+total_leaf(root.left)+total_leaf(root.right)
# # print('total leaf node is ----> ',total_leaf(root))
# # print()
# # def Non_leaf(root):
# #     if root is None:
# #         return 0
# #     cnt=0
# #     if root.left is not None or root.right is not None:
# #         cnt+=1
# #     return cnt+Non_leaf(root.left)+Non_leaf(root.right)
# # print('non leaf nodes -->',Non_leaf(root))
# # #
# # def total_node(root):
# #     if root is None:
# #         return 0
# #     return 1+total_node(root.left)+total_node(root.right)
# # print('total nodes -->',total_node(root))
# #
# #
# #
# #---------->level of order and higth
# # from collections import deque
# # class Node:
# #     def __init__(self,data):
# #         self.data=data
# #         self.left=None
# #         self.right=None
# #
# # root=Node(1)
# # root.left=Node(2)
# # root.right=Node(3)
# # root.left.left=Node(4)
# # root.left.right=Node(5)
# # root.right.left=Node(6)
# # root.right.right=Node(7)
# #
# # def level_of_order(root):
# #     if root is None:
# #         return
# #
# #     queue=deque()  #deque([])
# #     queue.append(root)  ##deque([2,3])
# #     while queue:
# #         #y=[2,3].popleft()
# #         y=queue.popleft()
# #         print(y.data,end=' ')
# #         if y.left is not None:
# #             queue.append(y.left)
# #         if y.right is not None:
# #             queue.append(y.right)
# # level_of_order(root)
# #
# # print()
# #
# # def Total_node(root):
# #     if root is None:
# #         return 0
# #     return 1+Total_node(root.left)+Total_node(root.right)
# # print("total Number of Node",Total_node(root))
# #
# # print()
# #
# # def Total_edges(root):
# #     node=Total_node(root)  #7
# #     return node-1
# # print("Total_edges is ----->",Total_edges(root))
# #
# # print()
# #
# # def height(root):
# #     if root is None:
# #         return -1
# #     left=height(root.left)
# #     right=height(root.right)
# #     if left > right:
# #         return left+1
# #     else:
# #         return right+1
# # print("Height is ----->",height(root))
# # print()
#
#
#                 #--------------->depth---------------->
# # class Node:
# #     def __init__(self, data):
# #         self.data = data
# #         self.left = None
# #         self.right = None
# # root = Node(100)
# # root.left = Node(200)
# # root.right = Node(300)
# # root.left.left = Node(400)
# # root.left.right = Node(500)
# # root.right.left = Node(800)
# # root.right.right = Node(900)
# # root.left.left.left = Node(600)
# # root.left.left.right = Node(700)
# #
# # def depth(root,value):
# #     if root is None:
# #         return -1
# #     if root.data == value:
# #         return 0
# #     left_depth = depth(root.left,value)
# #     if left_depth != -1:
# #         return left_depth + 1
# #     right_depth = depth(root.right,value)
# #     if right_depth != -1:
# #         return right_depth + 1
# #     return -1
# #           #-------------->height
# # def hight(root):
# #     if root is None:
# #         return -1
# #     left_side = hight(root.left)
# #     right_side = hight(root.right)
# #     if left_side > right_side:
# #         return left_side+1
# #     else:
# #         return right_side+1
# # print('height of tree  --> ',hight(root))
# #
# # print('total depth is ---> ',depth(root,600))
# #
# #
#
# #
# #
# #
# #
#
# # 1. Student Marks Management
# #
# # A college wants to store student marks in a BST.
# # The marks are:
# # 75, 50, 90, 40, 60, 80, 95
# #
# # Tasks:
# # Create the BST.
# # Display the tree using in order traversal.
# # Find the lowest mark.
# # Find the highest mark.
#
# # x=[75, 50, 90, 40, 60, 80, 95]
#
# # class Node:
# #     def __init__(self, data):
# #         self.data = data
# #         self.left = None
# #         self.right = None
# # def insert(root, data):
# #     if root is None:
# #         return Node(data)
# #     if data < root.data:
# #         root.left = insert(root.left, data)
# #     else:
# #         root.right = insert(root.right, data)
# #     return root
# # root = None
# # for i in x:
# #     root = insert(root, i)
# # def traverse(root):
# #     if root is None:
# #         return
# #     traverse(root.left)
# #     print(root.data,end=' ')
# #     traverse(root.right)
# # traverse(root)
# # print()
# # def smallest(root):
# #     if root is None:
# #         return
# #     while root.left is not None:
# #         root = root.left
# #     return root.data
# # print('smallest node is--> ',smallest(root))
# # def biggest(root):
# #     if root is None:
# #         return
# #     while root.right is not None:
# #         root = root.right
# #     return root.data
# # print('biggest node is--> ',biggest(root))
# #
# #
# #
#
# # 2.Employee Salary System
# # A company stores employee salaries:
# # 50000, 30000, 70000, 20000, 40000, 60000, 80000
# #
# # Tasks:
# # Create the BST.
# # Search for salary 60000.
# # Search for salary 90000.
# # Display salaries in ascending order.
#
# # x=[50000, 30000, 70000, 20000, 40000, 60000, 80000]
# # class Node:
# #     def __init__(self,value):
# #         self.value=value
# #         self.left=None
# #         self.right=None
# #
# # def insert(root,value):
# #     if root is None:
# #          return Node(value)
# #     if value < root.value:
# #         root.left=insert(root.left,value)
# #     else:
# #         root.right=insert(root.right,value)
# #     return root
# # root=None
# # for i in x:
# #     root=insert(root,i)
# # def traverse(root):
# #     if root is None:
# #         return
# #     traverse(root.left)
# #     print(root.value,end=" ")
# #     traverse(root.right)
# # traverse(root)
# # print()
# # def search(root,value):
# #     if root ==None:
# #         return False
# #     if root.value==value:
# #         return True
# #     if value<root.value:
# #         return search(root.left,value)
# #     else:
# #         return search(root.right,value)
# # print(search(root,60000))
from collections import deque

#3.Employee ID Search
# A company stores employee IDs:
# 50, 30, 70, 20, 40, 60, 80
# An HR employee enters an ID.
# If the ID exists: "Employee Found"
#
# Otherwise: "Employee Not Found"
#
# Tasks: Write a BST search function.
# x=[50, 30, 70, 20, 40, 60, 80]
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
# def insert(root, data):
#     if root is None:
#         return Node(data)
#     if data < root.data:
#         root.left = insert(root.left, data)
#     else:
#         root.right = insert(root.right, data)
#     return root
# root = None
# for i in x:
#     root = insert(root, i)
# def traverse(root):
#     if root is None:
#         return
#     traverse(root.left)
#     print(root.data, end="-->")
#     traverse(root.right)
# traverse(root)
# print()
# def search(root, data):
#     if root is None:
#         return 'not found'
#     if root.data == data:
#         return 'employee found'
#     if data < root.data:
#         return search(root.left, data)
#     else:
#         return search(root.right, data)
# print(search(root, 5))

#-------------->how to delete a node in BST-------------#########------->
# x=[50,35,75,25,45,60,65,80]
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
# def insert(root,data):
#     if root is None:
#         return Node(data)
#     if data<root.data:
#         root.left = insert(root.left,data)
#     else:
#         root.right = insert(root.right,data)
#     return root
# root=None
# for i in x:
#     root=insert(root,i)
# def traverse(root):
#     if root is None:
#         return
#     traverse(root.left)
#     print(root.data, end="-->")
#     traverse(root.right)
# traverse(root)
# def delete(root,data):
#     if root is None:
#         return root
#
#     if data<root.data:
#         root.left = delete(root.left,data)
#     elif data>root.data:
#         root.right = delete(root.right,data)
#     else:
#         #it for zero node condition
#         if root.left is None and root.right is None:
#             return None
#         #only for right side delete node
#         elif root.left is None:
#             return root.right
#         #only for left side delete node
#         elif root.right is None:
#             return root.left
#         else:
#             successor = root.right #root.data=75-->root.right=80
#
#             while successor.left is not None: #false beacause 80.left is none
#                 successor = successor.left
#
#             root.data = successor.data  #75-->80
#             #root=80 and root.right=80 so delete old 80
#             root.right = delete(root.right, successor.data)
#     return root
# print(delete(root,75))
# print('after delete')
# traverse(root)
# s='string'
# rev=''
# for i in s:
#     rev=i+rev
# print(rev)
a={'a': ['b', 'c'], 'b': ['d', 'e'], 'c': ['f'], 'd': [], 'e': [], 'f': []}
s=set()
queue=deque()
while queue:
        size=len(queue)
        new=queue.popleft()

        print(new,end=' ')
        for vertex in a[new]: #---->self.graph---->
                if vertex not in s:
                    s.add(vertex)
                    queue.append(vertex)
print(s)









