class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        if n <= 2:
            return n

        end = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                end[i] = end[i - 1] + 1

        start = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                start[i] = start[i + 1] + 1
        ans = max(end)

        for i in range(n):
            if i > 0:
                ans = max(ans, end[i - 1] + 1)

            if i + 1 < n:
                ans = max(ans, start[i + 1] + 1)

            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, end[i - 1] + 1 + start[i + 1])
        return ans