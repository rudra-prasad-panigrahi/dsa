# Question 6. Find the largest element
# Problem: Find the maximum value in a linked list.
class Node:

  def __init__(self, data):
    self.data = data
    self.next = None


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(50)
temp=head
# s=[]
# while temp:
#   s.append(temp.data)
#   temp=temp.next
# print(max(s))
max_value=head.data
while temp:
  if temp.data > max_value:
    max_value=temp.data
  temp=temp.next
print(max_value)
