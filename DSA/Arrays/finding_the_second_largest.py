# Problem: Finding the Second Largest Element in an Array
# Link: https://www.geeksforgeeks.org/problems/second-largest3735/1?utm_source=chatgpt.com
# Time: O(n), Space: O(1)
class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        large = arr[0]
        secondlargest = -1
        for i in range(len(arr)):
            if arr[i]>large:
                secondlargest = large
                large = arr[i]
            elif arr[i]> secondlargest and arr[i]<large:
                secondlargest=arr[i]
        return secondlargest