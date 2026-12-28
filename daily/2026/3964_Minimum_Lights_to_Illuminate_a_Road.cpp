#include <iostream>
#include <vector>

using namespace std;

class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> illumination(n, 0);
        int curr = 0;
        for (int i = 0; i < n; i++){
            int res = lights[i];
            if (curr || res) illumination[i] = 1;
            curr = max(res, curr - 1);
        }
        curr = 0;
        for (int i = n - 1; i >= 0; i--){
            int res = lights[i];
            if (curr || res) illumination[i] = 1;
            curr = max(res, curr - 1);
        }
        int ans = 0;
        for (int i = 0; i < n; i++){
            if (illumination[i] == 0){
                ans++;
                i += 2;
            }
        }
        return ans;
    }
};

int main(){
    vector<int> lights = {0,0,0,0};
    // vector<int> lights = {0,0,0,2,0};
    Solution S;
    cout << S.minLights(lights) << endl;
    return 0;
}