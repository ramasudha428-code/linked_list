class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class linked:
    def __init__(self):
        self.head=None
    def insert(self,pos):
        new=node(89)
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
l=linked()
n=node(65)
l.head=n
n2=node(78)
n.next=n2
l.insert(2)
l.display()