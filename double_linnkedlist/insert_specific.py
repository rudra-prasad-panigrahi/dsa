
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def insert_at_specific(head,data,pos):
    new_node=Node(data)
    if pos==1:
        new_node.next=head
        if head:
            head.prev=new_node
        return new_node
    temp=head
    for _ in range(pos-1):
        if temp is None:
            return head
        temp=temp.next
    if temp.next is None:
        temp.next=new_node
        new_node.prev=temp
    else:
        new_node.next=temp.next
        new_node.prev=temp
        temp.next.prev=new_node
        temp.next=new_node
    return head
head=Node(10)
head.next=Node(20)
head.next.prev=head
head.next.next=Node(30)
head.next.next.prev=head.next
head.next.next.next=Node(40)
head.next.next.next.prev=head.next.next
temp=insert_at_specific(head,5,1)
print("After inserting at specific position:")
while temp:
    print(temp.data,end=" ")
    print("<- ->",end=" ")
    temp=temp.next
print("None")