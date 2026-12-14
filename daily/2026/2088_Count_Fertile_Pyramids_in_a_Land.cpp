#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int countPyramids(vector<vector<int>>& grid) {
        int m = grid.size();
        int n = grid[0].size();
        int ans = 0;
        vector<int> dp(n, 0);
        for (int j = 0; j < n; j++) dp[j] = grid[m-1][j];
        for (int i = m - 2; i >= 0; i--){
            vector<int> res = grid[i];
            for (int j = 1; j < n - 1; j++){
                if (grid[i][j] == 1){
                    res[j] = 1 + min({dp[j-1], dp[j], dp[j+1]});
                    ans += res[j] - 1;
                }
            }
            swap(dp, res);
        }
        for (int j = 0; j < n; j++) dp[j] = grid[0][j];
        for (int i = 1; i < m; i++){
            vector<int> res = grid[i];
            for (int j = 1; j < n - 1; j++){
                if (grid[i][j] == 1){
                    if (grid[i][j] == 1){
                        res[j] = 1 + min({dp[j-1], dp[j], dp[j+1]});
                        ans += res[j] - 1;
                    }
                }
            }
            swap(dp, res);
        }
        return ans;
    }
};

int main(){
    // vector<vector<int>> grid = {{0,1,1,0},{1,1,1,1}};
    // vector<vector<int>> grid = {{1,1,1},{1,1,1}};
    vector<vector<int>> grid = {{1,1,1,1,0},{1,1,1,1,1},{1,1,1,1,1},{0,1,0,0,1}};
    Solution S;
    cout << S.countPyramids(grid) << endl;
    return 0;
}