# Question 4. Search for an element
# Problem: Search for a given value and return its position.

# Example:

# List: 10 → 20 → 30 → 40

# Search: 30
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next=Node(50)
def search(head,key):
  temp=head
  pos=1
  while temp:
    if temp.data==key:
      print("found at position",pos)
    temp=temp.next
    pos+=1
key=20
search(head,key)