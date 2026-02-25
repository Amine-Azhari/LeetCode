class Solution(object):
    def maxSubArray(self, nums):
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        maxi = dp[0]
        for i in range(1, n) :
            dp[i] = max(nums[i] + dp[i-1], nums[i])
            if dp[i] > maxi : maxi = dp[i]
        return maxi