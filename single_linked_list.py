class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class In:
     def __init__(self):
         self.head=None
     def insert(self,pos):
         new=node(34)
         temp=self.head
         for i in range(pos-2):
             temp=temp.next
         new.next=temp.next
         temp.next=new
     def display(self):
         temp=self.head
         while temp:
             print(temp.data,end="->")
             temp=temp.next
         print("null")
s=In()
n=node(45)
s.head=n
n2=node(97)
n.next=n2
n3=node(45)
n2.next=n3
s.insert(3)
s.display()
