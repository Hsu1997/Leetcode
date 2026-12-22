#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    int minDeletion(string s, int k) {
        vector<int> cnt(26, 0);
        for (char c :s) cnt[c - 'a']++;
        sort(cnt.begin(), cnt.end());
        int ans = 0;
        for (int i = 0; i < 26 - k; i++) ans += cnt[i];
        return ans;
    }
};

int main(){
    string s = "abc";
    int k = 2;
    // string s = "aabb";
    // int k = 2;
    // string s = "yyyzz";
    // int k = 1;
    Solution S;
    cout << S.minDeletion(s, k) << endl;
    return 0;
}