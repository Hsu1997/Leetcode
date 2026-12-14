#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    string replaceDigits(string s) {
        int n = s.length();
        for (int i = 1; i < n; i += 2){
            s[i] = s[i-1] + s[i] - '0';
        }
        return s;
    }
};

int main(){
    string s = "a1c1e1";
    // string s = "a1b2c3d4e";
    Solution S;
    cout << S.replaceDigits(s) << endl;
    return 0;
}