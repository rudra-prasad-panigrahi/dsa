# pos < 1: Abort and return head unchanged.

# pos == 1: Create newNode, point to old head, return newNode.

# curr is None after loop: Position is past valid insertion point; return head unchanged.

# Valid curr found: Insert newNode between curr and curr.next, then return head.
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insertion_at_pos(head,data,pos):
    if pos<1:
        return head
    if pos==1:
        newnode=Node(data)
        newnode.next=head
        head=newnode
        return head
    temp=head
     # Traverse to the node just before the given position
    for _ in range(1,pos-1):
        if temp is None:
            break
        temp=temp.next
     # If position is greater than the number of nodes
    if temp is None:
        return head
    newnode=Node(data)
    newnode.next=temp.next
    temp.next=newnode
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
head=insertion_at_pos(head,15,2)
head=insertion_at_pos(head,5,1)
head=insertion_at_pos(head,25,5)
print_linkedlist(head)

    