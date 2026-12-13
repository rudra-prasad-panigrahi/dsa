# Problem 1. Find the Second Largest Distinct Element
# Easy · Interview classic
# Problem: Given an integer array, return the second-largest distinct element. If it doesn't exist, return -1.

#bruit force approach
def sec_max(arr):
  unique=list(set(arr))
  unique.sort(reverse=True)
  if len(unique)<2:
    return -1
  return unique[1]
n=int(input("enter the number of element you want:"))
arr=list(map(int,input("enter the element:").split(",")))
print(sec_max(arr))
#optimal one
def second_largest(arr):
    largest = float('-inf')
    second = float('-inf')

    for num in arr:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num

    return second if second != float('-inf') else -1
n=int(input("enter the number of element you want:"))
arr=list(map(int,input("enter the element:").split(",")))
print(second_largest(arr))

    