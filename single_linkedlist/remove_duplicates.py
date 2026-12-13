#remove duplicates from the linked list
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def duplicate(head):
        temp=head
        while temp and temp.next:
            if temp.data==temp.next.data:
                temp.next=temp.next.next        
            temp=temp.next
        return head
head=Node(1)
head.next=Node(2)
head.next.next=Node(2)
head.next.next.next=Node(3)
print(Node.duplicate(head))