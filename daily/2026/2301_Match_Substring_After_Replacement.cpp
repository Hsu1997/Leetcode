#include <iostream>
#include <vector>
#include <string>
#include <unordered_map>
#include <unordered_set>

using namespace std;

class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        unordered_map<char, unordered_set<char>> m;
        int n = s.length();
        int t = sub.length();
        for (auto v : mappings){
            char oldc = v[0];
            char newc = v[1];
            m[oldc].insert(newc);
        }
        for (int start = 0; start + t <= n; start++){
            bool finded = true;
            for (int i = 0; i < t; i++){
                if ((s[start + i] != sub[i]) && (m[sub[i]].count(s[start + i]) == 0)){
                    finded = false;
                    break;
                }
            }
            if (finded) return true;
        }
        return false;
    }
};

int main(){
    string s = "fool3e7bar";
    string sub = "leet";
    vector<vector<char>> mappings = {{'e','3'},{'t','7'},{'t','8'}};
    // string s = "fooleetbar";
    // string sub = "f00l";
    // vector<vector<char>> mappings = {{'o','0'}};
    // string s = "Fool33tbaR";
    // string sub = "leetd";
    // vector<vector<char>> mappings = {{'e','3'},{'t','7'},{'t','8'},{'d','b'},{'p','b'}};
    Solution S;
    cout << S.matchReplacement(s, sub, mappings) << endl;
    return 0;
}