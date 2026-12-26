class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        vector<int>status(101,0);
        for(int i=0;i<bulbs.size();i++){
            status[bulbs[i]]=1-status[bulbs[i]];
        }
        vector<int> ans;
        for(int i=0;i<=100;i++){
            if(status[i]==1){
                ans.push_back(i);
            }
        }
        return ans;
    }
};