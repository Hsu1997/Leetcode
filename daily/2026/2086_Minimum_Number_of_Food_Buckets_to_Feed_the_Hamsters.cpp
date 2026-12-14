#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int minimumBuckets(string hamsters) {
        int n = hamsters.size();
        if (n < 3){
            int cnt = 0;
            for (char c : hamsters) cnt += (c == 'H');
            if (cnt != n) return cnt;
            else return -1;
        }
        if ((hamsters[0] == 'H' && hamsters[1] == 'H') || (hamsters[n-2] == 'H' && hamsters[n-1] == 'H') || (hamsters.find("HHH") != string::npos)) return -1;
        int ans = 0;
        hamsters += "..";
        for (int i = 0; i < n; i++){
            if (hamsters[i] == 'H') ans++;
            if (hamsters[i] == 'H' && hamsters[i+1] == '.' && hamsters[i+2] == 'H') i += 2;
        }
        return ans;
    }
};

int main(){
    string hamsters = "H..H";
    // string hamsters = ".H.H.";
    // string hamsters = ".HHH.";
    Solution S;
    cout << S.minimumBuckets(hamsters) << endl;
    return 0;
}