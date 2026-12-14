#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        int m1 = 0;
        int m2 = 0;
        for (int i : nums){
            if (abs(i) > m1){
                m2 = m1;
                m1 = abs(i);
            }
            else if (abs(i) > m2) m2 = abs(i);
            else continue;
        }
        return 1LL * m1 * m2 * 100000;
    }
};

int main(){
    vector<int> nums = {-5,7,0};
    // vector<int> nums = {-4,-2,-1,-3};
    // vector<int> nums = {0,10,0};
    Solution S;
    cout << S.maxProduct(nums) << endl;
    return 0;
}