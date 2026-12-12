class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def delete_specific(head, pos):
    if head is None or pos < 1:
        return head

    temp = head

    if pos == 1:
        head = head.next

        if head:
            head.prev = None

        return head

    for _ in range(pos - 1):
        if temp is None:
            return head
        temp = temp.next

    if temp is None:
        return head

    if temp.prev:
        temp.prev.next = temp.next

    if temp.next:
        temp.next.prev = temp.prev

    return head
    
  


def display(head):
    temp = head
    while temp:
        print(temp.data, end=" ")
        if temp.next:
            print("<-->", end=" ")
        temp = temp.next
    print()


head = Node(10)
head.next = Node(20)
head.next.prev = head
head.next.next = Node(30)
head.next.next.prev = head.next
head.next.next.next = Node(40)
head.next.next.next.prev = head.next.next

print("Before deletion:")
display(head)
pos=2
head = delete_specific(head,pos)

print("After deletion:")
display(head)