class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        
        maxSub, minSub = 1, 1
        res = nums[0]
        for num in nums:
            tmp = num*maxSub
            maxSub = max(num*maxSub, minSub*num, num)
            minSub = min(tmp, minSub*num, num)
            res = max(maxSub, res)

        return res



        