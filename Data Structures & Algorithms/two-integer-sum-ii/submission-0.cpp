class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int n = numbers.size();
        int i = 0;
        int j = n - 1;
        while (1) {
            int the_sum = numbers[i] + numbers[j];
            if (the_sum == target) return {i + 1, j + 1};
            else if (the_sum < target) {
                int cur_i = numbers[i];
                while (numbers[i] == cur_i) i++;
            }
            else {
                int cur_j = numbers[j];
                while (numbers[j] == cur_j) j--;
            }
        }
        return {};
    }
};
