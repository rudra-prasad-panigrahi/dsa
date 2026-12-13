# Question 1. Create a Singly Linked List
# Problem: Create three nodes containing 10, 20 and 30, and connect them.
class Node:
  def __init__(self,data):
    self.data=data
    self.next=None
head=Node(10)
head.next=Node(20)
head.next.next=Node(30)
temp=head
while temp:
  print(temp.data,end="->")
  temp=temp.next
print("None")