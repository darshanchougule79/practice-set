# class node:
#     def __init__(self,data):
#         self.data = data
#         self.left = None
#         self.right = None
# root=node('A')
# root.left=node('B')
# root.right=node('C')
# root.left.left=node('D')
# root.left.right=node('E')
# root.right.left=node('F')
# root.right.right=node('G')
# root.left.left.left=node('M')
# root.left.left.right=node('L')
# root.left.right.left=node('N')
# root.left.right.right=node('O')
# root.right.left.left=node('H')
# root.right.left.right=node('I')
# root.right.right.right=node('J')
# root.right.right.left=node('K')
#
#
#
#
# def pre(root):
#     if root is None:
#         return
#     print(root.data,end='-->')
#     pre(root.left)
#     pre(root.right)
#
# pre(root)
# print()
#
#
# def post(root):
#     if root is None:
#         return
#     post(root.left)
#     print(root.data,end='-->')
#     post(root.right)
# post(root)
############--------------##########--------------###########--------#########-------#---#-#--
#
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
# root = Node('@')
# root.left = Node('#')
# root.right = Node('+')
# root.left.left = Node(11)
# root.left.left.left = Node(7)
# root.left.left.left.left = Node(100)
# root.left.left.left.right = Node(200)
# root.left.left.left.right.left = Node('$')
# root.left.left.left.right.right = Node('*')
# root.right.left = Node(5)
# root.right.right = Node(6)
# root.right.right.left = Node(15)
# root.right.right.right = Node(17)
# root.right.right.right.left = Node(20)
# root.right.right.right.right = Node(22)
# root.right.right.right.right.left = Node(50)
# root.right.right.right.right.right = Node(51)
# root.right.right.right.right.right.right = Node(200)
#
# # def pre(root):
# #     if root is None:
# #         return
# #     print(root.data,end='--')
# #     pre(root.left)
# #     pre(root.right)
# # pre(root)
# # print()
# # def post(root):
# #     if root is None:
# #         return
# #     post(root.left)
# #     post(root.right)
# #     print(root.data, end='->')
# # post(root)
# #
# # print()
# # def In(root):
# #     if root is None:
# #         return
# #     In(root.left)
# #     print(root.data, end='->')
# #     In(root.right)
# #
# # In(root)
# # print()
# # def total_node(root):
# #     if root is None:
# #         return 0
# #     return 1+total_node(root.left)+total_node(root.right)
# # print(total_node(root))
#
# #------------>even  and odd nodes ------->
#
# def even_odd(root):
#     if root is None:
#         return
#
#     else:
#          if isinstance(root.data,int):
#              if root.data%2==0:
#
#                 print(root.data,end=' ')
#                 print('this is a even number')
#
#              else:
#
#                 print(root.data,end=' ')
#                 print('this is odd number')
#     even_odd(root.left)
#     even_odd(root.right)
# even_odd(root)
# #
#
#
# #----------->leaf node ---->
#
# def leaf_search(root):
#     if root is None:
#         return
#     else:
#         if root.data is None:
#             print('empty tree')
#         else :
#
#             if root.left == None and root.right == None:
#                 print(root.data,end=' ')
#                 print('this is a leaf node')
#     leaf_search(root.left)
#     leaf_search(root.right)
# print('this is leaf nodes---->')
# print(leaf_search(root))

########---------------############------------###########------------################----------
#
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None
# root = Node(1)
# root.left = Node(2)
# root.right = Node(3)
# root.left.left = Node(4)
# root.left.right = Node(5)
# root.right.left = Node(6)
# root.right.right = Node(7)
# def preorder(root):
#     if root is None:
#         return
#     print(root.data, end=" ")
#     preorder(root.left)
#     preorder(root.right)
# preorder(root)
# print()
# def postorder(root):
#     if root is None:
#         return
#     postorder(root.left)
#     postorder(root.right)
#     print(root.data, end=" ")
# postorder(root)
# print()
# def inorder(root):
#     if root is None:
#         return
#     inorder(root.left)
#     print(root.data, end=" ")
#     inorder(root.right)
# inorder(root)
# print()
# #----->sum
# def sum_nodes(root):
#     if root is None:
#         return 0
#     return root.data +sum_nodes(root.left) + sum_nodes(root.right)
# print('sum of total nodes--> ',sum_nodes(root))
# #
# def only_even(root):
#     if root is None:
#         return
#     if root.data % 2 == 0:
#         print(root.data, end=" ")
#     only_even(root.left)
#     only_even(root.right)
# only_even(root)
# print()
# #
# def only_odd(root):
#     if root is None:
#         return 0
#     if root.data % 2 == 1:
#         print(root.data, end=" ")
#     only_odd(root.left)
#     only_odd(root.right)
# only_odd(root)
# print()
# #
# def only_even_count(root):
#     if root is None:
#         return 0
#     count = 0
#     if root.data % 2 == 0:
#         count +=1
#     return count+only_even_count(root.left) +only_even_count(root.right)
# print('even count--> ',only_even_count(root))
# print()
# #
# def only_odd_count(root):
#     if root is None:
#         return 0
#     count = 0
#     if root.data % 2 == 1:
#         count +=1
#     return count+only_odd_count(root.left) + only_odd_count(root.right)
# print('count odd ---> ',only_odd_count(root))
# #
# def only_left_side_even(root):
#     if root is None:
#         return 0
#     if root.data % 2 == 0:
#         print(root.data,end=' ')
#     only_left_side_even(root.left)
# only_left_side_even(root)
# print()
# #
# def only_left_side_odd(root):
#     if root is None:
#         return
#     if root.data % 2 == 1:
#         print(root.data,end=' ')
#     only_left_side_odd(root.left)
#     only_left_side_odd(root.right)
# only_left_side_odd(root.left)
# print()
# #
# def only_right_side_even(root):
#     if root is None:
#         return 0
#     if root.data % 2 == 0:
#         print(root.data,end=' ')
#     only_right_side_even(root.left)
#     only_right_side_even(root.right)
# only_right_side_even(root.right)
# print()
#
# #
# def only_right_side_odd(root):
#     if root is None:
#         return 0
#     if root.data % 2 == 1:
#         print(root.data,end=' ')
#     only_right_side_odd(root.right)
#     only_right_side_odd(root.left)
# only_right_side_odd(root.right)
# print()
# #
# def total_leaf_count(root):
#     if root is None:
#         return 0
#     count = 0
#     if root.left is None and root.right is None:
#         count = 1
#     return count+total_leaf_count(root.left) + total_leaf_count(root.right)
# print('leaf count--> ',total_leaf_count(root))
# print()
# def total_Nonleaf_count(root):
#     if root is None:
#         return 0
#     count = 0
#     if root.left != None and root.right != None:
#         count += 1
#     return count+total_Nonleaf_count(root.left) + total_Nonleaf_count(root.right)
# print('Nonleaf count--> ',total_Nonleaf_count(root))
# print()
# def sum_even_nodes(root):
#     if root is None:
#         return 0
#     sum=0
#     if root.data % 2 == 0:
#         sum += root.data
#     return sum+sum_even_nodes(root.left)+sum_even_nodes(root.right)
# print('sum of even nodes--> ',sum_even_nodes(root))
# print()
# def sum_odd_nodes(root):
#     if root is None:
#         return 0
#     sum=0
#     if root.data%2==1:
#        sum += root.data
#     return sum+sum_odd_nodes(root.left)+sum_odd_nodes(root.right)
# print('sum of odd nodes--> ',sum_odd_nodes(root))







