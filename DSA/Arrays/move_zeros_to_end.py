# Problem: Move Zeros to End
# Link: https://takeuforward.org/practice/dsa/move-zeros-to-end?tab=problem
# Time: O(2n), Space: O(n)
#Brute approach

class Solution:
    def moveZeroes(self, nums):
        temp=[]
        for i in range(len(nums)):
            if nums[i]!=0:
                temp.append(nums[i])
        n = len(temp)
        for i in range(n):
            nums[i]=temp[i]

        for i in range(n,len(nums)):
            nums[i]=0
        return nums

# Time: O(n), Space: O(1)
#Optimal approach
class Solution:
    def moveZeroes(self, nums):
        slow = 0
        while slow<len(nums) and nums[slow]!=0:
            slow+=1
        if slow == len(nums):
            return nums
        fast = slow+1
        while fast<len(nums):
            if nums[slow]==0 and nums[fast]!=0:
                nums[slow],nums[fast] = nums[fast],nums[slow]
                slow+=1
                fast+=1
            else:
                fast+=1
 
        return nums