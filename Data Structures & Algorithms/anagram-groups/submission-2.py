class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        vals = {}
        seen = set()
        for i in strs:
            temp = ''.join(sorted(i))
            
            if temp in seen:
                vals[temp].append(i)
            else:
                vals[temp] = [i]
                seen.add(temp)
        
        for i in vals:
            ans.append(vals[i])
        return ans