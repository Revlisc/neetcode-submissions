class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        vals = sorted(nums)
        s = set()

        for i in range(len(vals) - 2):
            two = i + 1
            three = len(vals) - 1
            while two < three:
                curr = vals[i] + vals[two] + vals[three]
                if curr == 0 and (vals[i], vals[two], vals[three]) not in s:
                    ans.append([vals[i], vals[two], vals[three]])
                    s.add((vals[i], vals[two], vals[three]))
                    two += 1
                elif curr < 0:
                    two += 1
                else:
                    three -= 1

        return ans