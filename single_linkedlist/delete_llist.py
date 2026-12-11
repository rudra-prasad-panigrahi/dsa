class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    def delete(head):
        temp=head
        while temp:
            next=temp.next
            temp.next=None
            temp=next
        return None
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
head=Node.delete(head)
print(head)