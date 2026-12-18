class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        right = 0
        left = -1
        i = right
   
        for i in range(len(numbers)):
            right = i
            while right < len(numbers) and left < len(numbers):
                if numbers[right] + numbers[left] > target:
                    left += -1
                elif numbers[right] + numbers[left] < target:
                    right += 1
                if numbers[right] + numbers[left] != target:
                    continue

                else:
                    # print(right + 1, left + 5)
                    return [right + 1, left + len(numbers) + 1]