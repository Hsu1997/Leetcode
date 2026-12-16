#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        stack<int> sta;
        sta.push(0);
        vector<int> tail(n, n - 1);
        for (int i = 1; i < n; i++){
            if (nums[i - 1] > nums[i]){
                while(!sta.empty()){
                    tail[sta.top()] = i - 1;
                    sta.pop();
                }
            }
            sta.push(i);
        }
        int ans = 0;
        for (int i = 0; i < n; i++){
            int t = tail[i];
            int curr = t - i + 1;
            int f = 0, c = 0, b = 0;
            if (t + 1 < n){
                if (t == i || nums[t - 1] <= nums[t + 1]) f = curr + tail[t + 1] - t;
                c = curr + 1;
                if (t + 2 < n && nums[t] <= nums[t + 2]) b = curr + tail[t + 2] - t;
            }
            ans = max({ans, curr, f, c, b});            
        }
        return ans;
    }
};

int main(){
    vector<int> nums = {1,2,3,1,2};
    // vector<int> nums = {2,2,2,2,2};
    Solution S;
    cout << S.longestSubarray(nums) << endl;
    return 0;
}