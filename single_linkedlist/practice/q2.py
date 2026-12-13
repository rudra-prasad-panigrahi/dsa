# Question 3. Count the number of nodes
# Problem: Count how many nodes are present.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
temp=head
count=0
while temp:
  count+=1
  temp=temp.next
print(count)