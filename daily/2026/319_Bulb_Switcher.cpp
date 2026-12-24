#include <iostream>

using namespace std;

class Solution {
public:
    int bulbSwitch(int n) {
        return sqrt(n);
    }
};

int main(){
    int n = 3;
    // int n = 0;
    // int n = 1;
    // int n = 19238;
    // int n = 928472919;
    Solution S;
    cout << S.bulbSwitch(n) << endl;
    return 0;
}