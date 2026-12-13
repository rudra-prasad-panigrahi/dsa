class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insertion_end(head,data):
    new_node=Node(data)
    if head is None:
        head=new_node
        return head
    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=new_node
    return head
def print_linkedlist(head):
    temp=head
    while temp is not None:
        print(temp.data,end="->")
        temp=temp.next
    print("None")
head=Node(10)
head=insertion_end(head,20)
head=insertion_end(head,30)
head=insertion_end(head,40) 
print_linkedlist(head)
