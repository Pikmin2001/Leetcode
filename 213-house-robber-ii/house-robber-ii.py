class Solution:       
    def rob(self, nums: list[int]) -> int:
        
        def help(lst):
            rob1, rob2 = 0, 0
            for n in lst:
                tmp = max(rob2, rob1 + n)
                rob1 = rob2
                rob2 = tmp
            return rob2

        return max(nums[0], help(nums[1:]), help(nums[:-1]))