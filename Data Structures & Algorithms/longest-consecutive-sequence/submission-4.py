class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        vals = nums
        heapq.heapify(vals)
        longest = [0]
        itr = 0
        last_popped = None
        while vals:
            temp = heapq.heappop(vals)
            print(temp)
            if last_popped is None:
                last_popped = temp
                longest.append(0)
                longest[itr] += 1
            else:
                if temp == last_popped + 1:
                    longest[itr] += 1
                elif temp > (last_popped + 1):
                    itr += 1
                    longest.append(0)
                    longest[itr] += 1
                last_popped = temp
        return max(longest)