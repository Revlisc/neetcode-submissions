class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        values = set(nums)

        for i in nums:
            if i - 1 not in values:
                temp = 1
                while temp + i in values:
                    temp += 1
                longest = max(longest, temp)
        return longest