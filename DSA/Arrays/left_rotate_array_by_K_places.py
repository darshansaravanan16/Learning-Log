# Problem: Left Rotate Array by K Places
# Link: https://takeuforward.org/practice/dsa/left-rotate-array?tab=problem&solution=brute
# Time: O(n x k), Space: O(1)
# brute approach
class Solution:
    def rotateArray(self, nums, k: int) -> None:
        if nums==[]:
            return nums
        else:
            n = len(nums)
            k%=n
            for j in range(k):
                first = nums[0]
                for i in range(n-1):
                    nums[i]=nums[i+1]
                nums[n-1] = first
        return nums
     
#Better approach
# Time: O(n), Space: O(k)

class Solution:
    def rotateArray(self, nums, k: int) -> None:
        if nums == []:
            return nums
        else:
            k %= len(nums)
            temp = nums[:k]

        for i in range(k, len(nums)):
            nums[i-k] = nums[i]

        nums[len(nums)-k:] = temp

        return nums

#Optimal approach
# Time: O(n), Space: O(1)

class Solution:
    def rotateArray(self, nums, k: int) -> None:
        n = len(nums)
        if n<2:
            return nums
        k%=n
        if k==0:
            return nums
  
        def reversearray(start,end):
            while start<end:
                nums[start],nums[end]= nums[end],nums[start]
                start+=1
                end-=1

        reversearray(0,k-1)
        reversearray(k,n-1)
        reversearray(0,n-1)

        return nums