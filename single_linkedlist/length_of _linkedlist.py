class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    def length(head):
        count=0
        temp=head
        while temp is not None:
            count+=1
            temp=temp.next
        return count
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
print("Length of the linked list is:", Node.length(head))