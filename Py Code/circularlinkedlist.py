#
#----------->circular linked list<------------------>
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
n1=node(1)
n2=node(2)
n3=node(3)
n4=node(4)
n5=node(5)
n1.next=n2
n2.next=n3
n3.next=n4
n4.next=n5
n5.next=n1

class cll:
    def __init__(self):
        self.head=None
    def addfirst(self,data):
        nb=node(data)
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        nb.next=self.head
        self.head=nb
        temp.next=nb
    def last(self,data):
        ne=node(data)
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        temp.next=ne
        ne.next=self.head
    def sp(self,data,pos):
        nsp=node(data)
        temp=self.head
        for i in range(pos-1):
            temp=temp.next
        nsp.next=temp.next
        temp.next=nsp


    def display(self):
        if self.head==None:
            print('empty list')
        else:
            temp=self.head
            while temp.next!=self.head:
                print(temp.data,'-->',end='')
                temp = temp.next
            print(temp.data)
s=cll()
s.head=n1
s.addfirst(100)
s.last(200)
s.sp(300,3)
s.display()