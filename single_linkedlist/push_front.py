class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def push_front(head, data):
    new_node = Node(data)
    new_node.next = head
    return new_node


def print_linkedlist(head):
    temp = head
    while temp is not None:
        print(temp.data, end="->")
        temp = temp.next
    print("None")


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

head = push_front(head, 1)
print_linkedlist(head)