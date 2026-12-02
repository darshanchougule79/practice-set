# nodes=['A','B','C','D']
# conn=[[0,1,1,0],[1,0,1,0],[1,1,0,1],[0,0,1,0]]
# print(nodes)
# print()
# for i in range(len(nodes)):
#     print(nodes[i],conn[i])
# graph={}
# for i in nodes:
#     for j in conn:
#         graph[i]=j
# print(graph)
#-------------------->directed -----------------?
# class graph:
#     def __init__(self):
#         self.graph = {}
#
#     def add_vertex(self, values):
#            self.graph[values] = []
#     def add_edge(self, key, values):
#         self.graph[key].append(values)  only this for directed
#         self.graph[values].append(key) #this both for undirected
#     def display(self):
#         for i in self.graph:
#             print(i,'-->', self.graph[i])
# g=graph()
# g.add_vertex('a')
# g.add_vertex('b')
# g.add_vertex('c')
# g.add_vertex('d')
# g.add_vertex('e')
# g.add_vertex('f')
#
# g.add_edge('a', 'c')
# g.add_edge('c', 'b')
# g.add_edge('c', 'd')
# g.add_edge('c', 'f')
# g.add_edge('d', 'e')
# g.add_edge('e', 'f')
# g.display()
#
#----------------->cyclyic+undirected----------------->
# class Graph:
#     def __init__(self):
#         self.graph = {}
#     def add_vertex(self, vertex):
#         self.graph[vertex] = []
#     def add_edge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#         self.graph[vertex2].append(vertex1)
#     def display(self):
#         for vertex in self.graph:
#             print(vertex,'---->',self.graph[vertex])
# g=Graph()
# g.add_vertex('a')
# g.add_vertex('b')
# g.add_vertex('c')
# g.add_vertex('d')
# g.add_edge('a', 'b')
# g.add_edge('b', 'c')
# g.add_edge('c', 'd')
# g.add_edge('d', 'a')
# g.display()
# print(g.graph)
#
#--------------->weighted + undirected----------->
# class Graph:
#     def __init__(self):
#         self.graph = {}
#     def add_vertex(self, vertex):
#         self.graph[vertex] = []
#     def add_edge(self, vertex1, vertex2,valuse):
#         self.graph[vertex1].append((vertex2,valuse))
#         self.graph[vertex2].append((vertex1,valuse))
#     def display(self):
#         for vertex in self.graph:
#             print(vertex,'-->',self.graph[vertex])
# a=Graph()
# a.add_vertex('a')
# a.add_vertex('b')
# a.add_vertex('c')
# a.add_vertex('d')
# a.add_edge('a', 'b',10)
# a.add_edge('b', 'c',20)
# a.add_edge('c', 'd',30)
# a.display()
#
# directed ---->
# class Graph:
#     def __init__(self):
#         self.graph={}
#     def addvertex(self,vertex):
#         self.graph[vertex]=[]
#     def addedge(self,vertex1,vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex,'->',self.graph[vertex])
# a=Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a','b')
# a.addedge('b','c')
# a.addedge('c','d')
# a.display()
# #--->2
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a', 'b')
# a.addedge('a', 'c')
# a.addedge('a', 'd')
# a.display()
# #
# #-------->3
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a', 'b')
# a.addedge('b', 'c')
# a.addedge('b', 'd')
# a.display()
# #
# #---------->4
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addvertex('e')
# a.addedge('a', 'c')
# a.addedge('b', 'c')
# a.addedge('c', 'e')
# a.addedge('c', 'd')
# a.display()
# #
# #---------->5
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a', 'b')
# a.addedge('b', 'c')
# a.addedge('c', 'a')
# a.display()
# #
# #---------->6
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a', 'b')
# a.addedge('b', 'c')
# a.addedge('c', 'd')
# a.addedge('d', 'a')
# a.display()
#
#####-------------->undircted ----------->1
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#         self.graph[vertex2].append(vertex1)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addvertex('e')
# a.addedge('a', 'b')
# a.addedge('a', 'c')
# a.addedge('c', 'd')
# a.addedge('d', 'e')
# a.display()
#
##----->2
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#         self.graph[vertex2].append(vertex1)
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('x')
# a.addvertex('y')
# a.addvertex('z')
# a.addvertex('z1')
# a.addedge('x', 'y')
# a.addedge('y', 'z1')
# a.addedge('z1', 'z')
# a.addedge('z', 'x')
# a.display()
# #
# ###------------>weighted +directed 1
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2,values):
#         self.graph[vertex1].append((vertex2, values))
#
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addedge('a', 'b',10)
# a.addedge('b', 'c',20)
# a.addedge('c', 'd',30)
# a.display()
# #
# ###-------------->2
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2, values):
#         self.graph[vertex1].append((vertex2, values))
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
#
# a.addedge('a', 'b',10)
# a.addedge('a', 'c',5)
# a.addedge('b', 'c',20)
# a.display()
# #
# ##------------>weight+undirected
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2,values):
#         self.graph[vertex1].append((vertex2,values))
#         self.graph[vertex2].append((vertex1,values))
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addedge('a', 'b',10)
# a.addedge('b', 'c',20)
# a.addedge('a', 'c',15)
# a.display()
# #
# ###--->2
# class Graph:
#     def __init__(self):
#         self.graph = {}
#
#     def addvertex(self, vertex):
#         self.graph[vertex] = []
#
#     def addedge(self, vertex1, vertex2,values):
#         self.graph[vertex1].append((vertex2,values))
#         self.graph[vertex2].append((vertex1,values))
#
#     def display(self):
#         for vertex in self.graph:
#             print(vertex, '->', self.graph[vertex])
#
#
# a = Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addvertex('e')
# a.addedge('a', 'b',5)
# a.addedge('b', 'd',15)
# a.addedge('d', 'c',20)
# a.addedge('c', 'a',10)
# a.display()
####
#
# class Graph:
#     def __init__(self):
#         self.graph={}
#     def addvertex(self,vertex):
#         self.graph[vertex]=[]
#     def addedge(self,vertex1,vertex2,values):
#         self.graph[vertex1].append((vertex2,values))
#         self.graph[vertex2].append((vertex1,values))
#     def dispaly(self):
#         for i in self.graph:
#             print(i,'-->',self.graph[i])
# a=Graph()
# a.addvertex('a')
# a.addvertex('b')
# a.addvertex('c')
# a.addvertex('d')
# a.addedge('a','b',10)
# a.addedge('b','c',20)
# a.addedge('c','d',30)
# a.addedge('d','a',40)
# a.dispaly()




#
##---------------------->breath first search (BFS)----------------->
# from collections import deque
#
#
# class Graph:
#     def __init__(self):
#         self.graph = {}
#     def add_vertex(self, vertex):
#         self.graph[vertex] = []
#     def add_edge(self, vertex1, vertex2):
#         self.graph[vertex1].append(vertex2)
#     def display(self):
#         for vertex in self.graph:
#             print(vertex,'->',self.graph[vertex])
#     def bsf(self,start):
#         s=set()
#         queue=deque()
#         queue.append(start)
#         lvl=0
#         cnt=0
#         while queue:
#             size=len(queue)
#             for i in range (size):
#                 print('level-->',lvl,end=' ')
#                 new=queue.popleft()
#                 cnt=cnt+1
#                 print(new,end=' ')
#                 for vertex in self.graph[new]: #---->self.graph---->
#                     if vertex not in s:
#                         s.add(vertex)
#                         queue.append(vertex)
#             print()
#             lvl+=1
#         print('total nodes--> ',cnt)
#
#
# a=Graph()
# a.add_vertex('a')
# a.add_vertex('b')
# a.add_vertex('c')
# a.add_vertex('d')
# a.add_vertex('e')
# a.add_vertex('f')
# a.add_edge('a', 'b')
# a.add_edge('a', 'c')
# a.add_edge('b', 'd')
# a.add_edge('b', 'e')
# a.add_edge('c', 'f')
# a.display()
# a.bsf('a')
# print(a.graph)
#
##
# from collections import deque
# class Graph:
#     def __init__(self):
#         self.graph={}
#     def addvertex(self,vertex):
#         self.graph[vertex]=[]
#     def addedge(self,vertex1,vertex2):
#         self.graph[vertex1].append(vertex2)
#     def level_and_nodes(self,start,target):
#         queue=deque(start)
#
#         lvl=0
#         while queue:
#             if lvl ==target:
#                 print(list(queue))
#                 return len(queue)
#             for i in range(len(queue)):
#                 node=queue.popleft()
#                 for i in self.graph[node]:
#                     queue.append(i)
#             lvl+=1
#         return 'level not found'
# g=Graph()
# g.addvertex('a')
# g.addvertex('b')
# g.addvertex('c')
# g.addvertex('d')
# g.addvertex('e')
# g.addvertex('f')
# g.addvertex('g')
# g.addvertex('h')
# g.addedge('a','b')
# g.addedge('a','c')
# g.addedge('b','d')
# g.addedge('b','e')
# g.addedge('c','f')
# g.addedge('c','g')
# g.addedge('d','h')
# print(g.level_and_nodes('a',0))
# print()
# print(g.level_and_nodes('a',1))
# print()
# print(g.level_and_nodes('a',2))
# print()
# print(g.level_and_nodes('a',3))
#
##
# from collections import deque
# class Graph:
#     def __init__(self):
#         self.graph={}
#     def addvertex(self,vertex):
#         self.graph[vertex]=[]
#     def addedge(self,vertex1,vertex2):
#         self.graph[vertex1].append(vertex2)
#     def level_and_nodes(self,start,target):
#         queue=deque(start)
#
#         lvl=0
#         while queue:
#             for i in range(len(queue)):
#                 node=queue.popleft()
#                 if node==target:
#                     return lvl
#                 for i in self.graph[node]:
#                     queue.append(i)
#             lvl+=1
#         return 'level not found'
# g=Graph()
# g.addvertex('a')
# g.addvertex('b')
# g.addvertex('c')
# g.addvertex('d')
# g.addvertex('e')
# g.addvertex('f')
# g.addvertex('g')
# g.addvertex('h')
# g.addedge('a','b')
# g.addedge('a','c')
# g.addedge('b','d')
# g.addedge('b','e')
# g.addedge('c','f')
# g.addedge('c','g')
# g.addedge('d','h')
# print(g.level_and_nodes('a','d'))
#
####------------------------>deapth first search------------------>
# class graph:
#     def __init__(self):
#         self.graph={}
#     def addverex(self,verex):
#         self.graph[verex]=[]
#     def addedges(self,n1,n2):
#         self.graph[n1].append(n2)
#     def dsf(self,start):
#         stack=[start]
#         seen=set()
#         cnt=0
#         while stack:
#             node=stack.pop()
#             if node  in seen:
#                 continue
#             seen.add(node)
#             print(node,end=" ")
#             cnt+=1
#             for i in self.graph[node]:
#                 stack.append(i)
#         return cnt
# a=graph()
# a.addverex('a')
# a.addverex('b')
# a.addverex('c')
# a.addverex('d')
# a.addverex('e')
# a.addverex('f')
# a.addedges('a','b')
# a.addedges('a','c')
# a.addedges('b','d')
# a.addedges('b','e')
# a.addedges('d','f')
# print(a.dsf('a'))
# print()
# print(a.graph)
#
####
from operator import truediv

from doublelylinkedlist import node


# class graph:
#     def __init__(self):
#         self.graph={}
#     def addverex(self,verex):
#         self.graph[verex]=[]
#     def addedges(self,n1,n2):
#         self.graph[n1].append(n2)
#     def dsf(self,start,target):
#         stack=[start]
#         seen=set()
#         # level=0
#         while stack:
#             node=stack.pop()
#             if node  in seen:
#                 continue
#             seen.add(node)
#             if node==target:
#               return True
#
#
#
#             for i in self.graph[node]:
#                 stack.append(i)
#
# a=graph()
# a.addverex('a')
# a.addverex('b')
# a.addverex('c')
# a.addverex('d')
# a.addverex('e')
# a.addverex('f')
# a.addedges('a','b')
# a.addedges('a','c')
# a.addedges('b','d')
# a.addedges('b','e')
# a.addedges('d','f')
# print(a.dsf('a','f'))
# print()
# print(a.graph)
#
##-------------->greed graph---------->###
##--------->dis kstra----
# class graph:
#     def __init__(self):
#         self.graph = {}
#     def add_edge(self,n1,n2,w):
#         if n1 not in self.graph:
#             self.graph[n1] = {}
#         if n2 not in self.graph:
#             self.graph[n2] = {}
#         self.graph[n1][n2] = w
#         self.graph[n2][n1] = w
#     def short(self,start):
#         d={}
#         for i in self.graph:
#             d[i]=float('inf')
#         d[start]=0
#         # print(d)
#         v=[]
#         for i in range(len(self.graph)):
#             shortway=float('inf')
#             for i in self.graph:
#                 if i not in v and d[i]<shortway:
#                     shortway=d[i]
#                     current=i
#             v.append(current)
#             for neg in self.graph[current]:
#                 w=self.graph[current][neg]
#                 new=d[current]+w  #4
#                 if new<d[neg]:  #new<inf-->true
#                     d[neg]=new
#         return d
#
#
# a=graph()
# a.add_edge('A','B',4)
# a.add_edge('B','D',3)
# a.add_edge('D','C',1)
# a.add_edge('C','A',2)
# # print(a.graph)
# print(a.short('A'))

# g={'A': {'B': 4, 'C': 2}, 'B': {'A': 4, 'D': 3}, 'D': {'B': 3, 'C': 1}, 'C': {'D': 1, 'A': 2}}
# for i in g['A']:
#     s=(g['A']['B'])
# print(s)

#---------#------------#-----------#----------2]
# class graph:
#     def __init__(self):
#         self.graph = {}
#     def add_edge(self,n1,n2,w):
#         if n1 not in  self.graph:
#             self.graph[n1] = {}
#         if n2 not in self.graph:
#             self.graph[n2]={}
#         self.graph[n1][n2] = w
#         self.graph[n2][n1] = w
#     def shortpath(self,start,end):
#         d={}
#         for i in self.graph:
#             d[i]=float('inf')
#         d[start]=0
#         v=[]
#         for i in range(len(self.graph)):
#             shortway=float('inf')
#             for i in self.graph:
#                 if i not in v and d[i]<shortway:
#                     shortway=d[i]
#                     current=i
#                 v.append(current)
#                 if current==end:
#                     break
#                 for neg in self.graph[current]:
#                     w=self.graph[current][neg]
#                     new=d[current]+w
#                     if new<d[neg]:
#                         d[neg]=new
#         return d[end]
# a=graph()
# a.add_edge('a','b',1)
# a.add_edge('a','c',2)
# a.add_edge('b','d',3)
# a.add_edge('d','c',4)
# a.add_edge('d','e',5)
# a.add_edge('d','g',6)
# a.add_edge('e','f',7)
# a.add_edge('f','g',8)
# a.add_edge('g','h',9)
# a.add_edge('c','h',10)
# a.add_edge('h','i',11)
#
# print(a.graph)
# print(a.shortpath('a','h'))

#---------#--------------#-------------##########---------------------#############
# class graph:
#     def __init__(self):
#         self.graph = {}
#     def add_edge(self,n1,n2,w):
#         if n1 not in  self.graph:
#             self.graph[n1] = {}
#         if n2 not in self.graph:
#             self.graph[n2]={}
#         self.graph[n1][n2] = w
#         self.graph[n2][n1] = w
#     def shortpath(self,start,end):
#         d={}
#         for i in self.graph:
#             d[i]=float('inf')
#         d[start]=0
#         v=[]
#         prev={}
#         for i in range(len(self.graph)):
#             shortway=float('inf')
#             for i in self.graph:
#                 if i not in v and d[i]<shortway:
#                     shortway=d[i]
#                     current=i
#                 v.append(current)
#                 if current==end:
#                     break
#                 for neg in self.graph[current]:
#                     w=self.graph[current][neg]
#                     new=d[current]+w
#                     if new<d[neg]:
#                         d[neg]=new
#                         prev[neg]=current
#         res=[]
#         current=end
#         while current!=start:
#             res.append(current)
#             current=prev[current]
#         res.append(start)
#         res.reverse()
#         return  '---->'.join(res),prev,d[end]
#
# a=graph()
# a.add_edge('a','b',1)
# a.add_edge('a','c',2)
# a.add_edge('b','d',3)
# a.add_edge('d','c',4)
# a.add_edge('d','e',5)
# a.add_edge('d','g',6)
# a.add_edge('e','f',7)
# a.add_edge('f','g',8)
# a.add_edge('g','h',9)
# a.add_edge('c','h',10)
# a.add_edge('h','i',11)
#
# # print(a.graph)
# print(a.shortpath('a','h'))
####----#####------------#######-----------##############-----------
# class graph:
#     def __init__(self):
#         self.graph = {}
#     def add_edge(self,n1,n2,w):
#         if n1 not in  self.graph:
#             self.graph[n1] = {}
#         if n2 not in self.graph:
#             self.graph[n2]={}
#         self.graph[n1][n2] = w
#         self.graph[n2][n1] = w
#     def shortpath(self,start,end):
#         d={}
#         for i in self.graph:
#             d[i]=float('inf')
#         d[start]=0
#         v=[]
#         prev={}
#         for i in range(len(self.graph)):
#             shortway=float('inf')
#             for i in self.graph:
#                 if i not in v and d[i]<shortway:
#                     shortway=d[i]
#                     current=i
#                 v.append(current)
#                 if current==end:
#                     break
#                 for neg in self.graph[current]:
#                     w=self.graph[current][neg]
#                     new=d[current]+w
#                     if new<d[neg]:
#                         d[neg]=new
#                         prev[neg]=current
#         res=[]
#         current=end
#         while current!=start:
#             res.append(current)
#             current=prev[current]
#         res.append(start)
#         res.reverse()
#         # return  '---->'.join(res),prev,d[end]
#         print('order of short path : ','--->'.join(res))
#         print('total length of path ->',d[end])
#         print('node and there previous node-->',prev)
#         print('short distance  xto all nodes-->',d)
#
# a=graph()
# a.add_edge('x','y',1)
# a.add_edge('x','b',2)
# a.add_edge('b','q',3)
# a.add_edge('y','z',4)
# a.add_edge('z','a',7)
# a.add_edge('a','c',8)
# a.add_edge('c','m',9)
# a.add_edge('b','a',5)
# a.add_edge('q','c',6)
#
#
# print('graph with there neg and distance->',a.graph)
# a.shortpath('x','m')
#
######------------------######----------##########-------------###########-=-------
# ------------>Beliman ford
# class Graph:
#     def __init__(self):
#         self.graph = {}
#     def add_edge(self, n1,n2,w):
#         if n1 not in self.graph:
#             self.graph[n1] = {}
#         if n2 not in self.graph:
#             self.graph[n2] = {}
#         self.graph[n1][n2] = w
#         # self.graph[n2][n1] = w
#     def shortest_path(self,start,end):
#         d={}
#         for i in self.graph:
#             d[i]=float('inf')
#         d[start]=0
#         v=[]
#         prev={}
#         for i in range(len(self.graph)-1):
#             for i in self.graph:
#                 for neg in self.graph[i]:
#                     w=self.graph[i][neg]
#                     new=d[i]+w
#                     if new<d[neg]:
#                         d[neg]=new
#                         prev[neg]=i
#         res=[]
#         current=end
#         while current!=start:
#             res.append(current)
#             current=prev[current]
#         res.append(start)
#         res.reverse()
#         print('previous node of each-->',prev)
#         print('-->'.join(res))
# a=Graph()
# a.add_edge('*','@',3)
# a.add_edge('*','$',2)
# a.add_edge('$','#',1)
# print(a.graph)
# a.shortest_path('*','#')
# a.shortest_path('$','#')
# print(a.shortest_path('@','$')) # if directed graph is precent
#
#####--->2
class Graph:
    def __init__(self):
        self.graph = {}
    def add_edge(self, n1,n2,w):
        if n1 not in self.graph:
            self.graph[n1] = {}
        if n2 not in self.graph:
            self.graph[n2] = {}
        self.graph[n1][n2] = w
        # self.graph[n2][n1] = w
    def shortest_path(self,start,end):
        d={}
        for i in self.graph:
            d[i]=float('inf')
        d[start]=0
        v=[]
        prev={}
        for i in range(len(self.graph)-1):
            for i in self.graph:
                for neg in self.graph[i]:
                    w=self.graph[i][neg]
                    new=d[i]+w
                    if new<d[neg]:
                        d[neg]=new
                        prev[neg]=i
        res=[]
        current=end
        while current!=start:
            res.append(current)
            current=prev[current]
        res.append(start)
        res.reverse()
        print('previous node of each-->',prev)
        print(d)
        print('-->'.join(res))
a=Graph()

print(a.graph)
a.add_edge('a','b',7)
a.add_edge('c','b',-2)
a.add_edge('a','c',4)
a.add_edge('c','d',3)
a.add_edge('d','e',2)
a.add_edge('e','f',6)
a.add_edge('f','c',-3)

a.shortest_path('a','e')
















