class Node:
    def __init__(self,data):
        self.data=data
        self.prev=None
        self.next=None
head=(Node(1))
head.next=Node(2)
head.next.prev=head
head.next.next=Node(3)
head.next.next.prev=head.next
head.next.next.next=Node(4)
head.next.next.next.prev=head.next.next
temp=head
while temp:
    print(temp.data,end=" ")
    if temp.next:
        print("<->",end=" ")
    temp=temp.next
