class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def insert_at_front(head,data):
     new_node=Node(data)
     new_node.next=head
     if head:
         head.prev=new_node
         
     return new_node

head=Node(10)
head.next=Node(20)
head.next.prev=head
head.next.next=Node(30)
head.next.next.prev=head.next
head.next.next.next=Node(40)
head.next.next.next.prev=head.next.next
temp=insert_at_front(head,5)
print("After inserting at front:")
while temp:
    print(temp.data,end=" ")
    print("<- ->",end=" ")
    temp=temp.next
print("None")
    