#include <iostream>
#include <vector>
#include <map>

using namespace std;

class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        map<int,int> m;
        for (int i : bulbs) m[i]++;
        vector<int> ans;
        for (auto& i : m){
            if (i.second % 2 == 1) ans.push_back(i.first);
        }
        return ans;
    }
};

int main(){
    vector<int> bulbs = {10,30,20,10};
    // vector<int> bulbs = {100,100};
    Solution S;
    vector<int> ans = S.toggleLightBulbs(bulbs);
    for (int i : ans) cout << i << " ";
    cout << endl;
    return 0;
}