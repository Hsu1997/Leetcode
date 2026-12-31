#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int findCenter(vector<vector<int>>& edges) {
        int x = edges[0][0];
        int y = edges[0][1];
        if (edges[1][0] == x || edges[1][1] == x) return x;
        return y;
    }
};

int main(){
    vector<vector<int>> edges = {{1,2},{2,3},{4,2}};
    // vector<vector<int>> edges = {{1,2},{5,1},{1,3},{1,4}};
    Solution S;
    cout << S.findCenter(edges) << endl;
    return 0;
}