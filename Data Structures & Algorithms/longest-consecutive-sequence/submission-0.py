class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        consecutive_list = []
        list_counter = 0

        for num in num_set:
            if num - 1 not in num_set:
                next_value = num + 1
                keep_going = True
                consecutive_list.append([])
                consecutive_list[list_counter].append(num)
                while keep_going:
                    if next_value in num_set:
                        consecutive_list[list_counter].append(next_value)
                        next_value += 1
                    else:
                        keep_going = False
                        list_counter += 1

        def longest_list(list_set):
            longest_list = 0
            for i in range(len(list_set)):
                if len(list_set[i]) > longest_list:
                    longest_list = len(list_set[i])
                else:
                    longest_list = longest_list
            return longest_list
        
        return longest_list(consecutive_list)