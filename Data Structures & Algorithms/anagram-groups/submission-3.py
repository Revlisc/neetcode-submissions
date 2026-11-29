class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        vals = {}
        for i in strs:
            temp = ''.join(sorted(i))
            
            if temp in vals:
                vals[temp].append(i)
            else:
                vals[temp] = [i]
        
        for i in vals:
            ans.append(vals[i])
        return ans