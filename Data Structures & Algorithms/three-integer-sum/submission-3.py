class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        vals = sorted(nums)

        for i in range(len(vals) - 2):
            two = i + 1
            three = len(vals) - 1
            if i > 0 and vals[i] == vals[i - 1]:
                continue
            while two < three:
                
                curr = vals[i] + vals[two] + vals[three]
                if curr == 0:
                    ans.append([vals[i], vals[two], vals[three]])
                    two += 1
                    three -= 1
                    while vals[two] == vals[two - 1] and two < three:
                        two += 1
                elif curr < 0:
                    two += 1
                else:
                    three -= 1

        return ans