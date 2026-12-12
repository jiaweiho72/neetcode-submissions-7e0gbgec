class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> result; // one pair of index
        int n = nums.size();
        unordered_map<int, int> hash_map;

        for (int i=0; i<n; i++) {
            int complement = target - nums.at(i);

            if (hash_map.find(complement) != hash_map.end()) {
                result.push_back(hash_map.find(complement)->second);
                result.push_back(i);
                
                break;
            } else {
                hash_map[nums.at(i)] = i;
            }
        }

        return result;
    }
};
