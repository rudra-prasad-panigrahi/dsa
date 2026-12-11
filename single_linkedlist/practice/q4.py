# Question 5. Find the sum of all elements
# Problem: Calculate the sum of all node values.
class Node:

  def __init__(self, data):
    self.data = data
    self.next = None


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(50)
sum=0
temp=head
while temp:
  sum+=temp.data
  temp=temp.next
print(sum)