class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        currWindow = []
        
        for i in range(len(nums)):
            
            if len(currWindow) < k:
                currWindow.append(nums[i])
            elif i == len(nums) - 1:

                res.append(max(currWindow))
                currWindow.append(nums[i])
                if len(currWindow) > 0:
                    currWindow.pop(0)
                res.append(max(currWindow))
            else:
                res.append(max(currWindow))
                currWindow.pop(0)
                currWindow.append(nums[i])
        if len(res) == 0 and len(currWindow) == 1:
            res = currWindow   
        if len(currWindow) == k and not res:
            res.append(max(currWindow))     
        return res