class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        i = 0
        duplicates = 0
        for i in range (len(nums) - 1):
            if nums[i] == nums[i + 1]:
                duplicates += 1
        if duplicates > 0:
            return True
        else: 
            return False