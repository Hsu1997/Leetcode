#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int longestArithmetic(vector<int>& nums) {
        int n = nums.size();
        vector<int> longest(n, 0);
        int ptr = 0;
        while(ptr + 1 < n){
            int d = nums[ptr + 1] - nums[ptr];
            int res = ptr + 1;
            while(res + 1 < n && nums[res + 1] - nums[res] == d) res++;
            while(ptr < res){
                longest[ptr] = res - ptr + 1;
                ptr++;
            }
        }
        longest[ptr] = 1;
        int ans = 1;
        ptr = 0;
        while(ptr + 1 < n){
            int r = longest[ptr];
            int res = min(n, r + 1);
            int d = nums[ptr + 1] - nums[ptr];

            if (ptr + r + 1 < n){
                int j = ptr + r + 1;
                if (nums[j] == nums[ptr] + d * (r + 1)){
                    res = r + 2;
                    if (j + 1 < n && nums[j + 1] - nums[j] == d){
                        res = r + 1 + longest[j];
                    }
                }
            }
            if (r == 2 && ptr + 3 < n){
                int d2 = nums[ptr + 3] - nums[ptr + 2];
                if (nums[ptr] + 2 * d2 == nums[ptr + 2]) res = max(res, 2 + longest[ptr + 2]);
            }
            ans = max(ans, res);
            ptr++;
        }
        return ans;
    }
};

int main(){
    vector<int> nums = {9,7,5,10,1};
    // vector<int> nums = {1,2,6,7};
    Solution S;
    cout << S.longestArithmetic(nums) << endl;
    return 0;
}