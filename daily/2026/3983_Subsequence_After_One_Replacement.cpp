#include <iostream>
#include <vector>
#include <string>
#include <unordered_set>

using namespace std;

class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int m = s.length();
        int n = t.length();
        int ptrused = 0;
        int ptrunused = 0;
        for (int i = 0; i < n; i++){
            if (s[ptrused] == t[i]) ptrused++;
            if (s[ptrunused] == t[i]) ptrunused++;
            else ptrused = max(ptrused, ptrunused + 1);
            if (ptrused == m || ptrunused == m) return true;
        }
        return false;
    }
};

int main(){
    string s = "cat";
    string t = "chat";
    // string s = "plane";
    // string t = "apple";
    // string s = "zya";
    // string t = "yzbbyz";
    Solution S;
    cout << S.canMakeSubsequence(s, t) << endl;
    return 0;
}