class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicates = 0
        nums.sort()
        for i in range (len(nums) - 1):
            if nums[i] == nums[i + 1]:
                duplicates += 1
            else: 
                duplicates = duplicates
        if duplicates > 0: 
            return True
        else: 
            return False



