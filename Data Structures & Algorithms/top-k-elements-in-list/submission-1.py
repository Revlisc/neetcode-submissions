class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}

        for i in nums:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
        
        sorted_list = dict(sorted(dic.items(), key=lambda x: x[1], reverse=True))

        ans = []
        lst = list(sorted_list.keys())

        for i in range(k):
            ans.append(lst[i])
        return ans