# reverse a linked list problem
class node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def reverse(self):
        p=None
        c=self
        while c:
            n=c.next
            c.next=p
            p=c
            c=n
        temp=p
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("null")
head=node(45)
head.next=node(56)
head.next.next=node(89)
head.reverse()