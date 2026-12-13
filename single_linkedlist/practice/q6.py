# Question 7. Find the smallest element
# Problem: Find the minimum value.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(50)
temp=head
min_val=head.data
while temp:
  if temp.data<min_val:
    min_val=temp.data
  temp=temp.next
print(min_val)