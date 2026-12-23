#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    long long appealSum(string s) {
        vector<int> last_seen(26, -1);
        int n = s.length();
        long long ans = 0;
        for (int i = 0; i < n; i++){
            char curr = s[i] - 'a';
            for (int c = 0; c < 26; c++){
                if (c == curr) ans += i + 1;
                else ans += last_seen[c] + 1;
            }
            last_seen[curr] = i;
        }
        return ans;
    }
};

int main(){
    string s = "abbca";
    // string s = "code";
    Solution S;
    cout << S.appealSum(s) << endl;
    return 0;
}