class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def deletion_at_front(head):
    if head is None:
        return None
    temp=head
    head=head.next
    temp=None
    return head

def print_linkedlist(head):
    temp=head
    while temp is not None:
        print(temp.data,end="->")
        temp=temp.next
    print("None")
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
head.next.next.next=Node(40) 
head=deletion_at_front(head)
head=deletion_at_front(head)
print_linkedlist(head)
