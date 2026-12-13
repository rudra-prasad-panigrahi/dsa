# Problem: Move all zeros to the end of an array while maintaining the relative order of non-zero elements.
# Input:  [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]


#bruit force approach
def move_zero(arr):
  temp=[]
  for i in range(len(arr)):
    if arr[i]!=0:
      temp.append(arr[i])
    zeros=len(arr)-len(temp)
  return temp+[0]*zeros
      
        
arr=[1,5,0,3,0,4,0,6]
print(move_zero(arr))

#optimal one
def move_zero(arr):
  left=0
  for right in range(len(arr)):
    if arr[right]!=0:
      arr[left],arr[right]=arr[right],arr[left]
      left+=1
  return arr
        
arr=[1,5,0,3,0,4,0,6]
print(move_zero(arr))