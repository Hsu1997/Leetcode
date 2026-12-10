#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        int n = nums.size();
        int m = operations.size();
        unordered_map<int,int> mapping;
        for (int i = 0; i < n; i++) mapping[nums[i]] = i;
        for (auto& operation : operations){
            int u = operation[0];
            int v = operation[1];
            int oldID = mapping[u];
            mapping[v] = oldID;
            mapping[u] = n;
        }
        vector<int> ans(n);
        for (auto& [x, id] : mapping) if (id < n) ans[id] = x;
        return ans;
    }
};

int main(){
    vector<int> nums = {1, 2, 4, 6};
    vector<vector<int>> operations = {{1, 3}, {4, 7}, {6, 1}};
    // vector<int> nums = {1, 2};
    // vector<vector<int>> operations = {{1, 3}, {2, 1}, {3, 2}};
    Solution S;
    vector<int> ans = S.arrayChange(nums, operations);
    for (int i : ans) cout << i << " ";
    cout << endl;
    return 0;
}