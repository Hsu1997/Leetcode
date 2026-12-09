#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        long long acc = 0;
        long long res = 0;
        int n = nums.size();
        for (int i : nums) res += i;
        long long mind = res + 1;
        int ans = n;
        for (int i = 0; i < n -1; i++){
            acc += nums[i];
            res -= nums[i];
            long long temp = abs(acc / (i + 1) - res / (n - i - 1));
            if (temp < mind){
                mind = temp;
                ans = i;
            }
        }
        acc += nums[n - 1];
        if (abs(acc / n) < mind) ans = n - 1;
        return ans;
    }
};

int main(){
    vector<int> nums = {2,5,3,9,5,3};
    // vector<int> nums = {0};
    // vector<int> nums = {4,2,0};
    // vector<int> nums = {0,0,0,0,0};
    Solution S;
    cout << S.minimumAverageDifference(nums) << endl;
    return 0;
}