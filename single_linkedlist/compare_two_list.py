#compare two linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    def compare(head1,head2):
        temp1=head1
        temp2=head2
        while temp1 and temp2:
            if temp1.data!=temp2.data:
                return 0
            temp1=temp1.next
            temp2=temp2.next
        if temp1 and temp2 is None:
            return 1
        return 0
head1=Node(1)
head1.next=Node(2)
head1.next.next=Node(3)
head2=Node(1)
head2.next=Node(2)
head2.next.next=Node(3)

         