class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            curr_num = pref_num[r]
            curr_cost = pref_cost[r]
            for l in range(r):
                subarray_cost = (
                    dp[l]
                    + curr_num * (curr_cost - pref_cost[l])
                    + k * (total_cost - pref_cost[l])
                )
                if subarray_cost < dp[r]:
                    dp[r] = subarray_cost
                    
        return dp[n]