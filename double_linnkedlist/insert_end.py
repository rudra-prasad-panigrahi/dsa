class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def insert_at_end(head,data):
    new_node=Node(data)
    if head is None:
        head=new_node
        return head
    temp=head
    while temp.next:
        temp=temp.next
    temp.next=new_node
    new_node.prev=temp
    return head
head=Node(10)
head.next=Node(20)
head.next.prev=head
head.next.next=Node(30)
head.next.next.prev=head.next
head.next.next.next=Node(40)
head.next.next.next.prev=head.next.next
temp=insert_at_end(head,25)
print("After inserting at end:")
while temp:
    print(temp.data,end=" ")
    print("<- ->",end=" ")
    temp=temp.next
print("None")