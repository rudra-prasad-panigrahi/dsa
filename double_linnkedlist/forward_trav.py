class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def forward_traversal(head):
    temp=head
    while temp:
        print(temp.data)
        temp=temp.next
head=Node(10)
head.next=Node(20)
head.next.prev=head
head.next.next=Node(30)
head.next.next.prev=head.next
head.next.next.next=Node(40)
head.next.next.next.prev=head.next.next
temp=head
forward_traversal(temp)