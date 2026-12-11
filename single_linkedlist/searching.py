class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def search(head,key):
        temp=head
        while temp is not None:
            if temp.data==key:
                return True
            temp=temp.next
        return False
head=Node(1)
head.next=Node(2)
head.next.next=Node(3)
print(Node.search(head, 2))  
print(Node.search(head, 4))   
