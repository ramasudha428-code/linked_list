class node:
    def __init__(self,data):
        self.data=data
        self.next=None
head=node(45)
head.next=node(56)
head.next.next=node(79)
head.next.next.next=node(89)
temp=head.next
if temp is None:
    print("linked list is emplty")
else:
    while temp:
        print(temp.data,end="->")
        temp=temp.next
    print("none")
