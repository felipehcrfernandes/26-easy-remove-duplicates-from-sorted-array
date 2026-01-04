class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i = 0
        length = len(nums)
        while i != length:
            n = nums.count(nums[i])
            if n > 1:
                nums.remove(nums[i])
            else:
                i+=1
                length = len(nums)
        return len(nums)
    
    def better(self, nums):
        x = 0
        for i in range(len(nums)):
            if nums[i] > nums[x]:
                x+=1
                nums[x] = nums[i]
        return x+1



S = Solution()
nums = [1,1,1,1,1,1]
k = S.removeDuplicates(nums)
print(k, nums)
