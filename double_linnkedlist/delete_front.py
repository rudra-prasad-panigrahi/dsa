class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


def delete_beginning(head):
    if head is None:
        return None

    head = head.next

    if head:
        head.prev = None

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

head = delete_beginning(head)

print("After deletion:")
display(head)