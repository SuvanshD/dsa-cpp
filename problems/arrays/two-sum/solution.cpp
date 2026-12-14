// Problem : Two Sum
// Link    : https://leetcode.com/problems/two-sum/
// Pattern : hash map (value -> index) for O(1) lookup of the complement
// Time    : O(n)
// Space   : O(n)

#include <iostream>
#include <vector>
#include <unordered_map>

using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;          // value -> its index
        for (int i = 0; i < (int)nums.size(); i++) {
            int need = target - nums[i];        // the number we still need
            if (seen.count(need)) {
                return {seen[need], i};         // found the pair
            }
            seen[nums[i]] = i;                  // remember this number
        }
        return {};                              // no answer
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // Input format (from input.txt):
    //   first line : n (how many numbers)
    //   second line: the n numbers
    //   third line : target
    int n;
    cin >> n;
    vector<int> nums(n);
    for (int i = 0; i < n; i++) cin >> nums[i];
    int target;
    cin >> target;

    vector<int> ans = Solution().twoSum(nums, target);

    if (ans.empty()) cout << "no solution\n";
    else cout << ans[0] << " " << ans[1] << "\n";

    return 0;
}
