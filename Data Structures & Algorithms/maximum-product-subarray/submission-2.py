class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        curMax, curMin = 1, 1
        res = 0
        for num in nums:
            tmp = curMax * num
            curMax = max(curMax * num, num, curMin * num)
            curMin = min(tmp, curMin * num, num)
            res = max(res, curMax)

        return res


        