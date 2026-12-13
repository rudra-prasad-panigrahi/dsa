class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    def reverse(head):
        temp=head
        prev=None
        while temp is not None:
            next=temp.next
            temp.next=prev
            prev=temp
            temp=next
        head=prev
        return head
    def printList(head):
        temp=head
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
head=Node.reverse(head)
print("Reversed linked list is:")
Node.printList(head)
 
