#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int firstMatchingIndex(string s) {
        int n = s.length();
        for (int i = 0; i <= n / 2; i++){
            if (s[i] == s[n - 1 - i]) return i;
        }
        return -1;
    }
};

int main(){
    string s = "abcacbd";
    // string s = "abc";
    // string s = "abcdab";
    Solution S;
    cout << S.firstMatchingIndex(s) << endl;
    return 0;
}