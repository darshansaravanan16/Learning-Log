# Problem: Finding the Largest Element in an Array
# Link: https://takeuforward.org/practice/dsa/largest-element
# Time: O(n), Space: O(1)

class Solution:
    def largestElement(self, nums):
        large = nums[0]
        for i in range(len(nums)):
            if nums[i] > large:
                large =nums[i] 
        return large