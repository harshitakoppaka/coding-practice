// Problem: Two Sum
// Platform: LeetCode
// Language: C++
// Approach: Hash Map
// Time Complexity: O(n)
// Space Complexity: O(n)

#include <vector>
#include <unordered_map>
using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;

        for (int i = 0; i < nums.size(); i++) {
            int needed = target - nums[i];

            if (seen.count(needed)) {
                return {seen[needed], i};
            }

            seen[nums[i]] = i;
        }

        return {};
    }
};
