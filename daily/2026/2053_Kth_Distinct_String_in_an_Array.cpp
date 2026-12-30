#include <iostream>
#include <vector>
#include <string>

using namespace std;

class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        unordered_map<string,int> cnt;
        for (string& s : arr) cnt[s]++;
        for (string& s : arr){
            if (cnt[s] == 1) k--;
            if (k == 0) return s;
        }
        return "";
    }
};

int main(){
    vector<string> arr = {"d","b","c","b","c","a"};
    int k = 2;
    // vector<string> arr = {"aaa","aa","a"};
    // int k = 1;
    // vector<string> arr = {"a","b","a"};
    // int k = 3;
    Solution S;
    cout << S.kthDistinct(arr, k) << endl;
    return 0;
}