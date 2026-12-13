# Problem: Remove duplicate elements from a sorted array without using a set. Return the number of unique elements.
# Input:  [1, 1, 2, 2, 3, 4, 4]
# Output: 4
# Array:  [1, 2, 3, 4, ...]


#bruit force approach
def remove_dupllicate(arr):
  temp=[]
  for i in range(len(arr)):
    if arr[i] not in temp:
      temp.append(arr[i])
  return temp
      
        
arr=[1,5,0,3,0,4,0,6,6,8]
print(remove_dupllicate(arr))

#optimal one
def remove_dupllicate(arr):
  j=0
  for i in range(1,len(arr)):
    if arr[i]!=arr[j]:
      j+=1
      arr[j]=arr[i]
  return j+1,arr[:j+1]
      
        
arr=[1, 1, 2, 2, 3, 4, 4]
print(remove_dupllicate(arr))