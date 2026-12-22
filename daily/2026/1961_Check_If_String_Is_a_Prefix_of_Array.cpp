#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        int n = s.length();
        int ptr = 0;
        for (string& word : words){
            for (char c : word){
                if (ptr < n && c == s[ptr]) ptr++;
                else return false;
            }
            if (ptr == n) return true;
        }
        return false;
    }
};

int main(){
    // string s = "iloveleetcode";
    // vector<string> words = {"i","love","leetcode","apples"};
    string s = "iloveleetcode";
    vector<string> words = {"apples","i","love","leetcode"};
    Solution S;
    cout << S.isPrefixString(s, words) << endl;
    return 0;
}