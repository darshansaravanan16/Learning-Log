# Problem:Remove duplicates from sorted array
# Link: https://takeuforward.org/practice/dsa/remove-duplicates-from-sorted-array?tab=problem
# Time: O(n), Space: O(1)

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left = 0
        right = 1

        while right < len(nums):
            if nums[left] != nums[right]:
                left += 1
                nums[left] = nums[right]

            right += 1

        return left + 1